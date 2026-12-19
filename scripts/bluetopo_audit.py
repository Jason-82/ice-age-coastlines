"""Audit NOAA BlueTopo coverage, data quality and survey vintage over a study area.

Experiment E1 (HANDOFF.md §8). Uses public data only; nothing here is sensitive.

Steps:
  1. Find the newest BlueTopo tile-scheme GeoPackage in the public S3 bucket (or use
     --scheme to pin a local copy), select the tiles intersecting the area of interest
     (AOI), download each GeoTIFF and raster attribute table (RAT, .aux.xml), and verify
     their SHA-256 against the scheme.
  2. Build a 16 m mosaic (NAD83(2011) / UTM 11N, EPSG:6340; finest tiles first; nearest
     neighbour). It is used ONLY for elevation-based quantities: the island-platform mask
     (cells >= -120 m plus land, connected to an island, which drops any mainland shelf in
     the AOI), the paleo-island area above given sea levels, and the display maps.
  3. Tabulate data class and survey vintage by depth band at NATIVE tile resolution.
     Each pixel is counted once: it must lie inside its own tile's scheme polygon, and
     16 m tiles count only outside the 4 m tiles. Its zone membership (platform or AOI)
     is looked up in the 16 m mask. Counting natively avoids a resampling bias: modern
     variable-resolution surveys appear as full-resolution "node" pixels at 2–4 px pitch
     with ".upsampled" pixels between them, and a regular 16 m grid aliases that lattice.
  4. Write a JSON summary and overview PNG maps.

Classes (from each pixel's contributor RAT record; see classify()):
  modern_full           full-coverage survey ending 2000 or later, contiguous pixels
  modern_node           modern_full pixels whose four neighbours are all .upsampled
                        (isolated nodes of a coarser survey grid)
  modern_upsampled      modern survey on a coarser native grid, upsampled to the tile grid
  interpolated          interpolated between soundings (.interpolated, .filled, _interp_)
  generalization        NBS generalization fill (contributor 0; no survey)
  legacy_full           full-coverage cells of surveys before 2000 (actual soundings)
  chart                 chart-derived
  other                 anything else (e.g. GMRT fill, records without a date)

Install and run (from the repo root; the rasterio/pyogrio wheels bundle GDAL):
  python3 -m venv .venv
  .venv/bin/pip install rasterio pyogrio geopandas numpy pandas scipy pyproj matplotlib
  .venv/bin/python -I scripts/bluetopo_audit.py --aoi=-120.65,33.75,-119.25,34.25 \
      --workdir data/raw/bluetopo --out docs/data-audit/bluetopo
Numbers reproduce exactly only with the same tile scheme (pin it with --scheme) and the
tile SHA-256s recorded in summary.json; NOAA keeps only the newest scheme in the bucket.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import hashlib
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio
from pyproj import CRS, Transformer
from rasterio.features import geometry_mask, rasterize
from rasterio.transform import from_origin
from rasterio.warp import Resampling, reproject, transform_bounds
from scipy import ndimage
from shapely.geometry import box
from shapely.ops import transform as shp_transform

BUCKET = "https://noaa-ocs-nationalbathymetry-pds.s3.amazonaws.com"
SCHEME_PREFIX = "BlueTopo/_BlueTopo_Tile_Scheme/"
TARGET_CRS = "EPSG:6340"  # NAD83(2011) / UTM zone 11N (HANDOFF §5.1)
MSL_OFFSET = 0.81  # MSL ≈ NAVD88 + 0.81 m at Santa Barbara 9411340 (HANDOFF §5.1)
# Half-open elevation bands [lower, upper) in metres NAVD88; the top band includes > 0 m.
BANDS = [("0 to -40 m", -40, np.inf), ("-40 to -80 m", -80, -40), ("-80 to -120 m", -120, -80),
         ("-120 to -200 m", -200, -120), ("below -200 m", -np.inf, -200)]
CLASSES = ["modern_full", "modern_node", "modern_upsampled", "interpolated", "generalization",
           "legacy_full", "chart", "other"]
VINTAGES = [(1, 1939, "≤1939"), (1940, 1969, "1940–1969"), (1970, 1999, "1970–1999"),
            (2000, 2016, "2000–2016"), (2017, 9999, "≥2017")]


def fetch(url: str, dest: Path, sha256: str | None = None, retries: int = 4) -> Path:
    """Download url to dest (skipping if present with the right checksum)."""
    def ok(p: Path) -> bool:
        if not p.exists():
            return False
        return not sha256 or hashlib.sha256(p.read_bytes()).hexdigest() == sha256.lower()

    if ok(dest):
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    last = None
    for _ in range(retries):
        try:
            tmp = dest.with_suffix(dest.suffix + ".part")
            with urllib.request.urlopen(url, timeout=300) as r, open(tmp, "wb") as f:
                while chunk := r.read(1 << 20):
                    f.write(chunk)
            tmp.replace(dest)
            if ok(dest):
                return dest
            last = RuntimeError(f"checksum mismatch for {url}")
        except Exception as e:  # network hiccups through the proxy
            last = e
    raise RuntimeError(f"failed to fetch {url}: {last}")


def latest_scheme(workdir: Path) -> Path:
    with urllib.request.urlopen(f"{BUCKET}/?list-type=2&prefix={SCHEME_PREFIX}", timeout=60) as r:
        listing = r.read().decode()
    keys = sorted(re.findall(r"<Key>(.*?\.gpkg)</Key>", listing))
    if not keys:
        raise RuntimeError("no tile scheme found in bucket listing")
    return fetch(f"{BUCKET}/{keys[-1]}", workdir / Path(keys[-1]).name)


def parse_rat(path: Path) -> dict[int, dict]:
    rat = ET.parse(path).find(".//GDALRasterAttributeTable")
    names = [f.find("Name").text for f in rat.findall("FieldDefn")]
    rows = {}
    for row in rat.findall("Row"):
        rec = dict(zip(names, [f.text for f in row.findall("F")]))
        rows[int(rec["value"])] = rec
    return rows


def year_of(rec: dict) -> int:
    try:
        return int((rec.get("survey_date_end") or "")[:4])
    except ValueError:
        return 0


def classify(rec: dict) -> str:
    """Base class of a contributor (modern_node is assigned per pixel later)."""
    sid = rec.get("source_survey_id") or ""
    year = year_of(rec)
    if int(rec["value"]) == 0 or sid.startswith("NBS Generalization"):
        return "generalization"
    if "graph," in sid or "Chart" in sid:
        return "chart"
    if sid.endswith((".interpolated", ".filled")) or "_interp_" in sid:
        return "interpolated"
    if year == 0:
        return "other"
    if sid.endswith(".upsampled"):
        return "modern_upsampled" if year >= 2000 else "interpolated"
    if rec.get("bathy_coverage") == "1":
        return "modern_full" if year >= 2000 else "legacy_full"
    return "other"


def vintage(rec: dict) -> str:
    if int(rec["value"]) == 0:
        return "none (fill)"
    year = year_of(rec)
    for lo, hi, label in VINTAGES:
        if lo <= year <= hi:
            return label
    return "unknown"


def horizontal(crs) -> CRS:
    c = CRS.from_user_input(crs.to_wkt() if hasattr(crs, "to_wkt") else crs)
    return c.sub_crs_list[0] if c.is_compound else c


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aoi", default="-120.65,33.75,-119.25,34.25", help="lon_min,lat_min,lon_max,lat_max (EPSG:4326)")
    ap.add_argument("--workdir", type=Path, default=Path("data/raw/bluetopo"))
    ap.add_argument("--out", type=Path, default=Path("docs/data-audit/bluetopo"))
    ap.add_argument("--scheme", type=Path, help="use this local tile-scheme GeoPackage instead of the newest one")
    ap.add_argument("--res", type=float, default=16.0, help="mosaic cell size (m) for masks, areas-above-level and maps")
    ap.add_argument("--platform-depth", type=float, default=-120.0, help="contour (m NAVD88) defining the island platform")
    ap.add_argument("--zone", choices=["platform", "aoi"], default="platform", help="area the class tables summarize")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-maps", action="store_true")
    a = ap.parse_args()

    lon0, lat0, lon1, lat1 = map(float, a.aoi.split(","))
    aoi = box(lon0, lat0, lon1, lat1)
    a.workdir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)

    # 1. tile scheme, selection, downloads
    scheme_path = a.scheme or latest_scheme(a.workdir)
    scheme = gpd.read_file(scheme_path)
    sel = scheme[scheme.intersects(aoi)].copy()
    delivered = sel[sel["GeoTIFF_Link"].notna()].copy()
    undelivered = sorted(sel[sel["GeoTIFF_Link"].isna()]["tile"].tolist())
    res_m = {t: float(str(r).rstrip("m")) for t, r in zip(delivered.tile, delivered.Resolution)}
    print(f"scheme {scheme_path.name}: {len(sel)} tiles intersect AOI, {len(delivered)} delivered", file=sys.stderr)

    def get(row):
        tif = fetch(row.GeoTIFF_Link, a.workdir / "tiles" / Path(row.GeoTIFF_Link).name, row.GeoTIFF_SHA256_Checksum)
        rat = fetch(row.RAT_Link, a.workdir / "tiles" / Path(row.RAT_Link).name, row.RAT_SHA256_Checksum)
        return row.tile, tif, rat

    paths = {}
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for i, (tile, tif, rat) in enumerate(ex.map(get, delivered.itertuples()), 1):
            paths[tile] = (tif, rat)
            if i % 20 == 0:
                print(f"  downloaded {i}/{len(delivered)}", file=sys.stderr)
    download_bytes = sum(p.stat().st_size for tif, rat in paths.values() for p in (tif, rat))

    # RATs: contributor IDs should be global; check consistency across tiles.
    contributors: dict[int, dict] = {}
    conflicts = 0
    for tile, (_, ratp) in paths.items():
        for v, rec in parse_rat(ratp).items():
            rec = {k: rec[k] for k in rec if k != "count"}
            if v in contributors and contributors[v] != rec:
                conflicts += 1
            contributors.setdefault(v, rec)
    cls_of = {v: classify(r) for v, r in contributors.items()}
    vin_of = {v: vintage(r) for v, r in contributors.items()}

    # 2. 16 m mosaic (elevation-based quantities only)
    aoi_t = gpd.GeoSeries([aoi], crs=4326).to_crs(TARGET_CRS).iloc[0]
    xmin, ymin, xmax, ymax = aoi_t.bounds
    width, height = int(np.ceil((xmax - xmin) / a.res)), int(np.ceil((ymax - ymin) / a.res))
    transform = from_origin(xmin, ymax, a.res, a.res)
    elev = np.full((height, width), np.nan, np.float32)
    contrib = np.full((height, width), -1, np.int32)
    for tile in sorted(paths, key=lambda t: res_m[t]):
        tif, _ = paths[tile]
        with rasterio.open(tif) as src:
            l, b_, r, t = transform_bounds(src.crs, TARGET_CRS, *src.bounds)
            c0, c1 = max(0, int((l - xmin) // a.res) - 1), min(width, int((r - xmin) // a.res) + 2)
            r0, r1 = max(0, int((ymax - t) // a.res) - 1), min(height, int((ymax - b_) // a.res) + 2)
            if c0 >= c1 or r0 >= r1:
                continue
            win_t = from_origin(xmin + c0 * a.res, ymax - r0 * a.res, a.res, a.res)
            dst = np.full((2, r1 - r0, c1 - c0), np.nan, np.float32)
            for i, band in enumerate((1, 3)):
                reproject(rasterio.band(src, band), dst[i], dst_transform=win_t, dst_crs=TARGET_CRS,
                          resampling=Resampling.nearest, src_nodata=np.nan, dst_nodata=np.nan)
        win = (slice(r0, r1), slice(c0, c1))
        fill = np.isnan(elev[win]) & ~np.isnan(dst[0])
        elev[win][fill] = dst[0][fill]
        contrib[win][fill] = dst[1][fill].astype(np.int32)

    inside = rasterize([(aoi_t, 1)], out_shape=(height, width), transform=transform, fill=0, dtype="uint8").astype(bool)
    cell_km2 = (a.res * a.res) / 1e6
    land = inside & np.isnan(elev)
    shallow = inside & (land | (elev >= a.platform_depth))
    lab, _ = ndimage.label(shallow, structure=np.ones((3, 3)))
    edge = np.zeros_like(inside)
    edge[[0, -1], :] = edge[:, [0, -1]] = True
    edge |= inside & ~ndimage.binary_erosion(inside)
    # Islands lie wholly inside the AOI; land touching the AOI edge (mainland coast) is not a seed.
    land_lab, n_land = ndimage.label(land)
    idx = np.arange(1, n_land + 1)
    land_sizes = ndimage.sum(land, land_lab, index=idx) * cell_km2
    touches = ndimage.maximum(edge, land_lab, index=idx).astype(bool)
    seeds = np.isin(land_lab, idx[(land_sizes >= 0.5) & ~touches])
    platform = np.isin(lab, np.unique(lab[seeds & (lab > 0)]))
    zone = platform if a.zone == "platform" else inside

    # Paleo-island area above uniform relative sea levels (modern seafloor, no uplift, no
    # sediment correction): a first look at the E3 acceptance check. Elevation relative to
    # present MSL is elev_NAVD88 - MSL_OFFSET.
    area_above = {}
    for z in (-60, -80, -85, -101, -102.8, -106, -111, -120):
        area_above[f"{z} m MSL"] = float((platform & (land | (elev - MSL_OFFSET >= z))).sum() * cell_km2)

    # 3. native-resolution class and vintage tables
    fine_union = delivered[delivered.tile.map(res_m) == min(res_m.values())].union_all()
    ids = np.array(sorted(contributors))
    lut_full = np.isin(ids, [v for v, k in cls_of.items() if k == "modern_full"])
    lut_up = np.isin(ids, [v for v, k in cls_of.items() if k == "modern_upsampled"])
    by_band_cls = defaultdict(lambda: defaultdict(float))
    by_band_vin = defaultdict(lambda: defaultdict(float))
    unc_samples = defaultdict(list)
    survey_area = defaultdict(float)  # 0 to -120 m
    zone_seafloor_km2 = 0.0
    for tile in sorted(paths):
        tif, _ = paths[tile]
        poly = delivered.loc[delivered.tile == tile, "geometry"].iloc[0]
        with rasterio.open(tif) as src:
            e, u, c = src.read(1), src.read(2), src.read(3)
            h_crs = horizontal(src.crs)
            to_tile = Transformer.from_crs("EPSG:4326", h_crs, always_xy=True).transform
            own = geometry_mask([shp_transform(to_tile, poly)], e.shape, src.transform, invert=True)
            if res_m[tile] > min(res_m.values()):
                own &= ~geometry_mask([shp_transform(to_tile, fine_union)], e.shape, src.transform, invert=True)
            ok = own & ~np.isnan(e)
            if not ok.any():
                continue
            ci = np.where(np.isnan(c), -1, c).astype(np.int64)
            # isolated full-resolution nodes inside upsampled areas (4-neighbourhood)
            pos = np.clip(np.searchsorted(ids, ci), 0, len(ids) - 1)
            known = ids[pos] == ci
            is_full, is_up = known & lut_full[pos], known & lut_up[pos]
            up_pad = np.pad(is_up, 1, constant_values=False)
            node = is_full & up_pad[:-2, 1:-1] & up_pad[2:, 1:-1] & up_pad[1:-1, :-2] & up_pad[1:-1, 2:]
            # zone lookup in the 16 m mask
            rows, cols = np.nonzero(ok)
            T = src.transform  # north-up, no rotation
            px, py = T.c + (cols + 0.5) * T.a, T.f + (rows + 0.5) * T.e
            X, Y = Transformer.from_crs(h_crs, TARGET_CRS, always_xy=True).transform(px, py)
            ti, tj = ((ymax - Y) // a.res).astype(np.int64), ((X - xmin) // a.res).astype(np.int64)
            inb = (ti >= 0) & (ti < height) & (tj >= 0) & (tj < width)
            sel_z = np.zeros(rows.size, bool)
            sel_z[inb] = zone[ti[inb], tj[inb]]
            rows, cols = rows[sel_z], cols[sel_z]
            ev, uv, cv, nd = e[rows, cols], u[rows, cols], ci[rows, cols], node[rows, cols]
            pix_km2 = abs(src.transform.a * src.transform.e) / 1e6
        for name, lo, hi in BANDS:
            m = (ev >= lo) & (ev < hi)
            if not m.any():
                continue
            vals, counts = np.unique(np.where(nd[m], -cv[m] - 2, cv[m]), return_counts=True)
            for v, n in zip(vals.tolist(), counts.tolist()):
                orig = v if v >= -1 else -v - 2
                k = "modern_node" if v < -1 else cls_of.get(orig, "other")
                by_band_cls[name][k] += n * pix_km2
                by_band_vin[name][vin_of.get(orig, "unknown")] += n * pix_km2
                if lo >= a.platform_depth:
                    rec = contributors.get(orig, {})
                    key = f"{rec.get('source_survey_id', orig)} | {rec.get('source_institution', '')} | {rec.get('survey_date_end', '')}"
                    survey_area[key] += n * pix_km2
            if lo >= a.platform_depth:
                zone_seafloor_km2 += m.sum() * pix_km2
            unc_samples[name].append(uv[m][::3])  # stride 3 avoids the 2- and 4-px lattice

    unc_pct = {}
    for name, parts in unc_samples.items():
        u = np.concatenate(parts)
        u = u[~np.isnan(u)]
        unc_pct[name] = [float(np.percentile(u, q)) for q in (10, 50, 90)] if u.size else None

    summary = {
        "zone_summarized": a.zone,
        "platform_definition": f"cells >= {a.platform_depth} m NAVD88 (plus land) connected to an island",
        "platform_km2_incl_land_16m_grid": float(platform.sum() * cell_km2),
        "platform_land_km2_16m_grid": float((platform & land).sum() * cell_km2),
        "island_land_components_km2": sorted([round(float(x), 1) for x in land_sizes[(land_sizes >= 0.5) & ~touches]], reverse=True),
        "excluded_edge_land_components_km2": sorted([round(float(x), 1) for x in land_sizes[(land_sizes >= 0.5) & touches]], reverse=True),
        "platform_touches_aoi_edge_km2": float((platform & edge).sum() * cell_km2),
        "zone_seafloor_0_to_platform_depth_km2_native": zone_seafloor_km2,
        "zone_elevation_above_0_km2_16m_grid": float((zone & ~np.isnan(elev) & (elev > 0)).sum() * cell_km2),
        "platform_area_above_rsl_km2 (16 m grid; modern seafloor, no uplift, no sediment correction)": area_above,
        "tile_scheme": scheme_path.name,
        "aoi_lonlat": [lon0, lat0, lon1, lat1],
        "mosaic_grid": {"crs": TARGET_CRS, "res_m": a.res, "shape": [height, width]},
        "tiles_intersecting": len(sel),
        "tiles_delivered": len(delivered),
        "tiles_undelivered": undelivered,
        "tile_resolutions": delivered["Resolution"].value_counts().to_dict(),
        "tile_utm_zones": delivered["UTM"].value_counts().to_dict(),
        "delivered_date_range": [str(delivered["Delivered_Date"].min()), str(delivered["Delivered_Date"].max())],
        "download_bytes": download_bytes,
        "rat_contributor_conflicts": conflicts,
        "aoi_km2_16m_grid": float(inside.sum() * cell_km2),
        "area_km2_by_band_and_class_native": {b: dict(v) for b, v in by_band_cls.items()},
        "area_km2_by_band_and_vintage_native": {b: dict(v) for b, v in by_band_vin.items()},
        "uncertainty_m_p10_p50_p90_by_band_native": unc_pct,
        "top_sources_0_to_platform_depth_km2_native": dict(sorted(survey_area.items(), key=lambda kv: -kv[1])[:40]),
        "tiles": [{"tile": r.tile, "resolution": r.Resolution, "utm": r.UTM, "delivered": str(r.Delivered_Date),
                   "geotiff_sha256": r.GeoTIFF_SHA256_Checksum} for r in delivered.sort_values("tile").itertuples()],
    }
    (a.out / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    print(json.dumps({k: v for k, v in summary.items() if k != "tiles"}, indent=1, ensure_ascii=False))

    # 4. overview maps from the 16 m mosaic (display only; ~200 m pixels)
    if not a.no_maps:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.colors import ListedColormap

        step = max(1, int(round(200 / a.res)))
        e, c, ins = elev[::step, ::step], contrib[::step, ::step], inside[::step, ::step]
        plat = platform[::step, ::step].astype(float)
        extent = [xmin / 1000, (xmin + width * a.res) / 1000, (ymax - height * a.res) / 1000, ymax / 1000]
        map_classes = ["modern_full", "modern_upsampled", "legacy_full", "interpolated", "generalization", "chart", "other"]

        def draw(index, labels, cmap, title, fname, contours):
            fig, ax = plt.subplots(figsize=(13, 6.5))
            ax.imshow(index, extent=extent, cmap=cmap, vmin=-0.5, vmax=len(labels) - 0.5, interpolation="nearest")
            ax.contour(np.where(ins, e, np.nan), levels=contours, colors=["k", "0.3", "0.6"][:len(contours)],
                       linewidths=0.6, extent=extent, origin="upper")
            ax.contour(plat, levels=[0.5], colors="#0050ff", linewidths=1.0, extent=extent, origin="upper")
            handles = [plt.Rectangle((0, 0), 1, 1, color=cmap(i)) for i in range(len(labels))]
            handles.append(plt.Line2D([0], [0], color="#0050ff"))
            ax.legend(handles, labels + ["island platform (>= -120 m)"], loc="lower left", fontsize=8, framealpha=0.9)
            ax.set_title(title)
            ax.set_xlabel("UTM 11N easting (km)"); ax.set_ylabel("northing (km)")
            fig.tight_layout(); fig.savefig(a.out / fname, dpi=110); plt.close(fig)

        idx_c = np.full(c.shape, np.nan)
        for i, name in enumerate(map_classes):
            idx_c[np.isin(c, [v for v, k in cls_of.items() if k == name]) & ~np.isnan(e)] = i
        idx_c[~ins] = np.nan
        draw(idx_c, map_classes,
             ListedColormap(["#1b7837", "#7fbf7b", "#c2a5cf", "#e08214", "#b2182b", "#542788", "#999999"]),
             "BlueTopo data class, 200 m display sample (contours −120/−80/−40 m NAVD88; white = land)\n"
             f"{scheme_path.name}; full-res and upsampled cells interleave at pixel scale in deep water",
             "bluetopo_data_class.png", [-120, -80, -40])

        vin_labels = [lbl for _, _, lbl in VINTAGES] + ["none (fill)"]
        idx_v = np.full(c.shape, np.nan)
        for i, name in enumerate(vin_labels):
            idx_v[np.isin(c, [v for v, k in vin_of.items() if k == name]) & ~np.isnan(e)] = i
        idx_v[~ins] = np.nan
        draw(idx_v, [f"survey ended {x}" for x in vin_labels],
             ListedColormap(["#d73027", "#fc8d59", "#fee090", "#91bfdb", "#4575b4", "#bbbbbb"]),
             "BlueTopo source-survey vintage, 200 m display sample (contour −120 m NAVD88; white = land)",
             "bluetopo_vintage.png", [-120])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

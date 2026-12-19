# BlueTopo coverage audit: northern Channel Islands platform

**Experiment:** E1 (BlueTopo part); see `HANDOFF.md` §8.
**Run date:** 2026-12-19.
**Data:** NOAA BlueTopo tile scheme `BlueTopo_Tile_Scheme_20261218_152446.gpkg`; tiles delivered 2026-08-13 to 2026-11-19.
**Script:** [`scripts/bluetopo_audit.py`](../../scripts/bluetopo_audit.py).
**Outputs:** [`bluetopo/summary.json`](bluetopo/summary.json) and the two maps below.

All inputs are public NOAA data (CC0). Nothing here is archaeological or sensitive.

**Confidence.** All numbers are [V], computed by the script and matching `summary.json`, unless tagged otherwise. Sentences marked *[interpretation]* are judgments.

An independent recomputation, using separate code at native resolution and on a 20 m grid, reproduced these figures to within about 1 km² per class. A review checked every number in this file against `summary.json`.

## Answer in brief

Of the 1,833 km² of seafloor between 0 and −120 m on the island platform (the paleo-Santarosae shelf), **about 93% comes from multibeam surveys of 2000 or later**. The detail varies sharply with depth:

- **0 to −80 m** is almost all contiguous full-resolution (4 m) multibeam: 86% and 94% of the two bands.
- **−80 to −120 m**, where the LGM and earliest-occupation shorelines lie, is mostly modern multibeam on a **coarser native grid**, probably 8–16 m [P]. Only 5% there is contiguous 4 m data. The rest is upsampled cells, plus isolated "node" pixels of the coarser grid that BlueTopo labels full-resolution.

The rest of the platform:

- **4.6% (85 km²)** is interpolation between 1933–37 soundings. It lies mostly at −80 to −120 m in a strip on the northern shelf edge (north of Santa Rosa and Santa Cruz islands) and north of Anacapa.
- **2.6% (48 km²)** is NOAA "generalization" fill with no survey behind it, in a thin fringe against each island's shore.

*[interpretation]* BlueTopo is a sound base surface for pipeline step 1. Its limits are known and can be flagged:

- the nearshore fringe;
- the 1930s strip;
- 8–16 m effective detail below −80 m, too coarse for cliff detection (`HANDOFF.md` §6.4 requires ≤5 m);
- pixel-scale interleaving of node and upsampled cells.

## Results

**Island platform.** All cells at or above −120 m NAVD88, plus island land, connected to an island; built on the 16 m mosaic. This excludes the mainland shelf in the northeast corner of the box. The platform lies wholly inside the box: 0 km² touches its edge.

- Platform area: 2,319 km², of which 484 km² is island land (empty in BlueTopo).
- Seafloor at native resolution: 1,833 km².
- Island land detected: 240, 208, 34 and 1.2 km² (Santa Cruz, Santa Rosa, San Miguel, and the largest Anacapa islet). The total is about 4% below approximate published land areas (~505 km² [U]; research notes 03 and 09). The cause is not established. It is not intertidal data: BlueTopo has only 0.006 km² above 0 m NAVD88 (≈ MLLW) on the platform.

**Area by data class**, counted at native resolution (km², share of each depth band):

| Depth band (m NAVD88) | Area | Modern full-res, contiguous | Coarse-grid nodes* | Modern upsampled | Interpolated | Generalization fill |
|---|---|---|---|---|---|---|
| 0 to −40 | 463 | 398 (86.0%) | 0 | 0.1 | 16 (3.5%) | 48 (10.4%) |
| −40 to −80 | 563 | 528 (93.8%) | 4 (0.7%) | 31 (5.5%) | 0.3 | 0 |
| −80 to −120 | 808 | 38 (4.7%) | 154 (19.1%) | 547 (67.8%) | 68 (8.4%) | 0.05 |
| **0 to −120** | **1,833** | **963 (52.6%)** | **158 (8.6%)** | **578 (31.6%)** | **85 (4.6%)** | **48 (2.6%)** |

\* **Coarse-grid nodes** are pixels that BlueTopo labels full-resolution but whose four neighbours are all upsampled. They are the grid nodes of a coarser survey grid. The legacy-sounding and chart classes are under 0.1 km² on the platform.

**Area by survey vintage** (year the source survey ended):

| Depth band | ≥2017 | 2000–2016 | ≤1939 | No survey (fill) |
|---|---|---|---|---|
| 0 to −40 | 395 (85%) | 3 (1%) | 16 (4%) | 48 (10%) |
| −40 to −80 | 523 (93%) | 39 (7%) | 0.3 | 0 |
| −80 to −120 | 538 (67%) | 202 (25%) | 68 (8%) | 0.1 |
| **0 to −120** | **1,456 (79.4%)** | **244 (13.3%)** | **85 (4.6%)** | **48 (2.6%)** |

**Vertical uncertainty** (BlueTopo band 2, metres; 10th / 50th / 90th percentile, native, every 3rd pixel):

- 0 to −40 m: 0.06 / 0.16 / 2.42
- −40 to −80 m: 0.04 / 0.17 / 1.02
- −80 to −120 m: 0.16 / 1.42 / 6.70

**Main sources** (0 to −120 m): NOAA hydrographic surveys from 2017–2022 (H13082–H13093, H13205–H13210, H13322–H13325, H13552–H13556) and Ocean Exploration Trust multibeam from 2016–2017 (W00341, W00432, W00433). The 40 largest are listed in `summary.json`. The largest interpolated sources are H05860 (1935, 28 km²) and H05861 (1935, 16 km²).

**Paleo-island area check.** A preview of experiment E3, on the 16 m mosaic:

| Uniform relative sea level (m MSL) | Land + seafloor above it (km²) |
|---|---|
| −60 | 1,196 |
| −80 | 1,495 |
| −85 | 1,624 |
| −101 | 2,034 |
| −102.8 | 2,079 |
| −106 | 2,145 |
| −111 | 2,214 |
| −120 | 2,312 |

- At −106 m, the mean of Reeder-Myers et al. 2015's west and east values at 20 ka, the area is **2,145 km²**. RM15 reports a maximum of about 2,147 km² [P].
- This uses the modern seafloor, one uniform level, no uplift and no sediment correction.
- **Uplift makes old shorelines shallower today** (`HANDOFF.md` §4.2: z = RSL + U·t). With 0.16 m/ka over 20 ka (3.2 m), the effective level becomes about −102.8 m, and the area **drops** by about 66 km², to about 2,079 km². That is still within the ±10% acceptance band in `HANDOFF.md` §6.1. If RM15 already includes uplift, U = 0.
- The close match at −106 m is encouraging, but it does not yet test the curve.

## Where the weak data are

![BlueTopo data class](bluetopo/bluetopo_data_class.png)

![BlueTopo survey vintage](bluetopo/bluetopo_vintage.png)

The maps are 200 m display samples of the 16 m mosaic. In deep water, the speckle and checker patterns are the node/upsampled lattice seen through that sampling. The tables above, counted at native resolution, are the reliable figures.

1. **Nearshore fringe (0 to about −10 m).** Generalization fill and old interpolation in a ring against each island's shore. This is the land–sea join, and it is where CoNED, the NCCOS 2 m tier and lidar must take over (`HANDOFF.md` §6.1).
2. **Northern shelf edge** (north of Santa Rosa and Santa Cruz) and **north of Anacapa**, −80 to −120 m. Interpolated 1933–37 soundings, with vertical uncertainty in the metres. *[interpretation]* This is the depth range of the LGM and earliest-occupation shorelines (per RM15, [P]), so targets here need the "legacy data" flag in findability. They are also candidates for new multibeam.
3. **Coarse effective detail below −80 m.** Modern variable-resolution surveys there are gridded more coarsely. BlueTopo carries them as isolated full-resolution node pixels with upsampled cells between: 158 km² of such nodes on the platform [V, computed]. The node pitch is 2–4 px, i.e. 8–16 m, and the upsampled values within the platform vary smoothly, consistent with interpolation between the nodes [P, from the independent check]. *[interpretation]* Treat the effective resolution there as 8–16 m: landform and cliff detection need ≤5 m. The node/upsampled interleave can also leave pixel-scale texture that a depression or channel detector may pick up, so include it in seam QA (`HANDOFF.md` §6.4).
4. **Deep water outside the platform** (Santa Barbara Channel and the outer slopes). Large areas are generalization fill, which is irrelevant for the platform. It matters for the fetch domain only as a land/sea mask.

## Method

1. **Tile selection.** 144 tiles intersect the study box (lon −120.65 to −119.25, lat 33.75 to 34.25). 143 are delivered: 141 at 4 m (0.075° × 0.075° each) and 2 at 16 m (1.2° wide), 65 in UTM zone 10 and 78 in zone 11. One tile (BH45Q5B9) is listed with no data.
2. **Downloads.** Every GeoTIFF and raster attribute table (RAT) was downloaded (1.87 GB) and checked against the tile scheme's SHA-256.
3. **File facts** [V, from the files]:
   - Bands: Elevation, Uncertainty, Contributor.
   - Vertical datum: NAVD88, converted by NOAA with VDatum 4.2 (region CAsocal01, GEOID12B).
   - Horizontal CRS: NAD83 / UTM 10N or 11N.
   - Format: 512×512 internal tiles with overviews.
   - Contributor IDs are consistent across all 143 RATs (0 conflicts).
   - **`bathy_coverage = 0` does not mean "interpolated".** It is also set on every `.upsampled` record (real modern multibeam) and on fill records. Classify by `source_survey_id` suffix.
4. **Masks and levels.** A 16 m mosaic in NAD83(2011) / UTM 11N (EPSG:6340) gives the platform mask, the area above each level and the maps.
5. **Class tables** are counted at native tile resolution:
   - each pixel is counted once, inside its own tile's scheme polygon;
   - the 16 m tiles count only outside the 4 m tiles (they hold no platform data here);
   - platform membership is looked up in the 16 m mask.

   A regular 16 m grid would alias the 2–4 px node/upsampled lattice. An earlier version of this audit did, shifting about 13 km² from full-res to upsampled in the deep band.
6. **Classification** from each pixel's contributor record is documented in the script's docstring.

## Caveats

- The platform mask is built at 16 m. Less than 1 km² of native pixels that fall in it lie just below −120 m; they are tabulated separately in `summary.json`.
- The class rules are heuristics read from the RAT fields. NOAA documents the fields, but not this grouping. The "8–16 m native grid" reading of upsampled data is an inference from the node pitch [P]. Confirm it from NOAA survey metadata.
- Cells with no BlueTopo value are counted as land. Their total (484 km² on the platform) matches the islands, so no seafloor gaps are hiding there, but very small gaps would be missed.
- This audits BlueTopo only. It says nothing about sub-bottom data or sediment thickness, which are still collaboration-only (`HANDOFF.md` §5.2).
- NOAA keeps only the newest tile scheme in the bucket. The numbers reproduce exactly only with the scheme named above and the tile SHA-256s in `summary.json`.

## Reproduce

```bash
python3 -m venv .venv
.venv/bin/pip install rasterio pyogrio geopandas numpy pandas scipy pyproj matplotlib   # wheels bundle GDAL
.venv/bin/python -I scripts/bluetopo_audit.py --aoi=-120.65,33.75,-119.25,34.25 \
    --workdir data/raw/bluetopo --out docs/data-audit/bluetopo
# pin the scheme once downloaded:  --scheme data/raw/bluetopo/BlueTopo_Tile_Scheme_20261218_152446.gpkg
```

- The run takes about 2 minutes to download (the S3 bucket is reachable from the agent sandbox) and about 4 minutes to analyse.
- Downloads go to git-ignored `data/`.
- Use `--zone aoi` to tabulate the whole box instead of the platform.

## Still open in E1

- NCCOS merged sanctuary bathymetry (NCEI 0304093): vertical datum and depth tiers. The NCEI host is blocked from the sandbox.
- 2023–24 3DEP lidar (Channel Islands work units): quality level, cell size, datum.
- NAMSS lines over the platform at less than 120 m water depth.
- CUDEM tile coverage of the islands.
- Confirm the native resolution of the deep variable-resolution surveys (e.g. H13552–H13556, W00341) from NOAA survey metadata.
- The BlueTopo audit for the larger fetch domain (`aoi_fetch`), which mainly needs the mainland coastline.

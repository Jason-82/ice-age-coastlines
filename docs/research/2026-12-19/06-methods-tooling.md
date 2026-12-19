# methods-tooling

## Research method used this session
- verdict: new_information | confidence: high
- claim: 

Only about 10 WebSearch calls ran before a budget shared by all agents in this turn ran out. After that, facts were checked against primary package sources: PyPI JSON metadata (version, release dates, licences, requires_python), plus docstrings and help files read from downloaded wheels and sdists of pyflwdir 0.6.0, whitebox 2.3.6, whitebox-workflows 2.0.6, elapid 1.0.4, verde 1.9.0, pysheds 0.5, lidar 0.8.4, richdem 0.3.4, xdem 0.2.3, noaabathymetry 0.8.3, GDAL 3.13.4, rasterio 1.5.2, rioxarray 0.25.2, scikit-learn 1.10.0, scipy 1.18.1, bambi 0.22.0, snakemake 9.27.2 and pre-commit-hooks 6.0.0. Verdicts: 'confirmed' means checked this session (source code, PyPI metadata or search snippet). 'unverified' means a literature citation or behaviour recalled from memory that could not be checked once search ran out. Those carry their DOI as a pointer and should be spot-checked when search is available again.

Sources: https://pypi.org/ ; https://docs.python.org/3/library/urllib.request.html

## Recommended core raster I/O stack and Python version
- verdict: confirmed | confidence: high
- claim: 

Current releases per PyPI on 2026-12-19: rasterio 1.5.2 (2026-09-30, requires Python >=3.12, BSD-3); rioxarray 0.25.2 (2026-12-01, requires Python >=3.13, Apache-2.0); xarray 2026.12.0 (2026-12-03); GDAL Python bindings 3.13.4 (2026-12-11, MIT); dask 2026.11.0; rio-cogeo 7.0.4 (2026-10-09); odc-geo 0.5.4; pyproj 3.8.0 (2026-09-05); geopandas 1.2.1; shapely 2.2.0; pyogrio 0.13.0; exactextract 0.3.0; rasterstats 0.23.0. rioxarray needs Python >=3.13 and pymc 6.5.0 needs <3.16, so pin the environment to Python 3.13. Wheel checks show compatible builds: whitebox-workflows is cp39-abi3, python-glmnet ships wheels up to cp313, and pyflwdir, elapid, verde and xdem (<3.15) are pure Python. Install GDAL, rasterio, pyproj and PROJ grids from conda-forge so the binaries match, and pip-install the pure-Python tools on top. Store derived layers as Cloud-Optimized GeoTIFFs (rio-cogeo). Keep the per-slice stacks as an xarray Dataset with dims (slice, y, x), chunked with dask and saved as zarr or COG per slice.

Sources: https://pypi.org/project/rasterio/ ; https://pypi.org/project/rioxarray/ ; https://pypi.org/project/xarray/ ; https://pypi.org/project/GDAL/ ; https://pypi.org/project/rio-cogeo/ ; https://pypi.org/project/pymc/ ; https://rasterio.readthedocs.io/ ; https://docs.xarray.dev ; https://gdal.org

## rasterio / rioxarray merge semantics (mosaicking tiles of different resolution)
- verdict: confirmed | confidence: high
- claim: 

rasterio.merge.merge(sources, bounds=None, res=None, use_highest_res=False, nodata=None, masked=False, dtype=None, indexes=None, output_count=None, resampling=Resampling.nearest, method='first', target_aligned_pixels=False, mem_limit=..., dst_path=...) (source of 1.5.2). Built-in methods are first (reverse painter's), last, min, max, sum and count. A custom callable(merged_data, new_data, merged_mask, new_mask, index, roff, coff) is also accepted, and this is where a feathered or weighted blend can be written. Inputs must share a CRS, and the resolution comes from the first source unless res or use_highest_res is given. Resampling defaults to nearest, so set it explicitly: bilinear or cubic when upsampling, average when downsampling. rioxarray.merge.merge_arrays and merge_datasets take (bounds, res, nodata, method, crs) with the same method semantics. Neither tool feathers seams, so blending must be done by hand (see the feathering finding).

Sources: https://pypi.org/project/rasterio/1.5.2/ ; https://rasterio.readthedocs.io/en/stable/api/rasterio.merge.html ; https://pypi.org/project/rioxarray/0.25.2/ ; https://corteva.github.io/rioxarray/stable/

## GDAL 3.11+ unified CLI and Python algorithm API; gdalwarp cutline blending
- verdict: confirmed | confidence: high
- claim: 

The GDAL 3.13.4 Python bindings include gdal.Run(*alg, arguments={}, progress=None, **kwargs), marked '.. versionadded:: 3.11'. It runs the new unified 'gdal' command algorithms, for example gdal.Run('raster','reproject', input=..., dst_crs=..., output_format='MEM'). The bindings also document gdal.Algorithm('raster mosaic'). gdal.WarpOptions has cutlineBlend ('cutline blend distance in pixels', which is gdalwarp -cblend), cropToCutline, srcNodata/dstNodata, resampleAlg and targetAlignedPixels. gdal.BuildVRTOptions has resolution, targetAlignedPixels, resampleAlg, srcNodata/VRTNodata and addAlpha. Practical recipe: warp each source to one target grid with -tap -r average for downsampling and -r bilinear for upsampling, float32 output, explicit nodata, then blend. The full argument list of 'gdal raster mosaic' was not read; check `gdal raster mosaic --help` locally.

Sources: https://pypi.org/project/GDAL/3.13.4/ ; https://gdal.org/en/stable/programs/gdalwarp.html ; https://gdal.org/en/stable/programs/index.html

## Seam feathering and vertical bias removal between CSMP (state waters) and BlueTopo (beyond 3 nmi)
- verdict: partially_confirmed | confidence: high
- claim: Review: 'CSMP/BlueTopo seam at 3 nm will create fake channels.'

Tools confirmed: (1) WhiteboxTools / Whitebox Workflows mosaic_with_feathering(image1, image2, resampling_method='cc', distance_weight=4.0) takes two inputs. In the overlap it outputs a weighted combination whose weights come from squared distance to the grid edge. The help warns that distance is measured to the edge of the grid, not to the edge of valid data, so irregular CSMP coverage polygons need a custom weight. Plain 'mosaic' handles many tiles that barely overlap. (2) xdem 0.2.3 (2026-03-03, Apache-2.0) provides coregistration classes VerticalShift, NuthKaab, ICP, CPD, LZD, DhMinimize, Deramp, DirectionalBias, TerrainBias, BlockwiseCoreg and CoregPipeline, so the median or planar offset in the overlap band can be measured and removed before blending. xdem.spatialstats has sample_empirical_variogram, infer_heteroscedasticity_from_stable, infer_spatial_correlation_from_stable and nmad (method of Hugonnet et al. 2022, IEEE JSTARS, doi 10.1109/jstars.2022.3188922). These estimate DEM error magnitude and correlation range from overlap differences, which are the inputs the stochastic depression analysis needs. Recommended blend: after bias removal, w1 = d1^p/(d1^p + d2^p), where d is distance to the nearest invalid cell of each source (scipy.ndimage.distance_transform_edt), p of about 2, over a band of a few hundred metres inside the CSMP footprint. That the seam *will* create fake channels was not verified; it is a hypothesis to test with the seam-QA step in the procedures.

Sources: https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://www.whiteboxgeo.com/ ; https://pypi.org/project/xdem/0.2.3/ ; https://github.com/GlacioHack/xdem ; https://doi.org/10.1109/jstars.2022.3188922

## BlueTopo download/mosaic tooling: noaabathymetry replaces the 'bluetopo' package
- verdict: new_information | confidence: high
- claim: Spec: 'NOAA BlueTopo ... same download tool as the wreck project'

PyPI 'noaabathymetry' 0.8.3 (first release 2026-04-08, latest 2026-04-16, CC0) is NOAA OCS's current tool. The older 'bluetopo' package's last release is 0.7.0 (2024-09-16). Python API: from nbs.noaabathymetry import fetch_tiles, mosaic_tiles; fetch_tiles('/path/to/project', geometry='aoi.gpkg' | bbox | WKT | GeoJSON, data_source='bluetopo' by default or 'modeling' / BAG / S-102); mosaic_tiles('/path/to/project') builds one GDAL VRT per UTM zone. CLI: `nbs fetch -d DIR -g AOI` and `nbs mosaic -d DIR`. The README says the data carry 'vertical uncertainty estimates and information on the originating survey source', and that BlueTopo and 'Modeling' differ in vertical datum ('Modeling data is on a low water datum'). The recommended install is a conda env with 'gdal>=3.9' plus pip install noaabathymetry. If the wreck project pinned 'bluetopo', move to noaabathymetry. The per-cell uncertainty band can feed the stochastic depression analysis and the findability layer.

Sources: https://pypi.org/project/noaabathymetry/ ; https://noaa-ocs-hydrography.github.io/noaabathymetry/ ; https://pypi.org/project/BlueTopo/ ; https://www.nauticalcharts.noaa.gov/data/bluetopo.html

## Vertical/horizontal datum harmonisation
- verdict: partially_confirmed | confidence: medium
- claim: Review: 'Put all elevations on one vertical datum (VDatum).'

Only the tooling was checked here. xdem has a vcrs module for vertical CRS handling. pyproj 3.8.0 / PROJ handles compound CRS transforms with geoid grids. noaa-coops 1.0.0 (2026-09-19) wraps the NOAA Tides & Currents API and can pull station datum offsets (MSL, MLLW, NAVD88) to tie a sea-level curve referenced to present mean sea level onto the DEM's datum. Recommendation: work in NAD83(2011) / UTM 11N (EPSG:6340) with NAVD88 heights (EPSG:5703). Convert tidal-datum (MLLW) sources with NOAA VDatum, a Java tool and web service that is not pip-installable. Read the vertical datum of every CSMP block from its metadata rather than assuming one. Not verified here: whether PROJ's CDN grids alone cover MLLW to NAVD88 in this area (they probably do not, hence VDatum), and the exact datums of CSMP and BlueTopo. Those belong to the data dimension.

Sources: https://pypi.org/project/pyproj/ ; https://pypi.org/project/noaa-coops/ ; https://pypi.org/project/xdem/ ; https://vdatum.noaa.gov/

## Depression filling destroys paleolakes unless limited; which tools can keep real depressions
- verdict: confirmed | confidence: high
- claim: Review: 'standard depression filling erases paleolakes; detect closed depressions first.'

Confirmed from tool docs. WbW/WBT fill_depressions raises every depression to its outlet (spill) elevation, but it has max_depth (WbW default inf; WBT wrapper max_depth=None) to limit filling. breach_depressions_least_cost(dist, max_cost, min_dist=True, flat_increment, fill=True) cuts breach channels; max_cost leaves costly, deep depressions unbreached, and fill=False leaves them unfilled. pyflwdir.dem.fill_depressions(elevtn, outlets='edge'|'min', idxs_pit=None, nodata=-9999, max_depth=-1.0, elv_max=None, connectivity=8) uses the Wang & Liu 2006 priority flood (doi 10.1080/13658810500433453). Its docstring: 'If the pour point depth is greater than or equal to max_depth, a pit is set at the depression's local minimum elevation'; a negative value fills everything. pyflwdir treats valid cells next to nodata as edges (_get_edge), so masking the paleo-sea of each slice as nodata turns paleo-shoreline cells into outlets without further work. pysheds 0.5 fill_depressions is a full priority-flood with no depth limit, and detect_depressions returns only a boolean (filled != original). richdem FillDepressions(dem, epsilon, in_place, topology) also fills fully.

Sources: https://pypi.org/project/pyflwdir/0.6.0/ ; https://deltares.github.io/pyflwdir/latest/_generated/pyflwdir.dem.fill_depressions.html ; https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://pypi.org/project/whitebox/2.3.6/ ; https://pypi.org/project/pysheds/0.5/ ; https://doi.org/10.1080/13658810500433453

## Hydrology package status and capabilities (pick list)
- verdict: confirmed | confidence: high
- claim: 

(a) pyflwdir 0.6.0 (2026-11-10, MIT, Deltares, actively maintained): from_dem(...) returns a FlwdirRaster with upstream_area, accuflux, streams(min_sto), stream_order, basins, subbasins, hand, floodplains, classify_estuaries (river-width convergence), dem_adjust, upscale and vectorize. Pure Python with numba, works on numpy arrays. Recommended routing engine. (b) whitebox-workflows 2.0.6 (2026-06-14, licence 'MIT OR Apache-2.0', Rust runtime with Python bindings, cp39-abi3 wheel). It has an 'open' tier, WbEnvironment() with no licence, and a 'pro' tier. The bundled tool_taxonomy marks these as license_tier 'open' (source crate wbtools_oss): stochastic_depression_analysis, depth_in_sink, fill_depressions, fill_depressions_wang_and_liu, fill_depressions_planchon_and_darboux, breach_depressions_least_cost, breach_single_cell_pits, sink, impoundment_size_index, upslope_depression_storage, flatten_lakes, geomorphons, fetch_analysis, exposure_towards_wind_flux, mosaic, mosaic_with_feathering, turning_bands_simulation. The 2.x API changed recently (help: 'API is in active modernization'), so pin the version. (c) whitebox (opengeos) 2.3.6 (2025-02-23) is a subprocess wrapper that downloads the WhiteboxTools binary from whiteboxgeo.com at first use; it is a fallback. (d) pysheds 0.5 (2025-08-14): flowdir, accumulation, catchment, extract_river_network, compute_hand, distance_to_outlet, detect/fill pits, depressions and flats, resolve_flats (Barnes et al. method). Simple, but no partial filling. (e) richdem 0.3.4: last PyPI upload 2018-07-13, wheels only up to CPython 3.7, so not pip-installable on Python 3.13; GPLv3. Avoid it, or use the conda-forge build if one exists (not verified). (f) lidar 0.8.4 (2025-01-30, Qiusheng Wu, MIT): ExtractSinks(in_dem, min_size, out_dir, filled_dem=None, engine='whitebox'|'richdem'), DelineateDepressions(in_sink, min_size, min_depth, interval, out_dir) (level-set nested depression hierarchy), DelineateMounts(in_dem, min_size, min_height, interval, out_dir) (also useful for knolls). Citations: Wu et al. 2019 JAWRA doi 10.1111/1752-1688.12689; Wu 2021 JOSS 6(59):2965 doi 10.21105/joss.02965. Single maintainer with infrequent releases; usable, but wrap and test it.

Sources: https://pypi.org/project/pyflwdir/ ; https://deltares.github.io/pyflwdir ; https://pypi.org/project/whitebox-workflows/ ; https://pypi.org/project/whitebox/ ; https://github.com/opengeos/whitebox-python ; https://pypi.org/project/pysheds/ ; https://pypi.org/project/richdem/ ; https://github.com/r-barnes/richdem ; https://pypi.org/project/lidar/ ; https://github.com/opengeos/lidar ; https://doi.org/10.1111/1752-1688.12689 ; https://doi.org/10.21105/joss.02965

## Separating real depressions from artifacts: stochastic depression analysis (SDA)
- verdict: confirmed | confidence: high
- claim: 

The WbW stochastic_depression_analysis(dem, rmse, range, iterations=100) help says it outputs p_dep, the probability that each cell belongs to a depression, by adding simulated error fields and re-filling. This version takes the DEM's RMSE and builds the error histogram internally. It makes Gaussian white noise and smooths it with a Gaussian filter sized to the 'range' (correlation length, map units); the old Whitebox GAT tool used turning bands. It needs about 6–10x the DEM file size in RAM, and the filling step is not parallel. Reference: Lindsay & Creed 2005, PE&RS 71(9):1029–1036, 'Sensitivity of digital landscapes to artifact depressions in remotely-sensed DEMs'. The R whitebox package exposes wbt_stochastic_depression_analysis(dem, output, rmse, range, iterations=100). One LiDAR application (seen only as a search snippet) treated p_dep >= 0.7 over 100 iterations as 'real'. Related: Lindsay & Creed 2005, Hydrological Processes, doi 10.1002/hyp.5835, minimum-impact artifact removal. The 2006 paper 'Distinguishing actual and artefact depressions in digital elevation data' exists as a manuscript, but its journal and volume (believed Computers & Geosciences 32:1192–1204) were not confirmed. Caveat for this project: SDA uses one global RMSE, while CSMP multibeam (low error) and BlueTopo (variable, often coarser) differ. Either run SDA per data-source zone, or write a custom Monte Carlo that scales the error field by the BlueTopo per-cell uncertainty band (WbW turning_bands_simulation or gstools/scikit-gstat for correlated noise).

Sources: https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://jblindsay.github.io/ghrg/Whitebox/Help/StochasticDepressionAnalysis.html ; https://search.r-project.org/CRAN/refmans/whitebox/html/wbt_stochastic_depression_analysis.html ; https://zendy.io/title/10.1002/hyp.5835 ; https://instruct.uwo.ca/geog/380/restricted/Lindsay_Creed_geomorph.pdf

## Depression hierarchies and lake filling under runoff (paleolake test)
- verdict: confirmed | confidence: high
- claim: 

Barnes, Callaghan & Wickert 2021, 'Computing water flow through complex landscapes – Part 3: Fill–Spill–Merge: flow routing in depression hierarchies', Earth Surface Dynamics 9:105–121, doi 10.5194/esurf-9-105-2021. It simulates depressions filling with runoff, spilling into neighbours and merging; it ran 90–2,600x faster than Jacobi iteration in two case studies; the open-source code (97% test coverage) is on GitHub and Zenodo. It builds on the Part 2 depression-hierarchy data structure (Barnes et al. 2020, ESurf; pages not verified). Part 1 is FlowFill (Callaghan & Wickert 2019, ESurf 7:737–753). Andrew Wickert is also on the Monteleone/Wickert/Dixon SE Alaska poster cited in the spec, which makes him a natural contact for paleolake routing. Use: given a per-slice DEM and a paleo-runoff depth (P−E), Fill–Spill–Merge says which closed basins would have held standing water. That separates persistent lakes from dry hollows more physically than a depth threshold. The code is C++ (CLI and library), not pip-installable; build it in a container. The core priority-flood algorithm is Barnes, Lehman & Mulla 2014 (arXiv 1511.04463, 'Priority-Flood: An Optimal Depression-Filling and Watershed-Labeling Algorithm for Digital Elevation Models').

Sources: https://esurf.copernicus.org/articles/9/105/2021/ ; https://doaj.org/article/0a9361b6c1754ac7bd1940c540470d1a ; https://experts.umn.edu/en/publications/computing-water-flow-through-complex-landscapes-part-3-fill-spill/ ; https://esurf.copernicus.org/articles/7/737/2019/ ; https://arxiv.org/pdf/1511.04463

## Wave fetch / exposure tools
- verdict: confirmed | confidence: high
- claim: 

(1) R 'waver' 0.3.0 (CRAN, published 2023-09-24; Philippe Marchand and David Gill; maintainer Marchand). fetch_len(p, bearings, shoreline, dmax, spread, ...) gives point-to-shore distance per bearing, where bearings are the directions the wind comes from. fetch_len_multi(...) is the multi-point version; its default method='btree' only uses shoreline geometries inside a dmax buffer. wave_energy(...) computes energy flux from Hs and Tp (e.g. WAVEWATCH III) or from wind speed, fetch and depth (USACE Coastal Engineering Manual). The docs advise sf_use_s2(FALSE) for geographic coordinates. (2) NOAA WEMo, the Wave Exposure Model, is re-released as an open-source R package, MSE-NCCOS-NOAA/WEMo, installed with remotes::install_github. It is a development version (0.0.0.9100, repo updated Aug 2026). It estimates wave height and energy from wind, bathymetry and fetch, can fetch NOAA wind and bathymetry data, and has RWE (Representative Wave Energy, linear wave theory plus ray tracing) and REI (Relative Exposure Index) modes. The ArcGIS versions are frozen. Original: Malhotra & Fonseca 2007, NOAA Tech. Memo. NOS NCCOS 65. (3) R 'windfetch' (Blake Seers, successor to 'fetchR') computes fetch vectors from a coastline polygon; current CRAN status not verified. (4) Python: no maintained pip package found. KennethTM/WindFetch is raster-based with minor-direction averaging but old (imports the 'gdal' module). Ratven666/BreachTheBeach is a coastline-to-fetch ray tracer with SMB wave estimation (Russian README; licence and maintenance unknown). (5) WbW/WBT fetch_analysis(dem, azimuth, hgt_inc) gives the upwind distance to a topographic obstacle (Lapen & Martz 1993), with negative values where truncated at the DEM edge. exposure_towards_wind_flux(dem, azimuth, max_dist) is Böhner & Antonić's terrain exposure. These are land-surface tools; fetch_analysis can be repurposed by setting paleo-sea cells to one flat level and land to a high value. (6) The OSGeo GRASS tutorial 'Estimating Wind Fetch' (Python with GRASS) weights fetch by directional wind frequency. (7) Burrows, Harvey & Robb 2008, MEPS 353:1–12, doi 10.3354/meps07284: on a 200 m grid, average fetch explained more than 50% of PC1 of rocky-shore community composition, and adding wind data had negligible effect. This supports an unweighted or lightly weighted fetch index when paleo-winds are unknown.

Sources: https://cran.r-project.org/web/packages/waver/index.html ; https://search.r-project.org/CRAN/packages/waver/waver.pdf ; https://github.com/MSE-NCCOS-NOAA/WEMo ; https://mse-nccos-noaa.github.io/WEMo/articles/getting-started.html ; https://coastalscience.noaa.gov/news/new-version-of-wave-exposure-tool-now-publicly-available/ ; https://repository.library.noaa.gov/view/noaa/9331 ; https://rdrr.io/github/blasee/windfetch/man/windfetch.html ; https://github.com/KennethTM/WindFetch ; https://github.com/Ratven666/BreachTheBeach ; https://grass-tutorials.osgeo.org/content/tutorials/windfetch/windfetch.html ; https://int-res.com/abstracts/meps/v353/p1-12 ; https://pypi.org/project/whitebox-workflows/2.0.6/

## Recommended fetch implementation for paleo-shorelines
- verdict: new_information | confidence: medium
- claim: Spec: 'Wave exposure from open-water distance in each direction'

Recommendation (design, not a citation): write an in-house numba ray-caster on each slice's land/sea mask, about 100 lines. Grid it at 50–100 m (Burrows et al. used 200 m). Cast 36 primary bearings at 10° (or 16 at 22.5°), each averaged over ±3 sub-rays at 3–5° in the effective-fetch style of WEMo and CEM, and cap at dmax (for example 50–200 km). Rays leaving the model domain over open water get an 'ocean-exposed' flag instead of a finite fetch, because the outer Santarosae coast is swell-dominated and fetch-limited wind-wave indices underestimate it there. Exposure index: E = Σ_θ F(θ)·w(θ). Variants: w uniform (Burrows-style average fetch); w = wind-direction frequency × U² (REI-like); and a swell-window variant counting open rays in the dominant swell sector. Run modern-climate weights (e.g. NDBC/CDIP buoys or ERA5) only as a sensitivity case, because late-glacial winds differ. The domain must include the paleo-mainland coast and all islands of each slice so channel sheltering is captured. Cross-check a subset of points against waver::fetch_len_multi or WEMo through an R script rule.

Sources: https://int-res.com/abstracts/meps/v353/p1-12 ; https://cran.r-project.org/web/packages/waver/index.html ; https://github.com/MSE-NCCOS-NOAA/WEMo ; https://pypi.org/project/numba/

## Landform classification: geomorphons, TPI/BPI, curvature
- verdict: confirmed | confidence: high
- claim: 

WbW/WBT geomorphons(dem, search=50 cells, threshold=0.0 deg flatness, fdist=0, skip=0, forms=True, residuals=False). With forms=True it outputs the 10 classes of Jasiewicz et al. (2013): 1 flat, 2 peak/summit, 3 ridge, 4 shoulder, 5 spur, 6 slope, 7 hollow, 8 footslope, 9 valley, 10 pit. Otherwise it returns the raw ternary code (3^8 = 6561). Other open-tier WbW tools: multiscale_topographic_position_image, max_elevation_deviation, deviation_from_mean_elevation, relative_topographic_position, multiscale_topographic_position_class, pennock_landform_classification, elev_relative_to_min_max, percent_elev_range, openness, ruggedness_index, multiscale_roughness, plan/profile/min/max curvature, slope. xdem 0.2.3 get_terrain_attribute offers slope, aspect, hillshade, profile/tangential/planform/flowline/max/min curvature, topographic_position_index, terrain_ruggedness_index, roughness, rugosity, fractal_roughness and texture_shading. xarray-spatial 0.10.20 (2026-10/12; 1.0.0rc1 out) is very active (38 releases since 2025) and covers slope, aspect, curvature and focal statistics on xarray. GRASS r.geomorphon is the reference implementation (not verified this session). Mapping to spec factors: terraces = flat/shoulder/footslope at low slope above a stream or shore; knolls = peak/ridge/spur or lidar.DelineateMounts; drowned valleys and channels = valley/hollow plus the flow network; closed basins = pit plus the depression analysis.

Sources: https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://pypi.org/project/whitebox/2.3.6/ ; https://pypi.org/project/xdem/0.2.3/ ; https://pypi.org/project/xarray-spatial/ ; https://grass.osgeo.org/grass-stable/manuals/r.geomorphon.html

## Seafloor-specific landform methods and cliff detection (literature pointers)
- verdict: unverified | confidence: medium
- claim: 

From memory; not checked this session. Bathymetric Position Index (BPI) at fine and broad scales, i.e. TPI applied to bathymetry: Lundblad et al. 2006, Marine Geodesy 29(2):89–111, doi 10.1080/01490410600738021. Benthic Terrain Modeler: Walbridge et al. 2018, Geosciences 8(3):94, doi 10.3390/geosciences8030094 (ArcGIS Python toolbox, so ArcPy-dependent). BRESS geomorphon-based seafloor segmentation: Masetti et al. 2018, Geosciences 8(1):14, doi 10.3390/geosciences8010014. R MultiscaleDTM (Ilich et al. 2023, Transactions in GIS) gives multiscale BPI/TPI, slope, curvature and rugosity on terra and was designed with bathymetry in mind. Coastal cliff top/toe detection: Swirad & Young 2022, 'CliffDelineaTool v1.2.0', Geoscientific Model Development 15:1499–1512, doi 10.5194/gmd-15-1499-2022 (California cliffs). Practical cliff rule for this pipeline: slope above about 35–45° sustained over 2 or more cells with local relief above about 5–10 m, intersected with CSMP 'rock' substrate. It is only meaningful where resolution is 2–5 m (CSMP). Record data resolution as a findability covariate so coarse BlueTopo areas are not scored as cliff-free.

Sources: https://doi.org/10.1080/01490410600738021 ; https://doi.org/10.3390/geosciences8030094 ; https://doi.org/10.3390/geosciences8010014 ; https://doi.org/10.5194/gmd-15-1499-2022

## elapid (MaxEnt in Python): API, defaults, and dependency caveats
- verdict: confirmed | confidence: high
- claim: 

elapid 1.0.4 (2026-06-12, MIT, Python >=3.11; Christopher B. Anderson; JOSS 2023, doi 10.21105/joss.04930). MaxentModel(feature_types=['linear','hinge','product'] by default (any of 'lqphta'), tau=0.5, transform='cloglog' (or 'raw' / 'logistic'), clamp=True, beta_multiplier=1.5, beta_lqp/hinge/threshold/categorical=1.0, n_hinge_features=10, n_threshold_features=10, use_lambdas='best', n_lambdas=100, class_weights=100, use_sklearn=False, random_state). The source comments that the R maxnet package also weights background 100:1, and the regularisation tables are maxnet's. Fitting uses glmnet's LogitNet when 'glmnet' imports (PyPI 'python-glmnet' 2.6.1, 2025-02-27, wheels cp310–cp313; the old 'glmnet' 2.2.1 dates from 2020). Otherwise it falls back to sklearn LogisticRegression(C, l1_ratio=1.0, solver='liblinear'). scikit-learn 1.10.0 (2026-12-09) deprecates both C (use alpha = 1/C; removal in 1.14) and liblinear (removal in 1.12), so pin scikit-learn<1.12 or install python-glmnet. Other API: NicheEnvelopeModel, EnsembleModel; sample_raster, sample_bias_file (draws background from a bias/target-group raster), sample_vector and sample_geoseries (background inside surveyed polygons), annotate (extract covariates), distance_weights, apply_model_to_rasters, zonal_stats, GeographicKFold (KMeans spatial folds), BufferedLeaveOneOut(distance) (after Ploton et al. 2020), checkerboard_split, permutation_importance_scores and partial_dependence_scores. No MESS, AOA or Boyce functions, so implement those.

Sources: https://pypi.org/project/elapid/1.0.4/ ; https://earth-chris.github.io/elapid/ ; https://doi.org/10.21105/joss.04930 ; https://pypi.org/project/python-glmnet/ ; https://pypi.org/project/scikit-learn/1.10.0/ ; https://www.nature.com/articles/s41467-020-18321-y

## scikit-learn 1.10 changes relevant to regularized/weighted logistic regression and clustering
- verdict: confirmed | confidence: high
- claim: 

From the scikit-learn 1.10.0 sdist (released 2026-12-09). LogisticRegression now uses alpha ('regularization strength that multiplies the penalty term (both L1 and L2)'; alpha = 1/C). C is deprecated in 1.10 and removed in 1.14. l1_ratio defaults to 0.0 (pure L2) since 1.8; 1.0 is pure L1. dual and intercept_scaling are deprecated. liblinear is deprecated (removal 1.12). fit() still accepts sample_weight, which is how infinitely weighted logistic regression is done: weight presences 1 and background W >> 1. Spatial-CV splitters in model_selection: GroupKFold, StratifiedGroupKFold, LeaveOneGroupOut, LeavePGroupsOut, GroupShuffleSplit, PredefinedSplit. sklearn.cluster.HDBSCAN has been present since 1.3, so the separate 'hdbscan' package (0.8.44, 2026-06-01) is optional. Pin scikit-learn and write code against alpha / l1_ratio.

Sources: https://pypi.org/project/scikit-learn/1.10.0/ ; https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html ; https://scikit-learn.org/stable/modules/generated/sklearn.cluster.HDBSCAN.html ; https://pypi.org/project/hdbscan/

## MaxEnt = Poisson point process = infinitely weighted logistic regression; target-group background
- verdict: unverified | confidence: medium
- claim: Spec: 'Fit a simple model (regularized logistic regression or MaxEnt) ... background points from surveyed ground'

The theory is standard, but none of these citations could be re-checked this session (search budget gone). Fithian & Hastie 2013, 'Finite-sample equivalence in statistical models for presence-only data', Annals of Applied Statistics 7(4):1917–1939, doi 10.1214/13-AOAS667: MaxEnt equals an inhomogeneous Poisson point process and equals logistic regression with background weights tending to infinity ('infinitely weighted logistic regression', IWLR); slope coefficients agree and only the intercept differs. Warton & Shepherd 2010, AoAS 4(3):1383–1402, doi 10.1214/10-AOAS331: point-process models solve the pseudo-absence problem. Renner et al. 2015, Methods Ecol. Evol. 6:366–379, doi 10.1111/2041-210X.12352: practical PPP guidance, including down-weighted Poisson regression (DWPR) and checking that results are stable as background count grows. Phillips et al. 2017, Ecography 40:887–893, doi 10.1111/ecog.03049: open-source maxnet and the cloglog output. Phillips et al. 2009, Ecological Applications 19(1):181–197, doi 10.1890/07-2153.1: target-group background, i.e. sampling background with the same bias as the presences. Here the target group is the polygons of systematically surveyed island ground, optionally weighted by survey intensity. Fithian et al. 2015, MEE 6:424–438, doi 10.1111/2041-210X.12242: bias correction by pooling survey data. Valavi et al. 2022, Ecological Monographs 92(1):e01486, doi 10.1002/ecm.1486: benchmark of presence-only methods with reproducible code. Practical consequences, which are robust: (i) ranking depends only on slopes, so absolute 'probability' is meaningless; (ii) use many background points (10^4 or more) and show that coefficients are stable when the count is doubled; (iii) the intercept is unidentified without prevalence.

Sources: https://doi.org/10.1214/13-AOAS667 ; https://doi.org/10.1214/10-AOAS331 ; https://doi.org/10.1111/2041-210X.12352 ; https://doi.org/10.1111/ecog.03049 ; https://doi.org/10.1890/07-2153.1 ; https://doi.org/10.1111/2041-210X.12242 ; https://doi.org/10.1002/ecm.1486

## Bayesian logistic / point-process with informative priors (Braje et al. expert weights as priors)
- verdict: confirmed | confidence: high
- claim: Review: 'use Braje expert weights as a prior (Bayesian logistic), not only fallback'

Tooling confirmed. PyMC 6.5.0 (2026-12-11, Apache-2.0, PyTensor backend, Python >=3.12,<3.16; 30 releases since 2025), bambi 0.22.0 (2026-11-28, MIT) and ArviZ 1.3.0 (2026-08-11, the refactored 1.x line). In bambi, bmb.Prior(name, auto_scale=True, dist=None, noncentered=None, **params) takes any PyMC distribution name. A 'bernoulli' family with logit link is built in and formula offset() terms are supported. bambi has no per-observation likelihood weights, so for the weighted point-process (IWLR/DWPR) likelihood write the model in PyMC directly: log L = Σ_presences log λ(x_i) − Σ_background a_j λ(x_j), added with pm.Potential, where a_j is the area each background point represents. Use bambi only for quick unweighted use-availability logistic fits. Prior construction (design recommendation): standardise covariates; centre each slope prior on the sign and relative rank of the Braje expert weight, for example Normal(μ_k = s·w_k, σ = 0.5–1). Run a prior-sensitivity analysis: expert prior, weakly-informative Student-t / Cauchy(0, 2.5) per Gelman et al. 2008 AoAS doi 10.1214/08-AOAS191 (unverified), and a regularised horseshoe per Piironen & Vehtari 2017 EJS doi 10.1214/17-EJS1337SI (unverified). Report the posterior probability that each cell is in the top-k, not just the mean score.

Sources: https://pypi.org/project/pymc/6.5.0/ ; https://www.pymc.io ; https://pypi.org/project/bambi/0.22.0/ ; https://bambinos.github.io/bambi/ ; https://pypi.org/project/arviz/ ; https://doi.org/10.1214/08-AOAS191 ; https://doi.org/10.1214/17-EJS1337SI

## Other GLM engines for penalized/weighted Poisson or binomial fits
- verdict: confirmed | confidence: medium
- claim: 

glum 3.5.0 (2026-11-16, BSD, Quantco) is very active; GeneralizedLinearRegressor supports Poisson and binomial families, elastic-net penalties and sample_weight (API details from memory), which fits DWPR well. statsmodels 0.15.0 (2026-08-27) offers unpenalised or lightly penalised GLMs with weights and full inference (SEs and profile likelihood), useful for a 2–3-covariate model. skglm 0.5 (2025-07-29) is a fast sparse-GLM solver. R alternatives that are clearly stronger for small-sample SDM tuning: maxnet plus ENMeval 2.0 (Kass et al. 2021, MEE 12:1602–1608, doi 10.1111/2041-210X.13628 — unverified), whose jackknife partitions suit n < 25; ppmlasso; inlabru for log-Gaussian Cox processes (probably over-parameterised at n≈20). Snakemake can call R scripts as rules, so these can sit beside the Python code.

Sources: https://pypi.org/project/glum/ ; https://pypi.org/project/statsmodels/ ; https://pypi.org/project/skglm/ ; https://doi.org/10.1111/2041-210X.13628

## How many covariates for ~20 sites
- verdict: partially_confirmed | confidence: medium
- claim: Review: '9 factors too many for 20 sites'

The direction agrees with standard guidance, but the citations are from memory (unverified this session). Peduzzi et al. 1996 (J. Clin. Epidemiol. 49:1373–1379) gives about 10 events per variable for unpenalised logistic regression, i.e. about 2 covariates for 20 sites. Small-sample SDM literature: van Proosdij et al. 2016, Ecography 39:542–552, doi 10.1111/ecog.01509 (minimum about 14–25 records depending on prevalence); Pearson et al. 2007, J. Biogeogr. 34:102–117, doi 10.1111/j.1365-2699.2006.01594.x (jackknife significance test for n < 25); Shcheglovitova & Anderson 2013, Ecol. Model. 269:9–17, doi 10.1016/j.ecolmodel.2013.08.011, and Galante et al. 2018, Ecography 41:726–736, doi 10.1111/ecog.02909 (higher regularisation and simpler feature classes for small n). Recommendation: pre-register 3–5 linear covariates (e.g. distance to paleo-freshwater, distance to contemporaneous shore, a shelter/fetch index, terrace/flat class, rocky-shore proximity). In elapid use feature_types=['linear'] or ['linear','quadratic'] with beta_multiplier 2–4, never the default hinge+product. Let the Bayesian priors carry the expert information.

Sources: https://doi.org/10.1111/ecog.01509 ; https://doi.org/10.1111/j.1365-2699.2006.01594.x ; https://doi.org/10.1016/j.ecolmodel.2013.08.011 ; https://doi.org/10.1111/ecog.02909

## Spatial cross-validation tooling in Python
- verdict: confirmed | confidence: high
- claim: Spec: 'Spatial cross-validation on island sites: train on some areas, test on others'

verde 1.9.0 (2026-03-19, BSD-3, Fatiando a Terra; JOSS doi 10.21105/joss.00957) provides BlockKFold(spacing=float|(s_north,s_east) or shape=(n_north,n_east), n_splits, shuffle=False, random_state, balance=True), BlockShuffleSplit, train_test_split and cross_val_score. Its blocks follow sklearn's splitter interface on coordinates. elapid 1.0.4 has GeographicKFold(n_splits, random_state) (KMeans on xy) and BufferedLeaveOneOut(distance), which drops training points within a buffer of each test point (Ploton et al. 2020, Nat. Commun.). spatial-kfold 0.0.4 (2025-06-22, GPL-3) does leave-region-out resampling designed to plug into sklearn LeaveOneGroupOut; its README cites Meyer et al. 2019 (Ecol. Model. 411, doi 10.1016/j.ecolmodel.2019.108815), Schratz et al. 2019 (Ecol. Model. 406:109–120, doi 10.1016/j.ecolmodel.2019.06.002) and blockCV (bioRxiv doi 10.1101/357798). scikit-learn GroupKFold / LeaveOneGroupOut take any group label (block id, island, cluster). scikit-gstat 1.0.27 (2026-10-28) can estimate covariate or residual autocorrelation range to size blocks (blockCV's cv_spatial_autocor does this in R). Recommendation for about 20 sites on 3–4 modern islands: leave-one-island-out (or leave-one-spatial-cluster-out, with sites clustered at a 2–5 km linkage distance) via LeaveOneGroupOut. Draw background for each fold only from that fold's surveyed area. Pool held-out predictions across folds before computing metrics. Add buffered LOO as a second view.

Sources: https://pypi.org/project/verde/1.9.0/ ; https://www.fatiando.org/verde ; https://doi.org/10.21105/joss.00957 ; https://pypi.org/project/elapid/1.0.4/ ; https://pypi.org/project/spatial-kfold/ ; https://pypi.org/project/scikit-gstat/ ; https://doi.org/10.1016/j.ecolmodel.2019.108815 ; https://doi.org/10.1016/j.ecolmodel.2019.06.002 ; https://doi.org/10.1101/357798

## R spatial CV and area-of-applicability packages (blockCV, CAST)
- verdict: unverified | confidence: medium
- claim: 

CRAN mirrors and GitHub were unreachable from this session, so versions were not checked. From memory: blockCV v3.x (Valavi et al. 2019, MEE 10:225–232, doi 10.1111/2041-210X.13107) renamed its functions in 2023 to cv_spatial, cv_cluster, cv_buffer, cv_nndm, cv_spatial_autocor, cv_similarity and cv_plot. CAST (Hanna Meyer) provides aoa(), trainDI(), nndm(), knndm(), CreateSpacetimeFolds(), ffs() and geodist(). Area of applicability: Meyer & Pebesma 2021, 'Predicting into unknown space? Estimating the area of applicability of spatial prediction models', MEE 12(9):1620–1633, doi 10.1111/2041-210X.13650. NNDM LOO: Milà et al. 2022, MEE 13:1304–1316, doi 10.1111/2041-210X.13851. kNNDM: Linnenbrink et al. 2024, GMD 17:5897–5912, doi 10.5194/gmd-17-5897-2024. Roberts et al. 2017, Ecography 40:913–929, doi 10.1111/ecog.02881 is the standard reference for blocked CV. No Python AOA package exists on PyPI: the names 'aoa', 'pyaoa', 'area-of-applicability' and 'pycast' were checked and are unrelated or missing. Implement AOA in Python with sklearn NearestNeighbors: DI = distance in importance-weighted standardised predictor space to the nearest training point, divided by mean pairwise training distance; threshold = Q3 + 1.5·IQR of the CV-based training DI. Or call CAST through an R Snakemake rule.

Sources: https://doi.org/10.1111/2041-210X.13107 ; https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.1111/2041-210X.13851 ; https://doi.org/10.5194/gmd-17-5897-2024 ; https://doi.org/10.1111/ecog.02881 ; https://pypi.org/project/aoa/

## Extrapolation detection (MESS / ExDet) for the land-to-sea covariate shift
- verdict: partially_confirmed | confidence: medium
- claim: Review: 'Fixes: MESS/extrapolation map; space-for-time analogs'

No Python package provides MESS: it is absent from elapid's API (confirmed) and nothing turned up on PyPI. The formula is short; Elith, Kearney & Phillips 2010, MEE 1:330–342, doi 10.1111/j.2041-210X.2010.00036.x (citation unverified this session). For each variable, f = % of reference (training-background) values below p. Similarity = 100·(p−min)/(max−min) if f = 0; 2f if 0 < f ≤ 50; 2(100−f) if 50 ≤ f < 100; 100·(max−p)/(max−min) if f = 100. MESS = the minimum over variables, which is negative outside the range; MoD = the argmin variable. ExDet NT1/NT2 (Mesgaran et al. 2014, Diversity & Distributions 20:1147–1159, doi 10.1111/ddi.12209, unverified) also catches novel covariate combinations through Mahalanobis distance. R: predicts::mess (terra) or dismo::mess (legacy). Use MESS/MoD plus AOA as hard masks or reporting layers, so submerged cells outside the training envelope are flagged, e.g. 'distance to contemporaneous shore ≈ 0' when every training site sat inland.

Sources: https://doi.org/10.1111/j.2041-210X.2010.00036.x ; https://doi.org/10.1111/ddi.12209 ; https://pypi.org/project/elapid/1.0.4/

## Small-n uncertainty of the success criterion ('top 10% holds ≥ half of held-out sites')
- verdict: corrected | confidence: high
- claim: Review: '~20 sites → "half in top 10%" ±~20 pts; compare with 10% chance null'

Exact binomial calculation done this session (independent sites assumed). For n = 20, passing needs ≥ 10 sites in the top 10% of area. P(pass | random model, p = 0.10) = 7.2e-6. The 95% Clopper–Pearson CI for exactly 10/20 is 0.272–0.728, about ±23 points, a little wider than the review's ±20. Power if the true capture rate is 0.5 is 0.59; if it is 0.7, 0.98. Other n: n=10 needs ≥5, CI 0.187–0.813; n=12 needs ≥6, CI 0.211–0.789; n=15 needs ≥8, CI 0.266–0.787, power 0.50 at true 0.5; n=25 needs ≥13, CI 0.313–0.722. Kvamme gain at the pass threshold = 1 − 0.10/0.50 = 0.80. Implications: (i) beating chance is easy, so the criterion mainly tests whether the capture rate is about 0.5 or more, and it fails about 40% of the time even when the true rate is exactly 0.5. (ii) Sites are spatially clustered, so the binomial CI is too narrow; use a cluster (block) bootstrap over spatial clusters or islands, and a Monte Carlo null that drops n random points into the surveyed area. (iii) Pre-register the evaluation domain as the surveyed land of each fold, not all land, or survey bias inflates the score. scipy 1.18.1 has binomtest(k, n, p=0.1).proportion_ci(method='exact'|'wilson'|'wilsoncc') and scipy.stats.bootstrap(..., method='BCa'|'percentile'|'basic'); with n ≈ 20 clusters, prefer percentile over BCa (judgement call).

Sources: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://pypi.org/project/scipy/1.18.1/

## Evaluation metrics for archaeological predictive models: Kvamme gain and continuous Boyce index
- verdict: unverified | confidence: medium
- claim: 

No maintained Python package for either metric was found on PyPI ('boyce' is an unrelated SQL tool; no 'boyce-index'), so implement both, about 30 lines. Kvamme gain G = 1 − (%area / %sites) for the high-score zone (Kvamme 1988, 'Development and testing of quantitative models', in Judge & Sebastian (eds), Quantifying the Present and Predicting the Past, US BLM, Denver, pp. 325–428; unverified). Report a gain curve over area fractions of 1–50%, with the 10% point as the headline. Continuous Boyce index (Boyce et al. 2002, Ecol. Model. 157:281–300, doi 10.1016/S0304-3800(02)00200-4; Hirzel et al. 2006, Ecol. Model. 199:142–152, doi 10.1016/j.ecolmodel.2006.05.017; both unverified): slide a window about 1/10 of the score range wide across the scores. In each window compute P/E = (fraction of held-out sites in window) / (fraction of evaluation-area cells in window), then take the Spearman ρ between window midpoint and P/E. With about 20 sites the index is very noisy, so report it with a cluster-bootstrap CI and treat it as secondary to the gain curve. R references: ecospat::ecospat.boyce (Di Cola et al. 2017, Ecography), modEvA::Boyce, enmSdmX::evalContBoyce (statuses unverified). Avoid AUC as the headline: with presence-background data it depends on background extent.

Sources: https://doi.org/10.1016/S0304-3800(02)00200-4 ; https://doi.org/10.1016/j.ecolmodel.2006.05.017 ; https://pypi.org/project/boyce/

## Clustering high-score cells into ≤20 targets
- verdict: confirmed | confidence: medium
- claim: Spec: 'Group high-scoring cells into at most 20 target areas'

Versions confirmed: scikit-image 0.26.0 (2026-10-27), scipy 1.18.1, sklearn 1.10.0 (DBSCAN, and HDBSCAN since 1.3), hdbscan 0.8.44, rasterio 1.5.2 (features.shapes / rasterize), exactextract 0.3.0 and rasterstats 0.23.0 for zonal stats, geopandas 1.2.1. Recommended raster-native approach, with function names from long-stable APIs (not re-read this session): threshold the final score at a fixed quantile of eligible submerged area (e.g. top 1–5%); label with scipy.ndimage.label or skimage.measure.label (8-connectivity); drop components below a minimum area; split large components with skimage.segmentation.watershed on −score, using markers from skimage.feature.peak_local_max with min_distance about 1–2 km. Rank components by summed or peak score (choose and document); greedily keep the top 20 with a minimum separation; polygonise with rasterio.features.shapes. Per target, store depth range, drowning-age window, the three component scores (habitat, survival, findability), top contributing covariates and the recommended survey method. DBSCAN or HDBSCAN on cell centroids is an alternative but adds less than connected components on a regular grid.

Sources: https://pypi.org/project/scikit-image/ ; https://scikit-image.org/docs/stable/api/skimage.measure.html ; https://pypi.org/project/scikit-learn/1.10.0/ ; https://pypi.org/project/hdbscan/ ; https://pypi.org/project/rasterio/1.5.2/ ; https://pypi.org/project/exactextract/ ; https://pypi.org/project/rasterstats/

## Generalising public maps to ≥5 km and keeping targets un-reconstructable
- verdict: new_information | confidence: medium
- claim: Spec acceptance: 'Public maps are generalized to a coarse grid (5 km or coarser)'; Review: 'Publishing fitted model + configs lets anyone regenerate the precise target map'

Recommended approach (design, using standard tools). Aggregate onto a fixed 5 km square grid in UTM, snapped to multiples of 5,000 m from a published origin and not fitted to the data. Use xarray .coarsen(x=k, y=k, boundary='trim').max(), or rasterio reproject with Resampling.max for a 'contains any target / high class' layer. Publish ordinal classes (3–4 bins), not continuous scores. Suppress or merge cells where a single small target would be identifiable. Never publish the fine-resolution score raster, fitted coefficients or private configs: the factor layers come from public bathymetry, so coefficients plus code reproduce the map. h3 4.5.1 (2026-11-18) can serve hexagonal generalisation if wanted; check H3 cell areas in its docs before choosing a resolution (not verified here). Add a unit test that loads every file under public/ and asserts pixel size ≥ 5,000 m and no vector geometry smaller than one grid cell.

Sources: https://docs.xarray.dev ; https://pypi.org/project/h3/ ; https://uber.github.io/h3-py/ ; https://rasterio.readthedocs.io/

## Pipeline orchestration and configuration
- verdict: confirmed | confidence: high
- claim: Spec acceptance: 'One command rebuilds every layer and target for a study area'

Snakemake 9.27.2 (2026-11-15, MIT; about 99 releases since 2025, very active) handles file-based DAGs with wildcards such as {area}/{slice}. snakemake.utils.validate(data, schema, set_default=True) checks config dicts or pandas frames against a JSON- or YAML-format JSON Schema (confirmed in source). It also runs R scripts and produces HTML reports. DVC 3.67.1 (2026-03-31, Apache-2.0) handles data versioning and remotes with a simpler, stage-based DAG. hydra-core 1.3.8 (2026-10-25; home moved to github.com/hydra-ecosystem/hydra; 1.4.0rc3 pending), omegaconf 2.4.0 and hydra-zen 0.17.2 are maintained, but Hydra's multirun overlaps with Snakemake's DAG and adds complexity. pydantic 2.14.4 and pydantic-settings 2.16.4 are very active. Recommendation: Snakemake as the single entry point (`snakemake --cores N --config area=santarosae`, or a thin Makefile target `make area=santarosae`). Typed pydantic models (model_config = ConfigDict(extra='forbid')) validate configs/{area}.yaml at load time, and a JSON Schema exported from those models goes to snakemake.utils.validate. Overlay an optional private/config.local.yaml (site file paths, fitted parameters) only if it exists. Skip Hydra. Add DVC only if raw-data versioning becomes a problem; otherwise keep a sha256 manifest of downloaded inputs.

Sources: https://pypi.org/project/snakemake/9.27.2/ ; https://snakemake.readthedocs.io ; https://pypi.org/project/dvc/ ; https://dvc.org/doc ; https://pypi.org/project/hydra-core/ ; https://github.com/hydra-ecosystem/hydra ; https://pypi.org/project/pydantic/ ; https://pypi.org/project/pydantic-settings/

## Keeping private data out of git
- verdict: partially_confirmed | confidence: medium
- claim: Spec acceptance: 'Known-site coordinates and targets live only in the git-ignored private folder'

Confirmed: pre-commit 4.7.0 (2026-10-12). pre-commit-hooks 6.0.0 (2025-08-09) provides hook ids check-added-large-files, detect-private-key, check-merge-conflict, forbid-new-submodules, no-commit-to-branch, check-yaml and end-of-file-fixer. nbstripout 0.9.2 (2026-11-17) strips notebook outputs, which matters because plotted maps and printed DataFrames can leak coordinates. git-filter-repo 2.47.0 (2024-12-04) purges anything committed by mistake. detect-secrets 1.5.0's last release was 2024-05-06, so it is stale. Not verifiable this session (GitHub blocked): gitleaks, the maintained Go secret scanner with a pre-commit hook (preferred over awslabs/git-secrets, which targets AWS keys), and SOPS, git-crypt or age for encrypting shared private files. Key point: secret scanners do NOT detect coordinates. Add a local pre-commit hook that (a) rejects staged files under private/ or data/ and any *.gpkg, *.shp, *.geojson, *.kml, *.kmz, *.tif or *.csv outside public/ and tests/fixtures/; (b) greps staged text for lat/lon or UTM-easting/northing patterns inside the study-area bounding box. Pair it with .gitignore entries (private/, data/, *.tif, outputs/) and a CI test that `git ls-files` lists nothing under private/.

Sources: https://pypi.org/project/pre-commit/ ; https://pre-commit.com ; https://pypi.org/project/pre-commit-hooks/6.0.0/ ; https://github.com/pre-commit/pre-commit-hooks ; https://pypi.org/project/nbstripout/ ; https://pypi.org/project/git-filter-repo/ ; https://pypi.org/project/detect-secrets/ ; https://github.com/gitleaks/gitleaks

## Distance and cost-distance covariates; time-matched sampling across slices
- verdict: new_information | confidence: medium
- claim: Review: 'Background points need ages sampled from site-age distribution'

Design recommendation using standard functions (not re-read this session). Euclidean distance to features: scipy.ndimage.distance_transform_edt on boolean rasters (streams, lakes, shoreline, rocky shore), multiplied by the pixel size. Walking cost ('within a short walk of water'): skimage.graph.MCP_Geometric with a Tobler-hiking-function cost from slope, or WbW cost-distance tools. Time matching: hold the factors as an xarray DataArray with dims (slice, y, x). Give each presence the slice nearest its calibrated age, sample background ages from the kernel-smoothed site-age distribution, and extract all values in one call with vectorised .sel(slice=xr.DataArray(ages), x=xr.DataArray(xs), y=xr.DataArray(ys), method='nearest'). Per-cell time of drowning: np.interp of elevation onto the inverted (monotonic) sea-level curve; this also drives the continuous 'near-shore window' the review asked for.

Sources: https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.distance_transform_edt.html ; https://scikit-image.org/docs/stable/api/skimage.graph.html ; https://docs.xarray.dev/en/stable/user-guide/indexing.html

# PROCEDURES

## P0. Create the Python environment (pins as of 2026-12-19)
1. Create a conda-forge env with Python 3.13 (rioxarray 0.25.2 requires >=3.13; pymc 6.5.0 requires <3.16): python=3.13 gdal>=3.11 rasterio=1.5 pyproj=3.8 geopandas=1.2 shapely=2.2 xarray dask scipy scikit-image numba.
2. pip install: rioxarray==0.25.* rio-cogeo==7.* odc-geo pyflwdir==0.6.* whitebox-workflows==2.0.6 xdem==0.2.* elapid==1.0.4 python-glmnet==2.6.* 'scikit-learn>=1.10,<1.12' verde==1.9.* scikit-gstat pymc==6.5.* bambi==0.22.* arviz==1.3.* glum statsmodels hdbscan exactextract rasterstats h3 noaabathymetry==0.8.* noaa-coops snakemake==9.* pydantic==2.* pydantic-settings pre-commit nbstripout.
3. Optional: whitebox==2.3.6 (WBT binary wrapper; downloads from whiteboxgeo.com on first use), lidar==0.8.4 (level-set depression hierarchy). Avoid richdem from PyPI (wheels end at cp37).
4. Optional R (for cross-checks via Snakemake script: rules): waver 0.3.0, WEMo (remotes::install_github('MSE-NCCOS-NOAA/WEMo')), blockCV, CAST, ENMeval/maxnet, ecospat. Check that CRAN versions are current; that could not be done this session.
5. Commit environment.yml plus a lock file (conda-lock or pip freeze). Note: scikit-learn 1.10 deprecates LogisticRegression C and liblinear, so code against alpha/l1_ratio and keep elapid on the glmnet path.
Sources: https://pypi.org/project/rioxarray/ ; https://pypi.org/project/pymc/ ; https://pypi.org/project/elapid/ ; https://pypi.org/project/python-glmnet/ ; https://pypi.org/project/scikit-learn/1.10.0/ ; https://pypi.org/project/richdem/

## P1. Build one seamless topo-bathymetric surface (surface.py)
1. Fetch BlueTopo for the AOI: `nbs fetch -d data/raw/bluetopo -g configs/aoi.gpkg` then `nbs mosaic -d data/raw/bluetopo` (per-UTM-zone VRT; keep the uncertainty and contributor bands).
2. Collect CSMP bathymetry blocks and onshore DEM tiles. Read each one's horizontal and vertical datum from its metadata and record them in a manifest with sha256 checksums.
3. Pick the target grid: EPSG:6340 (NAD83(2011) UTM 11N) plus NAVD88 heights. Choose a regional resolution (e.g. 10–20 m) plus a high-resolution 2–5 m product inside CSMP coverage. Use target-aligned pixels (-tap).
4. Convert vertical datums (VDatum for tidal datums; PROJ/pyproj geoid grids for ellipsoid ↔ NAVD88). Use noaa-coops to get station MSL−NAVD88 offsets so the sea-level curve (relative to present MSL) is expressed in NAVD88.
5. Warp every source to the target grid: gdal.Warp / `gdal raster reproject`, -r average when downsampling, bilinear when upsampling, float32, explicit nodata.
6. In each overlap band (e.g. CSMP vs BlueTopo near the 3-nmi line, topo vs bathy at the shoreline), difference the two surfaces, compute median and NMAD (xdem.spatialstats.nmad), and fit xdem.coreg VerticalShift (or Deramp / BlockwiseCoreg if the bias is spatially variable). Apply the correction to the lower-priority source.
7. Blend: priority CSMP > onshore lidar > BlueTopo > coarser fill. Feather over a band of a few hundred metres with weights from scipy.ndimage.distance_transform_edt to each source's valid-data edge (w = d1^2/(d1^2+d2^2)), via a rasterio.merge callable or numpy. WbW mosaic_with_feathering works for two rectangular inputs but measures distance to the grid edge, not the data edge.
8. Also write a 'source_id' raster and a 'vertical uncertainty' raster (BlueTopo uncertainty band; NMAD from overlaps for CSMP). They feed SDA and findability.
9. Seam QA: compute hillshade, slope, profile curvature and (after P2) flow accumulation, and check for linear artefacts parallel to the 3-nmi seam and to survey-block edges. Overlay the SDSU-mapped paleochannels. If channels run along the seam, widen the feather band or re-fit the bias.
10. Write COGs (rio-cogeo) to data/derived/; add the step as a Snakemake rule.
Sources: https://pypi.org/project/noaabathymetry/ ; https://pypi.org/project/GDAL/3.13.4/ ; https://pypi.org/project/rasterio/1.5.2/ ; https://pypi.org/project/xdem/0.2.3/ ; https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://pypi.org/project/noaa-coops/ ; https://vdatum.noaa.gov/

## P2. Per-slice hydrology that keeps real paleolakes (factors.py: water)
1. For each slice, mask cells below the slice's sea level as nodata (the paleo-sea). In pyflwdir, valid cells next to nodata become outlets, so the paleo-shoreline drains everything.
2. Estimate the DEM error model: RMSE and correlation range per data-source zone from overlap differences (xdem sample_empirical_variogram / infer_spatial_correlation_from_stable, or scikit-gstat), cross-checked against BlueTopo per-cell uncertainty.
3. Run WbW stochastic_depression_analysis(dem, rmse, range, iterations>=100) per zone; this gives p_dep. Optionally write a custom Monte Carlo where noise is scaled by the uncertainty raster (WbW turning_bands_simulation or gstools), re-fill each realisation with pyflwdir, and count depression membership.
4. Run WbW depth_in_sink on the unfilled DEM for depth. Optionally build a nested hierarchy with lidar.ExtractSinks plus lidar.DelineateDepressions(min_size, min_depth, interval) to get spill elevations, areas and volumes.
5. Classify a depression as candidate-real if p_dep >= 0.7–0.8 (tune; one LiDAR study used 0.7), maximum depth > 2–3× the local RMSE, area > a minimum (e.g. 0.5 ha at 10 m), and it is not an artefact: not within N cells of a source seam or survey edge, not a small steep-walled circular pit typical of gas-seep pockmarks or scour (diameter/depth and circularity rules), and not floored in Holocene sediment drape (sediment-thickness layer).
6. Optionally run Fill–Spill–Merge (Barnes et al. 2021 C++ code) with a paleo-runoff depth to decide which candidate basins held standing water; treat the runoff as an uncertain parameter.
7. Route flow keeping real basins as sinks: pyflwdir.from_dem(elevtn, max_depth=<threshold>, outlets='edge') with real depressions excluded from filling, or WbW breach_depressions_least_cost(dist, max_cost=..., fill=False) followed by fill_depressions(max_depth=...). Then compute upstream_area, streams(min_sto), stream_order and basins.
8. Derive river mouths as stream cells above an upstream-area threshold adjacent to the slice shoreline. pyflwdir classify_estuaries can be tried if river widths are estimated.
9. Validate the routing against SDSU-mapped paleochannels (overlap fraction or distance to the mapped channel) before using the outputs as covariates.
Sources: https://pypi.org/project/pyflwdir/0.6.0/ ; https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://pypi.org/project/lidar/ ; https://pypi.org/project/xdem/0.2.3/ ; https://esurf.copernicus.org/articles/9/105/2021/ ; https://search.r-project.org/CRAN/refmans/whitebox/html/wbt_stochastic_depression_analysis.html

## P3. Directional fetch and exposure per slice
1. Rasterise each slice's land mask at 50–100 m over a domain that includes the paleo-mainland and all islands.
2. Numba ray-cast from every sea cell, or every shoreline cell for speed, along 36 bearings, each averaged over ±3 sub-rays; stop at land or at dmax (e.g. 100 km); flag rays that leave the domain over water as ocean-exposed.
3. Compute three indices: (a) mean fetch (Burrows et al. 2008 style); (b) a wind-weighted REI, Σ F(θ)·freq(θ)·U(θ)², with modern buoy or reanalysis climatology as a sensitivity case only; (c) a swell-window exposure (share of open rays in the dominant swell sector).
4. Sample shoreline cells and transfer the indices to adjacent land cells (e.g. the maximum exposure within 500 m of the shore) to describe a camp's shelter.
5. Cross-check about 50 random points against waver::fetch_len_multi or NOAA WEMo in an R Snakemake rule; differences should be small.
6. Store per-slice exposure rasters; the survival layer uses exposure at each cell's time of drowning.
Sources: https://int-res.com/abstracts/meps/v353/p1-12 ; https://cran.r-project.org/web/packages/waver/index.html ; https://github.com/MSE-NCCOS-NOAA/WEMo ; https://repository.library.noaa.gov/view/noaa/9331

## P4. Landforms, rocky shore, cliffs, distances
1. Geomorphons: WbW geomorphons(dem, search=<~0.5–1 km in cells>, threshold=1–2°, skip=1–2, forms=True). Optionally run GRASS r.geomorphon as a cross-check.
2. Multiscale position: xdem topographic_position_index at about 100–250 m and about 1–2 km windows (the BPI fine/broad approach), or WbW multiscale_topographic_position_image / max_elevation_deviation.
3. Terraces and knolls: flat/shoulder/footslope classes with slope < ~5° located above a stream or shore within a walking-cost threshold; knolls = peak/ridge/spur or lidar.DelineateMounts.
4. Cliffs and rock shelters: slope > ~35–45° with relief > ~5–10 m over 2–3 cells, intersected with CSMP rock substrate. Compute this only where resolution is ≤5 m and mark it 'unknown' elsewhere.
5. Distances: scipy.ndimage.distance_transform_edt to freshwater (streams, real lakes), river mouths, rocky shore, the slice shoreline and tool-stone outcrops; skimage.graph.MCP_Geometric with a Tobler cost for walking time.
Sources: https://pypi.org/project/whitebox-workflows/2.0.6/ ; https://pypi.org/project/xdem/0.2.3/ ; https://pypi.org/project/lidar/ ; https://grass.osgeo.org/grass-stable/manuals/r.geomorphon.html

## P5. Presence–background model with ~20 sites (model.py)
1. Pre-register 3–5 standardised linear covariates; record the choice in the private config before looking at CV results.
2. Background: sample 10^4–10^5 points only from the surveyed-ground polygons (elapid.sample_vector / sample_geoseries, or sample_bias_file with a survey-intensity raster). Give each background point an age drawn from the site-age kernel density and extract the covariates for that age's slice.
3. Model A (main, Bayesian point process): PyMC with log λ(x) = β0 + Σ βk xk, likelihood via pm.Potential = Σ_presence log λ − Σ_background a_j λ (a_j = area per background point). Priors on βk centred on the Braje et al. expert weights, sign-constrained if justified. Sensitivity runs with weakly-informative and horseshoe priors. Check convergence (R-hat, ESS) in ArviZ.
4. Model B (frequentist IWLR): sklearn LogisticRegression(alpha=..., l1_ratio=0 or 1) with sample_weight = 1 for presences and W (e.g. 100–1000) for background, or glum Poisson DWPR. Confirm coefficients are stable when W or the background count is doubled.
5. Model C (MaxEnt benchmark): elapid.MaxentModel(feature_types=['linear'] or ['linear','quadratic'], beta_multiplier 2–4, transform='cloglog', class_weights=100) with python-glmnet installed.
6. Baselines: the Braje et al. 2019 expert-weighted additive score, and distance-to-contemporaneous-shore alone.
7. Save fitted parameters only under private/; never commit them.
Sources: https://pypi.org/project/pymc/6.5.0/ ; https://pypi.org/project/bambi/0.22.0/ ; https://pypi.org/project/elapid/1.0.4/ ; https://pypi.org/project/scikit-learn/1.10.0/ ; https://pypi.org/project/glum/ ; https://doi.org/10.1214/13-AOAS667 ; https://doi.org/10.1890/07-2153.1

## P6. Spatial CV and extrapolation diagnostics
1. Define groups: island (leave-one-island-out) and spatial clusters (agglomerative clustering of sites at a 2–5 km linkage). Use sklearn LeaveOneGroupOut; add elapid BufferedLeaveOneOut(distance = covariate autocorrelation range from scikit-gstat) as a second scheme.
2. In each fold, re-draw background only from the training groups' surveyed area and re-fit all models; predict held-out sites and the held-out surveyed area.
3. Pool held-out predictions across folds, then compute the metrics in P7.
4. Compute MESS/MoD (numpy implementation of Elith et al. 2010) and AOA (sklearn NearestNeighbors implementation of Meyer & Pebesma 2021, or R CAST::aoa) of every submerged cell relative to the training background. Mask or flag targets outside the AOA or with MESS < 0.
5. Space-for-time check: if later-period sites that sat on their contemporary shoreline are available, score them as an out-of-domain test of the shoreline settings.
Sources: https://pypi.org/project/scikit-learn/1.10.0/ ; https://pypi.org/project/elapid/1.0.4/ ; https://pypi.org/project/verde/1.9.0/ ; https://pypi.org/project/scikit-gstat/ ; https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.1111/j.2041-210X.2010.00036.x

## P7. Evaluation with honest small-n uncertainty
1. Gain curve: for area fractions of 1–50% of the evaluation domain (surveyed land of the test folds), compute the % of held-out sites captured and Kvamme gain = 1 − %area/%sites. The headline number is capture at 10% area (pass mark ≥ 50%, i.e. gain ≥ 0.80).
2. Exact CI: scipy.stats.binomtest(k, n, p=0.10).proportion_ci(method='exact'). For n=20, a 10/20 result gives 0.272–0.728.
3. Cluster bootstrap: resample spatial clusters or islands with replacement (≥ 2,000 draws) and recompute capture@10% and Boyce; report percentile CIs.
4. Monte Carlo null: drop n random points in the surveyed area 10^4 times to get a null capture distribution and an empirical p-value.
5. Continuous Boyce index (own implementation; window = 1/10 of score range, 100 window positions, Spearman ρ of P/E vs score) with a bootstrap CI; treat it as secondary.
6. Fill in the validation table including failures, the ±5 m and ±500 yr sea-level runs, and with/without sediment correction (count targets that change).
Sources: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://doi.org/10.1016/j.ecolmodel.2006.05.017

## P8. Package targets and public maps (targets.py, maps.py)
1. Final score = habitat × survival × findability (keep the three components separate on disk). Threshold the top q% of eligible submerged area.
2. Label connected components (scipy.ndimage.label, 8-connectivity), drop small ones, and split large ones with skimage watershed from peak_local_max markers. Rank, then keep at most 20 with a minimum separation.
3. Polygonise with rasterio.features.shapes. For each target, record the depth range (from the DEM), drowning-age window, slice, the three component scores, top covariates and survey method (multibeam / sub-bottom / core / ROV, by burial depth and resolution). Write to private/targets.gpkg only.
4. Public map: aggregate to a fixed-origin 5 km UTM grid with max-of-class, publish 3–4 ordinal classes, and suppress identifying cells. A unit test asserts public raster pixel size ≥ 5,000 m.
Sources: https://pypi.org/project/scikit-image/ ; https://pypi.org/project/rasterio/1.5.2/ ; https://docs.xarray.dev

## P9. Repo scaffolding, one-command rebuild, privacy guards
1. Layout as in the spec (coast-sites/ with configs/, src/, private/), plus workflow/Snakefile, workflow/schemas/config.schema.yaml (exported from pydantic models) and tests/.
2. Snakefile: configfile configs/{area}.yaml; validate(config, 'schemas/config.schema.yaml'); optional overlay private/config.local.yaml if present; rules surface → sealevel → sediment → factors (per slice) → model → survive_find → targets → maps; a 'report' rule. One command: `snakemake --cores all --config area=santarosae` (wrap it as `make area=santarosae`).
3. Make a synthetic demo area (configs/demo.yaml with a synthetic DEM and fake sites) so the public code runs end to end without private data; CI runs the demo.
4. Add to .gitignore: private/, data/, outputs/, *.tif, *.gpkg (except tests/fixtures/), .snakemake/.
5. Add .pre-commit-config.yaml with pre-commit-hooks (check-added-large-files, detect-private-key, check-merge-conflict, no-commit-to-branch for main), nbstripout, gitleaks (verify the current repo and hook id first), and a local hook that blocks geodata extensions outside public/ and coordinate-like numbers inside the study-area bounds.
6. For sharing private inputs with collaborators, use encrypted files (SOPS/age or git-crypt) or an access-controlled DVC remote, never plain git. If something leaks, purge it with git-filter-repo and rotate.
Sources: https://pypi.org/project/snakemake/9.27.2/ ; https://snakemake.readthedocs.io ; https://pypi.org/project/pydantic/ ; https://pypi.org/project/pre-commit-hooks/6.0.0/ ; https://pypi.org/project/nbstripout/ ; https://pypi.org/project/git-filter-repo/ ; https://pypi.org/project/dvc/

# UNREACHABLE
- WebSearch: the budget shared by all agents in this turn ran out after about 10 searches. Searches still to run: windfetch/fetchR CRAN status, the GRASS wind-fetch tutorial details, blockCV/CAST current versions, ecospat/modEvA Boyce functions, gitleaks/git-secrets status, H3 cell areas, and DOI checks for the literature marked unverified.
- https://deltares.github.io/pyflwdir/... (WebFetch: getaddrinfo ENOTFOUND; the content was instead read from the pyflwdir 0.6.0 wheel on PyPI)
- https://www.whiteboxgeo.com/manual/wbt_book/... (WebFetch: ENOTFOUND; the content was instead read from help files bundled in the whitebox-workflows 2.0.6 wheel)
- https://crandb.r-pkg.org/ (proxy 403) and https://cloud.r-project.org/ (proxy 403): could not read CRAN metadata for blockCV, CAST, waver, windfetch, ecospat, predicts, MultiscaleDTM, whitebox (R)
- GitHub REST API via gh (repo access not enabled for this session): could not check repo activity for jblindsay/whitebox-tools, r-barnes/richdem, r-barnes/Barnes2020-FillSpillMerge, HannaMeyer/CAST, rvalavi/blockCV, MSE-NCCOS-NOAA/WEMo, gitleaks/gitleaks, awslabs/git-secrets, ciresdem/cudem
- Earlier session: frontiersin.org, oceanexplorer.noaa.gov, public-pages-files-2025.frontiersin.org (WebFetch ENOTFOUND)

# OPEN QUESTIONS
- Re-verify, once web search is available, the literature citations marked 'unverified' (Fithian & Hastie 2013; Phillips et al. 2009; Elith et al. 2010; Meyer & Pebesma 2021; Valavi et al. 2019 and 2022; Hirzel et al. 2006; Kvamme 1988; Jasiewicz & Stepinski 2013; Lindsay & Creed 2006; Swirad & Young 2022; Masetti et al. 2018; Lundblad et al. 2006; Peduzzi et al. 1996; van Proosdij et al. 2016).
- Is there a conda-forge build of richdem that works on Python 3.13? Not needed if pyflwdir plus whitebox-workflows are used, but lidar's richdem engine would need it.
- whitebox-workflows 2.x is a recently modernised Rust runtime ('API in active modernization'). Check that stochastic_depression_analysis, geomorphons and fill_depressions(max_depth) give the same results as the classic WhiteboxTools binary on a test DEM before relying on them.
- Can GDAL 3.13's 'gdal raster mosaic' or 'gdal raster blend' do distance-weighted feathering natively? Only the algorithm names were confirmed; run `gdal raster mosaic --help`.
- What vertical datum does each CSMP bathymetry block use (NAVD88 vs MLLW), and what is BlueTopo's exact vertical datum in this area? This belongs to the data dimension and decides the VDatum steps in P1.
- What RMSE and correlation range should the stochastic depression analysis use for CSMP multibeam vs BlueTopo compilations? This needs overlap-difference variograms (P2 step 2); no published values for this area were found.
- Paleo-runoff for Fill–Spill–Merge and paleo-wind/swell climate for fetch weighting: is there a usable late-glacial climate source for the Santa Barbara Channel (e.g. PMIP / TraCE-21ka downscaling), or should these stay sensitivity parameters?
- Should R be a project dependency? R tools are clearly stronger for blockCV/CAST AOA, ENMeval small-sample jackknife tuning, waver/WEMo fetch and ecospat Boyce; Python equivalents must be written in-house. Snakemake can mix the two.
- Is the NCEI CUDEM 'waffles' tool, built for blending heterogeneous topo-bathy with weights and uncertainty, still maintained and pip-installable? It is not on PyPI under 'cudem', and the repo could not be checked.
- Confirm the gitleaks repository, current release and pre-commit hook id before adding it to .pre-commit-config.yaml.
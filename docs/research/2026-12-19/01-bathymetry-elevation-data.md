# bathymetry-elevation-data

## CSMP coverage of the northern Channel Islands (island state waters)
- verdict: corrected | confidence: medium
- claim: Spec: CSMP provides high-resolution depth, seafloor type, habitat and offshore geology inside the 3-mile state-waters line (implied: around the islands)

USGS states that sonar mapping of California State Waters 'has been completed for the California mainland and is partially complete around California's offshore islands'. A search snippet of the USGS mapping-progress page says the Channel Islands map blocks (numbered roughly 103-115) are marked 'Partial'. That snippet credits survey partners USGS, CSUMB or CDFG, and one block has no partner listed. An April 2018 snapshot of the block table exists. No 'California State Waters Map Series' map set (SIM or OFR) titled for San Miguel, Santa Rosa, Santa Cruz or Anacapa Island was found in any search. All published Santa Barbara Channel map sets are mainland blocks. So for the islands the CSMP is NOT a ready-made 2 m state-waters layer. Island nearshore data are patchy, older, pre-CSMP or MPA-driven surveys: the CSUMB Seafloor Mapping Lab Santa Rosa Island survey of 16-27 Jun 2003 (NOS external-source survey W00460, RESON SeaBat 8101, BAG at NCEI), CSUMB 2 m grids for Channel Islands MPA sites (e.g. Santa Cruz Island/Gull Island), and USGS surveys listed separately. A 2008 OPC staff report said the CSMP budget covered 'the entire mainland coast, the Channel Islands and Catalina Island (excluding the very nearshore)', and that before CSMP high-resolution data were 'virtually nonexistent for State Waters bounding California's offshore islands'.

Sources: https://www.usgs.gov/centers/pcmsc/science/california-seafloor-mapping-program-data-collection ; https://www.usgs.gov/centers/pcmsc/science/california-seafloor-mapping-program-mapping-progress ; https://www.usgs.gov/media/images/california-seafloor-mapping-program-progress-table-snapshot ; https://opc.ca.gov/webmaster/ftp/project_pages/mapping/08_Seafloor%20mapping/0809COPC_08_seafloor%20mapping.pdf ; https://repository.library.noaa.gov/view/noaa/57400/noaa_57400_DS1.pdf ; https://www.ngdc.noaa.gov/nos/W00001-W02000/W00460.html ; http://seafloor.otterlabs.org/SFMLwebDATA_s.htm

## CSMP published map sets nearest the islands (Santa Barbara Channel mainland blocks)
- verdict: new_information | confidence: high
- claim: Exact SIM numbers and years for blocks around the northern Channel Islands

The Santa Barbara Channel 'first phase' was six SIMs, all on the MAINLAND side. (1) Hueneme Canyon and Vicinity: SIM 3225, 2012, 41 p. pamphlet and 12 sheets, Johnson et al. (2) Offshore of Ventura: SIM 3254, 2013. (3) Offshore of Carpinteria: SIM 3261, year not confirmed, probably 2013. (4) Offshore of Santa Barbara: SIM 3281, year not confirmed, probably 2013. (5) Offshore of Coal Oil Point: SIM 3302, 2014, Johnson, Dartnell, Cochrane, Golden et al. (6) Offshore of Refugio Beach: SIM 3319, 2015, eds. S.Y. Johnson and S.A. Cochran. Further west, two Open-File Reports: Offshore of Gaviota (OFR 2018-1023) and Offshore of Point Conception (OFR 2018-1024). San Miguel Island appears only in location insets. GIS data for all of these are in USGS Data Series 781, 'California State Waters Map Series Data Catalog' (DOI 10.3133/ds781). DS 781 has multiple versions, with N.E. Golden as compiler; one snippet credits a 2019 version to Golden and Cochrane. There are per-block catalogs and a regional 'SantaBarbaraChannel' catalog with ArcGIS REST and OGC WMS services.

Sources: https://pubs.usgs.gov/publication/sim3225 ; https://pubs.usgs.gov/publication/sim3254 ; https://pubs.usgs.gov/publication/sim3261 ; https://pubs.usgs.gov/publication/sim3281 ; https://pubs.usgs.gov/publication/sim3302 ; https://pubs.usgs.gov/publication/sim3319 ; https://usgs.gov/centers/pcmsc/news/california-seafloor-mapping-program-reaches-milestone ; https://www.usgs.gov/publications/california-state-waters-map-series-offshore-point-conception-california ; https://www.usgs.gov/publications/california-state-waters-map-series-offshore-gaviota-california ; https://pubs.usgs.gov/publication/ds781 ; https://pubs.usgs.gov/ds/781/SantaBarbaraChannel/data_catalog_SantaBarbaraChannel.html

## CSMP bathymetry grid specs (mainland blocks)
- verdict: confirmed | confidence: high
- claim: CSMP bathymetry resolution ~2 m, formats

Offshore of Santa Barbara bathymetry: cell size 2.0 m, UTM zone 11, NAD83. Sources were Fugro Pelagos 2009 SHOALS-1000T bathymetric lidar and Leica ALS60 topographic lidar (for USACE/JALBTCX), CSUMB multibeam and USGS SWATHplus-M. The metadata says grids were projected to NAD83 'to be more consistent with ... NAVD88' (vertical NAVD88). Offshore of Ventura: lidar and CSUMB 2 m multibeam merged into a 2 m GeoTIFF, published 2013. NAVD88 is not explicitly confirmed for Ventura. Distribution is zipped ESRI grids or GeoTIFFs via the DS 781 data catalogs. Mirrors and earlier copies sit in the Stanford EarthWorks collection 'stanford-ng324gh5570', which is a COLLECTION id for CSMP layers created by N.E. Golden and others, not a single statewide layer. The CSUMB SFML archive is described as offline, with data requests by email; the CSMP Data Catalog is linked from csumb.edu/undersea/sfml-data-library.

Sources: https://pubs.usgs.gov/ds/781/OffshoreSantaBarbara/metadata/BathymetryHS_OffshoreSantaBarbara_metadata.html ; https://catalog.data.gov/dataset/bathymetry-offshore-of-santa-barbara-california ; https://pubs.usgs.gov/ds/781/OffshoreVentura/metadata/Bathymetry_OffshoreVentura_metadata.html ; https://geodata-prod.lib.utexas.edu/?f%5Bdct_creator_sm%5D%5B%5D=Cochrane%2C+Guy+R.&f%5Bgbl_indexYear_im%5D%5B%5D=2006&f%5Bpcdm_memberOf_sm%5D%5B%5D=stanford-ng324gh5570&sort=dct_title_sort+desc ; https://csumb.edu/undersea/sfml-data-library/ ; https://csumb.edu/undersea/seafloor-maps

## CSMP sediment thickness and depth-to-transgressive-surface layers
- verdict: corrected | confidence: high
- claim: Spec: CSMP 'also compiled statewide layers for sediment thickness and the surface left by the rising sea' (catalog purl.stanford.edu/ng324gh5570)

No single statewide merged grid was found. These are REGIONAL DS 781 layers built from high-resolution seismic-reflection profiles, typically 50 m grids clipped to the 3-nmi state-waters limit. In the Santa Barbara Channel there are three. (a) 'Sediment thickness--Santa Barbara Channel, California' (Johnson, Wong and Phillips 2012, DS 781): a 50 m grid of post-LGM sediment thickness for state waters from Offshore of Refugio Beach to Hueneme Canyon. It covers about 600 km² and about 9,000 million m³ of sediment, and was built from USGS cruises Z-3-07-SC (2007) and S-7-08-SC (2008) using 1500 m/s in water and 1600 m/s in sediment. It is split along the Oak Ridge Fault, and Hueneme Canyon is omitted. Stanford copy: purl.stanford.edu/ht607nx8793. (b) 'Transgressive contours--Santa Barbara Channel': a 50 m grid of depth to the LGM transgressive surface, computed as bathymetry minus sediment thickness, plus 5 m contours. Same blocks, bbox about -120.21 to -119.12 E and 34.03 to 34.49 N. Its place keywords list only mainland localities. (c) 'Sediment Thickness--Point Conception to Hueneme Canyon' (Johnson and Hartwell, about 2016, 2014 seismic data, max 31.95 m): merged with the earlier grid. ScienceBase item 589cba9fe4b0efcedb764ca2; the CMGDS path suggests DOI 10.5066/F7891424. Method documentation: Wong, F.L., Phillips, E.L., Johnson, S.Y., Sliter, R.W., 2012, 'Modeling of depth to base of Last Glacial Maximum and seafloor sediment thickness for the California State Waters Map Series, eastern Santa Barbara Channel, California', USGS OFR 2012-1161, 16 p., DOI 10.3133/ofr20121161. None of these layers covers island state waters or the federal-waters shelf where most of the -50 to -120 m Santarosae paleo-landscape lies. Step 3 of the pipeline (sediment correction) therefore has NO CSMP input for the island platform.

Sources: https://pubs.usgs.gov/ds/781/SantaBarbaraChannel/metadata/SedimentThickness_SantaBarbaraChannel_metadata.html ; https://catalog.data.gov/dataset/sediment-thickness-santa-barbara-channel-california ; https://purl.stanford.edu/ht607nx8793 ; https://cmgds.marine.usgs.gov/catalog/pcmsc/SeriesReports/DS_DDS/DS_781/SantaBarbaraChannelRegion/TransgressiveContours_SantaBarbaraChannel_metadata.html ; https://pubs.usgs.gov/ds/781/SantaBarbaraChannel/metadata/TransgressiveContours_SantaBarbaraChannel_metadata.html ; https://cmgds.marine.usgs.gov/catalog/pcmsc/SeriesReports/DS_DDS/DS_781/XMLs_on_ScienceBase/F7891424_PtConceptionToHueneme/SedimentThickness_PointConceptionToHuenemeCanyon_metadata.faq.html ; https://www.sciencebase.gov/catalog/item/589cba9fe4b0efcedb764ca2 ; https://pubs.usgs.gov/publication/ofr20121161 ; https://pubs.usgs.gov/of/2012/1161/

## Substitute sub-bottom and sediment information for the island platform (no CSMP layer exists)
- verdict: new_information | confidence: medium
- claim: 

Laws, A.W., Maloney, J.M., Klotsko, S., Gusick, A.E., Braje, T.J., Ball, D., et al., 'Submerged paleoshoreline mapping using high-resolution Chirp sub-bottom data, Northern Channel Islands platform, California, USA', Quaternary Research v. 93 (published online 18 Oct 2019). The full author list and DOI were not confirmed; Semantic Scholar lists Laws and Maloney first. The team collected about 190 km of Chirp lines from NOAA R/V Shearwater and identified 7 paleoshorelines at about 28-104 m depth. They favour the low end of published NCI uplift rates (range 0.16-1.5 m/ka). Separately, BOEM OCS Study BOEM 2025-032 (June 2025, 181 p., contract M15AC00012; PI Todd Braje, SDSU; authors include Braje, Maloney, Gusick, Erlandson and others; file named Braje_et_al_2025.pdf) is titled 'Archaeological and Biological Assessment of Submerged Landforms off the Pacific Coast of California and Oregon, USA'. It covers NCI paleoshoreline mapping, sediment coring, multibeam, backscatter, side-scan and chirp, with paleoshoreline depths of about 22-90 m. These are the only identified sources of buried-surface information on the island shelf besides NAMSS. Whether their gridded data are publicly released is unknown.

Sources: https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED ; https://www.semanticscholar.org/paper/Submerged-paleoshoreline-mapping-using-Chirp-data,-Laws-Maloney/af561e3e169a7e50356be92a4a7cccc2279f459b ; https://earth.sdsu.edu/thesis-defense-alexander-laws-ms/ ; https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf ; https://www.govinfo.gov/app/details/GOVPUB-I-62dd977b8732a0dad97f1a0cf1803c2d ; https://tethys.pnnl.gov/sites/default/files/publications/Braje_et_al_2025.pdf ; https://www.boem.gov/pc-14-04

## NOAA BlueTopo: product structure, datum, access (verified from NOAA's own downloader source code)
- verdict: partially_confirmed | confidence: high
- claim: Spec: 'NOAA BlueTopo ... depth beyond the 3-mile line; same download tool as the wreck project'

BlueTopo is NOAA OCS National Bathymetric Source's national best-available compilation. It is NOT limited to waters beyond 3 nmi; it includes nearshore and state waters wherever source surveys exist. Facts confirmed by reading the noaabathymetry 0.8.3 package source (CC0; authors Glen Rice, Tashi Geleg; NOAA OCS):
- Public S3 bucket 'noaa-ocs-nationalbathymetry-pds', read anonymously (boto3 UNSIGNED).
- Tile-scheme GeoPackage under key prefix 'BlueTopo/_BlueTopo_Tile_Scheme/BlueTopo_Tile_Scheme'. Its fields are tile, Delivered_Date, UTM, Resolution, GeoTIFF_Link, GeoTIFF_SHA256_Checksum, RAT_Link and RAT_SHA256_Checksum.
- Each tile is a GeoTIFF plus a separate RAT (.aux.xml) file.
- Three bands: Elevation, Uncertainty, Contributor. The band-3 RAT has fields value, count, data_assessment, feature_least_depth, significant_features, feature_size, coverage, bathy_coverage, horizontal_uncert_fixed/var, vertical_uncert_fixed/var, license_name, license_url, source_survey_id, source_institution, survey_date_start and survey_date_end. This is the per-pixel source/contributor metadata.
- Mosaics are built PER UTM ZONE.
- A second product, 'Modeling', uses the same bucket and structure but 'is on a low water datum'. A third family is BAG/S-102 test-and-evaluation.

Vertical CRS: InPort gives EPSG:5703 (NAVD88 height) for BlueTopo. Horizontal CRS per the NBS report is NAD83(2011) UTM.

Resolutions: nested 2-16 m in powers of 2, per a secondary source (the ETOPO 2022 paper). The R package vignette shows native 4/8/16 m examples; tile size is not confirmed.

Interpolated cells are flagged by bathy_coverage = 0 (False) in the RAT. Gaps in water deeper than 200 m are filled from GMRT.

Tools: Python 'noaabathymetry' (pip, needs GDAL>=3.9; CLI 'nbs fetch -d DIR -g AOI' and 'nbs mosaic -d DIR'; Python fetch_tiles/mosaic_tiles/status_tiles; options --tile-resolution-filter and -t mosaic target resolution). This supersedes the legacy 'BlueTopo' 0.7.0 package (fetch_tiles/build_vrt). There is also an R package 'bluertopo' on CRAN, and nowCOAST viewing.

Sources: https://pypi.org/project/noaabathymetry/ ; https://noaa-ocs-hydrography.github.io/noaabathymetry/ ; https://github.com/noaa-ocs-hydrography/BlueTopo ; https://pypi.org/project/BlueTopo/ ; https://registry.opendata.aws/noaa-bathymetry ; https://nauticalcharts.noaa.gov/data/bluetopo_specs.html ; https://nauticalcharts.noaa.gov/data/bluetopo_faq.html ; https://www.fisheries.noaa.gov/inport/item/75311 ; https://repository.library.noaa.gov/view/noaa/71706/noaa_71706_DS1.pdf ; https://essd.copernicus.org/articles/17/1835/2025/ ; https://cran.r-project.org/web/packages/bluertopo/readme/README.html ; https://nauticalcharts.noaa.gov/updates/noaas-nowcoast-improves-bluetopo-access/

## BlueTopo coverage around the northern Channel Islands and known gaps
- verdict: unverified | confidence: medium
- claim: Does BlueTopo cover the NCI and beyond 3 nmi; known coverage gaps

Tile-level coverage could not be checked because the S3 bucket and tile scheme were unreachable from this environment. Strong indirect evidence of good modern source coverage follows. NOAA ran a multi-year effort 'since 2017 to survey the entirety of Channel Islands National Marine Sanctuary', mainly with NOAA Ships Rainier and Fairweather. Examples: OPR-L397-RA-17, including H13088 'Johnson's Lee and vicinity' (8 Oct-6 Nov 2017); OPR-L397-FA-21/-22, including H13554 '9NM West of Santa Rosa Island' (6-10 Oct 2021), H13555 '6NM Southeast of Santa Rosa Island' (1-3 Nov 2022) and H13557 '3NM Southeast of Santa Cruz Island' (2021). There are also NOAA Ship Bell M. Shimada ME70 surveys: 8 m grids north and south of Santa Rosa Island (Mar 2015, WGS84 UTM 10N) and W00320 at San Miguel Island (2016). NOS surveys are archived at NCEI and are normally ingested into NBS/BlueTopo; ingestion was not verified. The sanctuary reported more than 50% of CINMS unmapped in 2014 (mostly 1930s single-beam and lead-line), and 74% mapped as of January 2020. Expected gaps: the nearshore 'white zone' right against the islands, and any remaining pre-2017 legacy-sounding areas, which BlueTopo will show as interpolated cells (bathy_coverage = 0) with old survey dates.

Sources: https://nauticalcharts.noaa.gov/updates/?p=179410 ; https://nauticalcharts.noaa.gov/updates/?p=170501 ; https://data.ngdc.noaa.gov/platforms/ocean/nos/coast/H12001-H14000/H13088/DR/H13088_DR.pdf ; https://www.ngdc.noaa.gov/nos/H12001-H14000/H13554.html ; https://data.ngdc.noaa.gov/platforms/ocean/nos/coast/H12001-H14000/H13555/DR/H13555_DR.pdf ; https://data.ngdc.noaa.gov/platforms/ocean/nos/coast/H12001-H14000/H13557/DR/H13557_DR.pdf ; https://www.fisheries.noaa.gov/inport/item/39189 ; https://www.fisheries.noaa.gov/inport/item/39190 ; https://www.ngdc.noaa.gov/nos/W00001-W02000/W00320.html ; https://channelislands.noaa.gov/research/seafloor.html ; https://sanctuaries.noaa.gov/science/conservation/seafloor-mapping-initiative.html

## NCCOS merged CINMS bathymetry 1998-2022 (best purpose-built shelf compilation found)
- verdict: new_information | confidence: medium
- claim: 

'NCCOS Mapping: Merged Bathymetry Data in the Channel Islands National Marine Sanctuary for Benthic Habitat Mapping from 1998 to 2022', NCEI Accession 0304093. It is a set of merged GeoTIFF surfaces 'segmented by resolution and depth', built from more than 20 multibeam surveys collected 1998-2022 by NOAA, USGS, MBARI, CSUMB and Ocean Exploration Trust. Depth tiers: 2 m for depths shallower than about 40 m, 4 m for about 36-80 m, 8 m for about 72-160 m, 16 m for about 144-320 m; deeper tiers were not seen. Tiers overlap in depth, which creates seams to handle. The data.gov record was last updated 30 May 2025. Download is at https://www.ncei.noaa.gov/archive/accession/download/304093 or ftp://ftp-oceans.ncei.noaa.gov/nodc/archive/arc0237/0304093/. The vertical datum was NOT confirmed. Sanctuary NOS surveys are typically MLLW with NAD83 UTM 11N, and some CSUMB products are NAVD88 (GEOID09), so check the metadata.

Sources: https://catalog.data.gov/dataset/nccos-mapping-merged-bathymetry-data-in-the-channel-islands-national-marine-sanctuary-for- ; https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/accession/details/304093 ; https://www.ngdc.noaa.gov/nos/W00001-W02000/W00374.html ; https://data.ngdc.noaa.gov/platforms/ocean/nos/coast/W00001-W02000/W00467/DR/W00467_DR.pdf

## USGS shelf multibeam data releases around the NCI
- verdict: new_information | confidence: high
- claim: 

(1) Dartnell, P., and Cochrane, G.R., 2016, 'High-resolution multibeam bathymetry and backscatter data collected in 2004 for the northern Channel Islands region, southern California', USGS data release, DOI 10.5066/F7S46Q1J. Survey dates 6-15 Aug 2004 with a Kongsberg Simrad EM-1002. The data were reprocessed from 15 m to 5 m and are delivered as two ASCII rasters (north and south). A few northern lines failed to process and are missing. (2) Cochrane, G.R., Finlayson, D.P., and Dailey, E.T., 2018, 'Bathymetry and acoustic backscatter data collected in 2007 from the San Miguel Passage in the Channel Islands, California', DOI 10.5066/F78G8HVC. It uses a 234.5 kHz SWATHplus-M aboard R/V Shearwater, covers depths to 89 m and is gridded at 2 m. Vertical datum is MLLW; horizontal is NAD83 UTM zone 10N. (3) USGS OFR 2005-1170 has sidescan and habitat products for North Anacapa Passage, South Anacapa Island, South Anacapa Passage and SE Santa Cruz.

Sources: https://cmgds.marine.usgs.gov/catalog/pcmsc/DataReleases/ScienceBase/DR_F7S46Q1J/USGS_NChannelIslands_Bathy_5m.html ; https://www.usgs.gov/data/high-resolution-multibeam-bathymetry-and-backscatter-data-collected-2004-northern-channel ; https://cmgds.marine.usgs.gov/catalog/pcmsc/DataReleases/ScienceBase/DR_F78G8HVC/Bathymetry_SanMiguelPassage_NAD83UTM10N_meta.html ; https://www.usgs.gov/data/bathymetry-and-acoustic-backscatter-data-collected-2007-san-miguel-passage-channel-islands ; https://pubs.usgs.gov/of/2005/1170/catalog.html

## Existing integrated topo-bathy DEM: USGS CoNED Southern California / Channel Islands
- verdict: new_information | confidence: high
- claim: 

Danielson, J.J., and Tyler, D.J., 2018, 'Topobathymetric Model for the Southern Coast of California and the Channel Islands, 1930 to 2014', USGS data release, DOI 10.5066/P9UZIYI8. It is a 1 m integrated TBDEM, NAVD88 (tidal heights converted to orthometric), NAD83. Extent is the Mexican border to Point Conception, including the Channel Islands, offshore to 2,847 m depth. It integrates 49 sources (topo/bathy lidar, IFSAR, NOS hydrographic, single-beam and multibeam from USGS, NOAA, CSUMB and LA County). Topography dates 2005-2014; bathymetry dates 1930-2014. Part of the nearshore void was filled with NOS surveys from 1967 and 2013. Access: CoNED Project Viewer, USGS EarthExplorer, The National Map. The NOAA Digital Coast copy is dataset 8658 at https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/dem/CA_Southern_CoNED_DEM_2016_8658/ (InPort 55359; bulk download in original CRS). No newer (2023-2026) SoCal CoNED release was found. CAVEAT: it predates the 2017-2022 NOAA CINMS surveys, so offshore NCI cells may rest on 1930s soundings or interpolation. Check its spatial-metadata geodatabase (Southern_California_Topobathy_Spatial_Metadata_gdb.zip) for source per cell before trusting shelf morphology.

Sources: https://www.usgs.gov/data/topobathymetric-model-southern-coast-california-and-channel-islands-1930-2014 ; https://www.usgs.gov/special-topics/coastal-national-elevation-database-applications-project/science/southern-california ; https://www.fisheries.noaa.gov/inport/item/55359 ; https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/dem/CA_Southern_CoNED_DEM_2016_8658/socal_coned_m8658_met_forHumans.html ; https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-coastal-national-elevation-database-coned

## Existing integrated DEMs: NOAA NCEI coastal DEMs, Coastal Relief Model, CUDEM, others
- verdict: new_information | confidence: medium
- claim: 

(a) NCEI 'Santa Barbara, California 1/3 arc-second MHW Coastal Digital Elevation Model' (2008-12-15), about 10 m. Vertical datum MHW, horizontal WGS84. Bbox about -120.51 to -119.14 and 33.77 to 34.62, which spans all four northern islands. Report: Carignan, K.S., Taylor, L.A., Eakins, B.W., Warnken, R.R., Lim, E., 2009, 'Digital Elevation Model of Santa Barbara, California: Procedures, Data Sources and Analysis', NOAA Tech. Memo. NESDIS NGDC-29. Sources include NOS hydro, CSUMB multibeam and NGDC multibeam.
(b) U.S. Coastal Relief Model - Southern California Version 2 (2013), 1 arc-second near shore and 3 arc-second deeper than 1500 m. Labelled MSL / NAD83; NOAA advises vertical accuracy no better than 1 m. Older CRM Vol. 6 Southern California is 3 arc-second.
(c) CUDEM (Amante et al. 2023, Remote Sensing 15:1702, DOI 10.3390/rs15061702): 1/9 arc-second (about 3 m) topobathy tiles in NAVD88 for CONUS, 0.25-degree tiles. 1/3 arc-second dataset DOI 10.25921/0mpp-h192; 1/9 arc-second DOI 10.25921/ds9v-ky35. Digital Coast dataset 8483 has a CA folder with 2022/2025 tile vintages concentrated in central and northern CA. Whether CUDEM tiles cover the Channel Islands was NOT confirmed.
(d) '2009-2011 CA Coastal California TopoBathy Merged Project DEM' (InPort 49417; interpolated version dataset 8684) merges CA Coastal Conservancy lidar, JALBTCX bathy lidar, CSMP and NGDC multibeam. It covers the mainland coast to 3 nmi, NAVD88 (EPSG:5703). Island inclusion is unclear.
(e) USGS DS 487 (Barnard and Hoover 2010, 3 m, Point Conception to Mexico, -20 m to +20 m) is mainland only and not useful.
(f) SCCOOS: no gridded product confirmed; a UCSD mirror points to sccoos.org/data/bathy.
No NCEI 'Port Hueneme' coastal DEM was found.

Sources: https://catalog.data.gov/dataset/santa-barbara-california-1-3-arc-second-mhw-coastal-digital-elevation-model ; https://ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ngdc.mgg.dem:603/html ; https://repository.library.noaa.gov/view/noaa/1167 ; https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ngdc.mgg.dem:4970/html ; https://www.ncei.noaa.gov/products/coastal-relief-model ; https://www.mdpi.com/2072-4292/15/6/1702 ; https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ngdc.mgg.dem:199919/html ; https://chs.coast.noaa.gov/htdata/raster2/elevation/NCEI_ninth_Topobathy_2014_8483/CA/index.html ; https://doi.org/10.25921/0mpp-h192 ; https://www.fisheries.noaa.gov/inport/item/49417 ; https://www.fisheries.noaa.gov/inport/item/55761 ; https://pubs.usgs.gov/publication/ds487 ; https://library.ucsd.edu/dc/object/bb69365496?counter=48

## Onshore elevation: 2010 USGS Channel Islands lidar
- verdict: new_information | confidence: high
- claim: 

This USGS-funded topographic lidar covers all five Channel Islands National Park islands (San Miguel, Santa Rosa, Santa Cruz, Anacapa, Santa Barbara). Acquisition 11 Mar-8 Apr 2010 with a Riegl LMS-Q560 from a helicopter. Nominal single-swath density is about 3 pts/m² (about 7 with 50% overlap), with pulse spacing better than 0.7 m. Classified to USGS ARRA spec (classes 1, 2, 7, 9, 10) with hydro breaklines; deliverables include 1 m hydro-flattened DEMs and DSMs in 2 km tiles (280 tiles). Horizontal NAD83 UTM 11N (EPSG:26911). NOAA records say Terrapoint collected about 197 sq mi (Santa Rosa 83, Santa Cruz 97); OpenTopography lists Dewberry and about 288 sq mi (747 km²). Access: OpenTopography (DOI 10.5069/G95D8PS7, CC BY 4.0), and NOAA Digital Coast dataset 1398 with LAZ re-served in NAVD88 using GEOID18 at noaa-nos-coastal-lidar-pds/laz/geoid18/1398/ (InPort 50117). Derived product: NOAA OCM SLR-viewer DEM 'Channel Islands, CA', about 5 m, NAVD88 m, published Sept 2013, water hydro-flattened to -1 m or lower (InPort 48042).

Sources: https://portal.opentopography.org/datasetMetadata?otCollectionID=OT.082012.26911.1 ; https://catalog.data.gov/dataset/2010-channel-islands-lidar-collection ; https://www.fisheries.noaa.gov/inport/item/50117 ; https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/1398/index.html ; https://chs.coast.noaa.gov/htdata/raster2/elevation/SLR_viewer_DEM_6230/CA/CA_ChannelIslands_metadata.html ; https://www.fisheries.noaa.gov/inport/item/48042

## Onshore elevation: newer 2023-2024 USGS 3DEP lidar including the islands
- verdict: new_information | confidence: medium
- claim: 

NOAA InPort 80274 is '2023 - 2024 USGS Lidar DEM: Los Angeles County and Channel Islands, CA'. Time frame 2023-01-08 to 2024-01-07, collected to the USGS NGP Base Lidar Specification 2023 rev. A search snippet of that record lists work unit CA_LosAngeles_1 (300609) as including Santa Cruz Island and the Anacapa Islands, and CA_LosAngeles_2 (300610) as covering San Miguel and Santa Rosa Islands. OpenTopography lists 'USGS 3DEP - CA LosAngeles 1 B23' with the same survey dates. Quality level (QL1 vs QL2), DEM cell size and vertical datum (presumably NAVD88/GEOID18) were not confirmed. If confirmed, this supersedes the 2010 lidar onshore.

Sources: https://www.fisheries.noaa.gov/inport/item/80274 ; https://portal.opentopography.org/usgsDataset?dsid=CA_LosAngeles_1_B23 ; https://coast.noaa.gov/digitalcoast/data/coastallidar.html

## Vertical datums of each product and local MSL-NAVD88 relation
- verdict: new_information | confidence: medium
- claim: Review notes: put all elevations on one vertical datum (VDatum)

Datums by product:
- CSMP mainland grids: NAVD88.
- CoNED SoCal: NAVD88.
- BlueTopo: NAVD88 (EPSG:5703). The 'Modeling' variant is on a low-water datum.
- CUDEM: NAVD88.
- 2009-2011 CA merged topobathy: NAVD88.
- Lidar: NAVD88 (GEOID09 originally; NOAA copy GEOID18).
- NOAA OCM SLR DEM: NAVD88.
- NOS hydrographic BAGs (H/W surveys): MLLW.
- USGS San Miguel Passage 2007: MLLW.
- NCCOS merged: unconfirmed, likely MLLW.
- NCEI Santa Barbara DEM: MHW.
- SoCal CRM v2: MSL (a USGS reuser notes the datum is effectively unspecified).
- GMRT/GEBCO: no tidal datum.

Local offsets, Santa Barbara 9411340, NTDE 1983-2001, 2020 benchmark sheet (metres above MLLW): MSL 0.849, NAVD88 0.042, MLLW 0. So MSL is about NAVD88 + 0.81 m and MLLW is about NAVD88 - 0.04 m. Consistent with a City of Santa Barbara memo giving MSL = 2.65 ft and MLLW = -0.13 ft NAVD88. MHW: 4.64 ft (about 1.41 m) above MLLW on the superseded 1960-78 sheet. Island subordinate station 9410971, Prisoners Harbor, Santa Cruz Island, controlled by 9411340, 1983-2001 epoch: MHHW 1.600 m and MHW 1.368 m above MLLW. Station 9411399 is Gaviota State Park (mainland), not an island station.

Implication: all inter-datum offsets are below about 1.5 m. That is small against the ±5 m sea-level test and -50 to -120 m targets, but sea-level curves are relative to MSL, so DEM(NAVD88) minus 0.81 m gives height above local present MSL.

VDatum: region 'California - Southern California' CAsouthn00 Version 01 (updated 15 Mar 2022, VDatum 4.4 'WEST coastal regional model' with spatially varying uncertainty). There is a separate inland region CAsouin00. A new West Coast regional tide model is documented in NOAA TM NOS CS 61 ('Regional VDatum upgrade for the U.S. West Coast...', 2025); regional package vdatum_regional_20250917.zip. Typical VDatum marine coverage is about 25 nmi offshore of land; the West Coast upgrade targets 220 nmi or more. Island coverage is likely but not confirmed from documentation. Note also that NGS's NAPGD2022, which replaces NAVD88, is expected 2026-2027 and is not yet official per the NGS FAQ. Pin EPSG:5703 explicitly in configs.

Sources: https://tidesandcurrents.noaa.gov/benchmarks/9411340.html ; https://tidesandcurrents.noaa.gov/datums.html?id=9411340 ; https://tidesandcurrents.noaa.gov/benchmarks/benchmarks_old/9411340.html ; https://tidesandcurrents.noaa.gov/benchmarks/9410971.html ; https://tidesandcurrents.noaa.gov/benchmarks/9411399.html ; https://santabarbaraca.gov/sites/default/files/documents/Services/%20Bird%20Refuge%20Restoration%20Project/Exhibit%20E%20-%20Coastal%20Hazards%20Analysis.pdf ; https://vdatum.noaa.gov/download.php ; https://vdatum.noaa.gov/about/currentevents.html ; https://vdatum.noaa.gov/download/publications/TM-61_VDatum_WestCoast_SVU.pdf ; https://repository.library.noaa.gov/view/noaa/71173 ; https://vdatum.noaa.gov/docs/est_uncertainties.html ; https://www.ngs.noaa.gov/datums/newdatums/FAQNewDatums.shtml ; https://cmgds.marine.usgs.gov/catalog/whcmsc/SB_data_release/DR_F7W37TGK/west_cdem_v1.tif.html

## UTM zone split across the study area
- verdict: new_information | confidence: high
- claim: 

The 120°W meridian (UTM 10N/11N boundary) passes through Santa Rosa Island, so San Miguel Island and western Santa Rosa fall in zone 10 and the rest in zone 11. Source products follow this split. The USGS San Miguel Passage grid is in NAD83 UTM 10N; Shimada 2015 grids are in WGS84 UTM 10N; CSMP and the 2010 lidar are in UTM 11N. BlueTopo tiles carry a UTM attribute, and NOAA's tool builds one mosaic per UTM zone, so a BlueTopo pull for the NCI yields two VRTs. Reproject everything to one CRS (e.g. NAD83(2011) UTM 11N, EPSG:6340, or California Albers, EPSG:3310) before merging and flow routing.

Sources: https://cmgds.marine.usgs.gov/catalog/pcmsc/DataReleases/ScienceBase/DR_F78G8HVC/Bathymetry_SanMiguelPassage_NAD83UTM10N_meta.html ; https://www.fisheries.noaa.gov/inport/item/39189 ; https://pypi.org/project/noaabathymetry/

## Deep-shelf fallbacks: GMRT and NCEI archives
- verdict: new_information | confidence: medium
- claim: 

GMRT (Lamont-Doherty) GridServer returns grids at up to about 100 m/node, where 'max' gives the resolution closest to 100 m under a 2 GB limit. Formats: GMT-NetCDF, COARDS/CF NetCDF, ESRI ArcASCII, GeoTIFF. 'Masked' grids contain only curated high-resolution multibeam; unmasked grids are filled with GEBCO. Too coarse for shoreline features but a valid fill below about -200 m, and BlueTopo already uses it there. The current GMRT version number was not confirmed. NCEI Multibeam Bathymetry Database (about 1980 to present) is searched via the Bathymetric Data Viewer. NOS hydrographic surveys (H/W/F/D numbers) have per-survey pages with BAGs and descriptive reports under https://www.ngdc.noaa.gov/nos/ and are also on AWS (registry 'noaa-ocs-hydrodata'). The AWS bucket 'noaa-dcdb-bathymetry-pds' is IHO DCDB crowdsourced bathymetry, not the multibeam archive.

Sources: https://gmrt.org/services/gridserverinfo.php ; https://www.gmrt.org/services/GridServer/info ; https://www.gmrt.org/services/pointserverinfo.php ; https://ngdc.noaa.gov/mgg/bathymetry/multibeam ; https://catalog.data.gov/dataset/multibeam-bathymetry-database-mbbdb ; https://www.ncei.noaa.gov/products/seafloor-mapping ; https://registry.opendata.aws/noaa-ocs-hydrodata ; https://registry.opendata.aws/noaa-dcdb-bathymetry-pds/

## Implication for pipeline step 1 ('merge state-waters bathymetry, BlueTopo beyond 3 miles, onshore elevation')
- verdict: corrected | confidence: medium
- claim: Review notes: CSMP/BlueTopo seam at 3 nm will create fake channels

For the NCI there is effectively no CSMP state-waters layer to merge, so the 3-nmi seam is not the main seam risk. Realistic merge candidates:
(1) BlueTopo as the base, since it already composites NOS 2015-2022 sanctuary surveys and external-source CSUMB/USGS surveys, with per-pixel source and interpolation flags.
(2) NCCOS 1998-2022 merged CINMS GeoTIFFs as a cross-check or substitute (2-16 m by depth tier).
(3) CoNED 1 m SoCal TBDEM for the land-sea join and nearshore.
(4) 2023-24 3DEP lidar, or 2010 lidar, onshore.
(5) GMRT below -200 m.
Artifact sources to mask before flow routing: survey-vintage boundaries (1930s single-beam vs modern multibeam), NCCOS depth-tier boundaries, BlueTopo interpolated cells (bathy_coverage = 0), CoNED nearshore void fills (1967/2013 NOS), and the hydro-flattened water surface (-1 m) in lidar DEMs.

Sources: https://nauticalcharts.noaa.gov/data/bluetopo_faq.html ; https://catalog.data.gov/dataset/nccos-mapping-merged-bathymetry-data-in-the-channel-islands-national-marine-sanctuary-for- ; https://www.usgs.gov/data/topobathymetric-model-southern-coast-california-and-channel-islands-1930-2014 ; https://www.fisheries.noaa.gov/inport/item/48042

# PROCEDURES

## Download BlueTopo for the northern Channel Islands (NOAA noaabathymetry tool)
1. Network: allow noaa-ocs-nationalbathymetry-pds.s3.amazonaws.com. This session's proxy blocked usgs/sciencebase hosts and the S3 hosts were not tested.
2. conda create -n nbs -c conda-forge 'gdal>=3.9' && conda activate nbs && pip install noaabathymetry (version 0.8.3 at time of writing; Python >= 3.10).
3. Make the AOI a bbox covering Santarosae out past -120 m, e.g. lon -120.65 to -119.25, lat 33.75 to 34.25. Adjust after inspecting.
4. CLI: nbs fetch -d /path/bluetopo --geom=-120.65,33.75,-119.25,34.25 (the '=' is required because the value starts with '-'; '-g <value>' fails in argparse). String geometries are EPSG:4326. Optionally add --tile-resolution-filter 2 4 8 16.
5. CLI: nbs mosaic -d /path/bluetopo. This writes per-UTM-zone VRTs (BlueTopo_Fetched_UTM10*.vrt and _UTM11*.vrt) with an aggregated RAT; -t sets a target resolution.
6. Python equivalent: from nbs.noaabathymetry import fetch_tiles, mosaic_tiles; fetch_tiles('/path/bluetopo', geometry='-120.65,33.75,-119.25,34.25'); mosaic_tiles('/path/bluetopo').
7. Band 1 = elevation (NAVD88 m), band 2 = uncertainty, band 3 = contributor id. Join band 3 to the RAT to map source_survey_id, source_institution, survey_date_start/end and bathy_coverage. Mask or flag bathy_coverage = 0 (interpolated) before flow routing.
8. For a low-water-datum version use data_source='modeling'. Legacy alternative: pip install bluetopo, then fetch_tiles / build_vrt. Manual alternative: download the tile-scheme GeoPackage under s3://noaa-ocs-nationalbathymetry-pds/BlueTopo/_BlueTopo_Tile_Scheme/ and follow its GeoTIFF_Link and RAT_Link fields.
Sources: https://pypi.org/project/noaabathymetry/ ; https://noaa-ocs-hydrography.github.io/noaabathymetry/ ; https://github.com/noaa-ocs-hydrography/BlueTopo ; https://registry.opendata.aws/noaa-bathymetry ; https://nauticalcharts.noaa.gov/data/bluetopo_faq.html

## Get the NCCOS merged CINMS bathymetry (1998-2022)
1. Open the NCEI accession page for 0304093 and read the metadata. Record the vertical datum (MLLW or NAVD88?), CRS and the depth-tier rules.
2. Download via https://www.ncei.noaa.gov/archive/accession/download/304093 or the archive path ftp://ftp-oceans.ncei.noaa.gov/nodc/archive/arc0237/0304093/. Use HTTPS if FTP is blocked by the proxy.
3. Mosaic the depth tiers (2 m <40 m, 4 m ~36-80 m, 8 m ~72-160 m, 16 m ~144-320 m). Resolve the overlapping depth ranges by preferring the finer tier, and check for steps at the tier boundaries.
4. Convert to NAVD88 if it is MLLW: add about -0.04 m locally (MLLW is about NAVD88 - 0.04 m at Santa Barbara), or use VDatum.
Sources: https://catalog.data.gov/dataset/nccos-mapping-merged-bathymetry-data-in-the-channel-islands-national-marine-sanctuary-for- ; https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/accession/details/304093

## Get the USGS CoNED Southern California / Channel Islands 1 m TBDEM
1. Option A (NOAA Digital Coast copy, dataset 8658): browse https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/dem/CA_Southern_CoNED_DEM_2016_8658/ (bulk tiles in original CRS). Or use the Digital Coast Data Access Viewer to clip and reproject the AOI.
2. Option B: USGS EarthExplorer (Digital Elevation > CoNED) or the CoNED Project Viewer / The National Map; cite DOI 10.5066/P9UZIYI8.
3. Download Southern_California_Topobathy_Spatial_Metadata_gdb.zip to see which source fed each area. Flag offshore NCI cells sourced from 1930s single-beam soundings or nearshore void fills.
4. Datum is NAVD88 m, NAD83. Resample from 1 m as needed; 1 m over the whole shelf is very large.
Sources: https://www.fisheries.noaa.gov/inport/item/55359 ; https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/dem/CA_Southern_CoNED_DEM_2016_8658/socal_coned_m8658_met_forHumans.html ; https://www.usgs.gov/data/topobathymetric-model-southern-coast-california-and-channel-islands-1930-2014

## Onshore island elevation
1. Preferred: check The National Map downloader / 3DEP or OpenTopography for the 2023-2024 work units CA_LosAngeles_1 (Santa Cruz, Anacapa) and CA_LosAngeles_2 (San Miguel, Santa Rosa); OpenTopography dsid CA_LosAngeles_1_B23. Confirm QL, DEM cell size and datum from the metadata (InPort 80274).
2. Fallback or second epoch: 2010 USGS Channel Islands lidar. Point cloud on OpenTopography (DOI 10.5069/G95D8PS7) or NOAA Digital Coast dataset 1398 (LAZ, NAVD88 GEOID18): https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/1398/index.html. Use the 1 m bare-earth DEMs or grid the class-2 ground returns.
3. Remember the lidar DEMs are hydro-flattened (water set to -1 m or lower). Clip land at the shoreline and let bathymetry take over below it.
Sources: https://www.fisheries.noaa.gov/inport/item/80274 ; https://portal.opentopography.org/usgsDataset?dsid=CA_LosAngeles_1_B23 ; https://portal.opentopography.org/datasetMetadata?otCollectionID=OT.082012.26911.1 ; https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/1398/index.html ; https://www.fisheries.noaa.gov/inport/item/50117

## CSMP mainland-channel layers (context only; none cover island waters)
1. Open the DS 781 Santa Barbara Channel regional catalog: https://pubs.usgs.gov/ds/781/SantaBarbaraChannel/data_catalog_SantaBarbaraChannel.html. Download SedimentThickness_SantaBarbaraChannel and TransgressiveContours_SantaBarbaraChannel (50 m grids and 5 m contours).
2. Download the Point Conception to Hueneme Canyon sediment thickness from ScienceBase item 589cba9fe4b0efcedb764ca2.
3. Read Wong et al. 2012 (OFR 2012-1161) for how depth to the LGM base was modeled (1500 m/s water, 1600 m/s sediment) if you want to replicate the method on chirp data from the island platform (Laws et al. 2020; BOEM 2025-032).
Sources: https://pubs.usgs.gov/ds/781/SantaBarbaraChannel/data_catalog_SantaBarbaraChannel.html ; https://www.sciencebase.gov/catalog/item/589cba9fe4b0efcedb764ca2 ; https://pubs.usgs.gov/publication/ofr20121161

## Vertical and horizontal harmonization
1. Choose a target: NAD83(2011) UTM 11N (EPSG:6340), or EPSG:3310, plus NAVD88 height (EPSG:5703). Store the compound CRS explicitly in configs, since NAPGD2022 is expected 2026-2027.
2. Products already in NAVD88: BlueTopo, CoNED, CUDEM, lidar, CSMP mainland. Products to convert: MLLW (NOS BAGs, USGS San Miguel Passage, probably NCCOS), MHW (NCEI Santa Barbara DEM) and MSL (SoCal CRM).
3. Use NOAA VDatum (Java CLI; region CAsouthn, or the 2025 West Coast regional package vdatum_regional_20250917.zip). Check that island-waters points return valid values, not out-of-coverage nulls.
4. Fallback constant offsets from Santa Barbara 9411340 (NTDE 1983-2001): NAVD88 = MLLW + 0.042 m; MSL = NAVD88 + 0.807 m. MHW is about 1.37-1.41 m above MLLW (Prisoners Harbor 1.368 m). Errors below 0.1 m are negligible against the ±5 m test.
5. To express the DEM relative to present local MSL for sea-level-curve slicing: z_MSL = z_NAVD88 - 0.81 m. Document which datum the chosen RSL curve uses.
6. Reproject the UTM 10N inputs (San Miguel Passage, Shimada, BlueTopo UTM10 mosaic) to the single target CRS before mosaicking.
Sources: https://vdatum.noaa.gov/download.php ; https://vdatum.noaa.gov/about/currentevents.html ; https://tidesandcurrents.noaa.gov/benchmarks/9411340.html ; https://tidesandcurrents.noaa.gov/benchmarks/9410971.html ; https://www.ngs.noaa.gov/datums/newdatums/FAQNewDatums.shtml

## Merge order for one seamless surface (recommended; derived from findings)
1. Priority onshore: 2023-24 3DEP lidar, then 2010 lidar.
2. Nearshore and intertidal join: CoNED 1 m where no modern multibeam exists. Blend over a buffer of tens of metres rather than a hard cut.
3. Shelf, 0 to -320 m: highest-resolution modern multibeam. BlueTopo cells with bathy_coverage = 1 and survey_date of 2004 or later, and/or NCCOS merged tiers. Compare the two where both exist; differences above uncertainty flag datum or processing problems.
4. Gaps: BlueTopo interpolated cells or CoNED legacy soundings. Write a per-cell 'source vintage / interpolated' mask and carry it into findability and paleo-drainage QC.
5. Below -200 m: BlueTopo's GMRT fill, or GMRT directly.
6. Before depression analysis, compare against mapped NCI paleochannels and paleoshorelines (Laws et al. 2020 depths 28-104 m) and against the seam masks.
Sources: https://nauticalcharts.noaa.gov/data/bluetopo_faq.html ; https://catalog.data.gov/dataset/nccos-mapping-merged-bathymetry-data-in-the-channel-islands-national-marine-sanctuary-for- ; https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED

## GMRT fallback grid
1. Read https://www.gmrt.org/services/GridServer/info for the current parameter names. The bounding-box parameters were not verified in this session; reportedly north/south/east/west plus layer=topo|topo-mask, format=geotiff|netcdf|esriascii, resolution=default|low|med|high|max.
2. Request a GeoTIFF for the AOI at resolution=max (about 100 m). Use layer topo-mask to get only real multibeam cells.
3. Use it only below about -200 m or for regional context. It carries no tidal datum.
Sources: https://gmrt.org/services/gridserverinfo.php ; https://www.gmrt.org/services/GridServer/info

## Network allowlist needed by the next agent (this session could not fetch these)
1. Request allowed hosts: www.usgs.gov, pubs.usgs.gov, www.sciencebase.gov, cmgds.marine.usgs.gov, noaa-ocs-nationalbathymetry-pds.s3.amazonaws.com, noaa-nos-coastal-lidar-pds.s3.amazonaws.com, www.ncei.noaa.gov, www.ngdc.noaa.gov, data.ngdc.noaa.gov, www.gmrt.org, portal.opentopography.org, tidesandcurrents.noaa.gov, vdatum.noaa.gov, coast.noaa.gov, apps.nationalmap.gov / tnmaccess.nationalmap.gov.
2. PyPI worked (used to read the noaabathymetry source), so pip and conda installs should be fine.
Sources: https://pypi.org/project/noaabathymetry/

# UNREACHABLE
- https://www.usgs.gov/centers/pcmsc/science/california-state-waters-map-series-map-sheets-and-accompanying-pamphlet (WebFetch: getaddrinfo ENOTFOUND www.usgs.gov; host outside session network allowlist)
- https://pubs.usgs.gov/publication/ds781 (WebFetch: ENOTFOUND pubs.usgs.gov)
- https://www.sciencebase.gov/catalog/item/5b1062c5e4b0c39c934b28db (curl: proxy CONNECT 403, host not allowed)
- All other pages were read only via WebSearch result snippets. Per the proxy's instruction, no further hosts were probed after these failures, so nauticalcharts.noaa.gov, ncei.noaa.gov, gmrt.org, opentopography.org, tidesandcurrents.noaa.gov, vdatum.noaa.gov, fisheries.noaa.gov/inport and the NOAA S3 buckets were not fetched directly.
- Primary text of BOEM OCS Study 2025-032 and Laws et al. 2020 (Quaternary Research 93) not read; only abstracts and snippets.

# OPEN QUESTIONS
- Actual BlueTopo tile coverage, native resolution and source vintages around each northern island and out to -120 m. Intersect the BlueTopo_Tile_Scheme GeoPackage with the AOI and summarize the RAT survey_date and bathy_coverage fields.
- Were the 2017-2022 NOAA CINMS surveys (OPR-L397-RA-17, -FA-21, -FA-22, Shimada 2015-16) all ingested into BlueTopo? Is the remaining unmapped part of CINMS (26% as of Jan 2020) on the Santarosae platform?
- Vertical datum and CRS of the NCCOS merged CINMS GeoTIFFs (NCEI 0304093), and the deeper tier resolutions beyond 16 m.
- Exact CSMP block numbers and status for the San Miguel, Santa Rosa, Santa Cruz and Anacapa blocks (USGS mapping-progress page); whether any island-block bathymetry was ever released as a DS 781 catalog or a CSUMB SFML download.
- Do NCEI CUDEM 1/9 arc-second tiles cover the Channel Islands (check tileindex_NCEI_ninth_Topobathy_2014.zip)?
- Quality level, DEM cell size, vertical datum and exact island footprints of the 2023-2024 USGS 'Los Angeles County and Channel Islands' lidar (work units 300609/300610).
- Does VDatum CAsouthn or the 2025 West Coast model return valid transformations across island waters and the outer NCI shelf?
- Are Laws et al. 2020 chirp lines and BOEM 2025-032 sub-bottom, multibeam and core data publicly archived (e.g. NCEI, BOEM ESPIS, SDSU)? They are the only island-platform sediment and buried-surface sources besides NAMSS.
- Whether NCEI produced any Port Hueneme or newer Santa Barbara-area DEM in NAVD88 (only the 2008 MHW Santa Barbara DEM was found).
- Current GMRT synthesis version number and exact GridServer parameter names.
- Publication years of SIM 3261 (Carpinteria) and SIM 3281 (Santa Barbara), and the DOI for Laws et al. 2020.
# archaeology-sites-data-access

## Braje et al. 2019: exact citation
- verdict: confirmed | confidence: high
- claim: Spec cites 'Braje et al. 2019, Open Quaternary' (doaj.org/article/922ecc5caa1347609245829c90a30151) as the prior GIS model built from island sites above water.

Read the full text (the publisher PDF on storage.googleapis.com, converted with pdftotext). Citation as the paper gives it: Braje, T.J., Maloney, J.M., Gusick, A.E., Erlandson, J.M., Nyers, A., Davis, L., Gill, K.M., Reeder-Myers, L. and Ball, D. 2019. 'Working from the Known to the Unknown: Linking the Subaerial Archaeology and the Submerged Landscapes of Santarosae Island, Alta California, USA.' Open Quaternary 5: 10 (article 10), pp. 1-15. DOI 10.5334/oq.66. Submitted 29 Apr 2019, accepted 06 Sep 2019, published 22 Oct 2019. Licence CC-BY 4.0; publisher Ubiquity Press. Affiliations in 2019: Braje, SDSU Anthropology (corresponding author); Maloney, SDSU Geological Sciences; Gusick, Natural History Museum of Los Angeles County; Erlandson, University of Oregon Museum of Natural & Cultural History; Nyers, Northwest Archaeometrics, Corvallis (he made the maps); Davis, Oregon State University; Gill, UO MNCH and Santa Barbara Botanic Garden; Reeder-Myers, Temple University; Ball, BOEM, Camarillo. Funding: BOEM Cooperative Agreement M15AC00012. The paper was part of an Open Quaternary special issue edited by Hausmann, Colonese and Bailey. A BOEM page and some search tools give a slightly different title ('...Submerged Paleogeography of Santarosae Island, California'). The publisher PDF title above is authoritative. Current affiliations were NOT re-verified. From recollection: Braje may have moved to the University of Oregon MNCH as Executive Director around 2022, and Erlandson is emeritus.

Sources: https://doi.org/10.5334/oq.66 ; https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf ; https://doaj.org/article/922ecc5caa1347609245829c90a30151

## Braje et al. 2019: what the GIS model actually is (inputs, weights, method)
- verdict: corrected | confidence: high
- claim: Spec says Braje et al. 'built a GIS model from the island sites still above water'. The spec's risk table implies the model uses 'expert-weighted factors'.

The model is a heuristic, additive raster-sum overlay. It is NOT fitted statistically to the island sites. The weights come from earlier West Coast studies, not from the Northern Channel Islands sites. The method follows ICF International et al. 2013 (BOEM OCS Study 2013-0115, 'Inventory and Analysis of Coastal and Submerged Archaeological Site Occurrence on the Pacific Outer Continental Shelf'). The values are 'arbitrary but relate to' the site-frequency ranking in Snethkamp et al. 1990, Table III-1 (MMS California, Oregon and Washington archaeological resource study, Vol. III). That ranking is: outer coast > aquatic settings (bays, estuaries, rivers, lakes) > islands and coastal bluffs. Exact parameters from the paper:
(1) Grid: 10 m DEM over the Pacific OCS; final scores aggregated to 1-hectare cells.
(2) Coastline rasters buffered 200 m landward, value 75. Streams buffered 100 m (50 m each side), value 75. Background value 25 everywhere. Where stream and coastline buffers overlap, the cell is treated as estuary, 'resulting in a base value of 150'.
(3) Slope modifier following Jenevein 2010 (MA thesis, Oregon State University): 0-2 deg = 50, 2-5 deg = 30, >5 deg = 5.
(4) Aspect is replaced by winter-solstice solar insolation from ArcGIS Area Solar Radiation, computed on the DEM resampled to 100 m. Seven standard-deviation classes (408-476, 476-481, 481-487, 487-492, 492-497, 497-503, 503-568) were reclassed to 0, 5, 25, 40, 65, 80, 100, then resampled back to 10 m.
(5) Bay/estuary, river mouth and coastal bluff were deliberately left out as separate categories, because they would double-count buffer overlaps. Headlands were not modelled because they were hard to identify on paleolandscapes; the 200 m inland coastline buffer stands in for them.
The scores are summed, so estuary cells 'consistently scored highest'. The authors also compiled existing geophysical data (USGS, NOAA, BOEM, MBARI).
Comparison with the spec: the spec scores multiplicatively with a fitted logistic/MaxEnt model. Braje is additive and expert-heuristic.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf ; https://doi.org/10.5334/oq.66

## Braje et al. 2019: time slices, sea-level basis, outputs and recommendations
- verdict: partially_confirmed | confidence: high
- claim: Spec's validation plan: 'Overlay with Braje et al. 2019's high-probability landforms'.

Time handling: the maximum emergent paleolandscape is set at 19,000 cal BP. Shorelines are projected for every millennium from 19 ka onward, using the glacio-isostatic adjustment of Clark, Mitrovica & Alder 2014 (J. Archaeol. Sci. 52:12-23). The coastline buffers from all slices are then summed, so the output collapses all times into one surface: every cell was coastline or estuary at some point. There is no per-slice output.
Output: a single heat map of 'high probability areas' (Fig. 3), shown with the approximate locations of subaerial Terminal Pleistocene and Early Holocene sites; a Crescent Bay close-up with coring locations is Fig. 4. No discrete list or polygons of 'high-probability landforms' is published.
The top locality, identified earlier by Erlandson 2016 and 'confirmed' by the model, is the submerged paleolandscape between Santa Cruz and Santa Rosa islands (the Santa Cruz Channel / 'Crescent Bay'). Crescent Bay was a south-facing embayment that existed from about 17,000 to 10,000 years ago, sheltered from north-west waves. Five of the largest island drainages flowed through it into the Santa Cruz submarine canyon. The authors also flag the offshore extension of one Santa Rosa Island drainage as high potential.
Recommendations:
- Prefer the protected southern shore of Santarosae; the north shore is wave-eroded.
- Target shorelines from slow sea-level-rise periods (Younger Dryas, about 12,900-11,700 cal BP, and after the 8,200 cal BP meltwater pulse) because they likely held longer, repeated occupations. They caveat that slow rise also means longer wave exposure, so they prefer paleocoasts that were inundated quickly.
- Survey within well-developed drainage networks.
- Next step: analyse the sediment cores that targeted paleochannels, high-amplitude reflectors and possible paleosols.
The model was used only to direct geophysical surveys. The paper reports NO quantitative validation of it (no gain statistic or hit rate). It has no data-availability statement, and the model layers are not published.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Braje et al. 2019: how many sites were used, and in what role
- verdict: corrected | confidence: high
- claim: Spec implies the Braje model was trained on the island sites.

The archaeological record was 'the critical guiding component' only qualitatively. The authors mapped 'all the recorded subaerial terminal Pleistocene and Early Holocene archaeological sites on the NCI older than ~8500 cal BP'. They cite 'nearly 100 documented subaerial Paleocoastal sites', drawing on Gusick & Erlandson 2019. No site count enters any fitting step, because the weights are heuristic. In other words, the 'baseline to beat' was never calibrated or validated against held-out sites. This project can compute Kvamme's gain for a re-implementation of it.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Braje et al. 2019: geophysical survey that followed the model
- verdict: new_information | confidence: high
- claim: 

Regional survey: about 190 km of Edgetech 512i X-Star Chirp sub-bottom data from NOAA R/V Shearwater (Scripps system), 65 regional lines, with a simultaneous Klein 455 sidescan. The sidescan mosaics were processed by the NPS (Bert Ho is thanked); Chirp was processed in SIOSEIS and Seismic Unix, then interpreted in IHS Kingdom and ArcGIS 10.5, using 1500 m/s for time-to-depth conversion.
Detailed survey: four 1 km2 boxes at 25 m line spacing, run from R/V Point Loma (Reson 7125 multibeam at 400 kHz, Edgetech 512 at 1-15 kHz; 112 lines, about 112 km), with gaps filled from R/V Sally Ride (Kongsberg EM712, Knudsen 3.5 kHz).
Results: interpreted dunes; paleochannels feeding Santa Cruz Canyon, including a wide paleovalley with V-shaped channels and high-amplitude anomalies on their banks, and possible estuarine deposits; and seven paleoshorelines across the platform. Three of these were attributed to the Younger Dryas, the post-LGM slow-rise period (about 18.5-13.0 ka) and the LGM. Many paleoshorelines are buried under Holocene sediment and do not show in modern bathymetry (Laws et al. 2019). The paper warns that shoreline models built on modern bathymetry may get the distance from known sites to the ancient shore wrong. This bears directly on any distance-to-shore covariate.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## BOEM final report of the Braje/Gusick project (PC-14-04), 2025, with a revised predictive model
- verdict: partially_confirmed | confidence: medium
- claim: 

Search results show the project's final report: Braje, T.J., Maloney, J., Davis, L., Driscoll, N., Dugan, J., Erlandson, J.M., Gusick, A., Klotsko, S., Laws, A., Miller, R., Nyers, A., Page, H., Reeder-Myers, L. 2025. 'Archaeological and Biological Assessment of Submerged Landforms off the Pacific Coast of California and Oregon, USA.' OCS Study BOEM 2025-032, dated June 2025, about 181 pp. The study areas are the Northern Channel Islands and the central Oregon coast. Search snippets show it contains 'GIS predictive model results from the Northern Channel Islands' (figure index 1-9) and a revised version of the 2013 ICF model (Section 5.1). Predictive models were built for both areas. It also includes intertidal and surf-zone biota surveys on 15 beaches. BOEM study number: PC-14-04. A BOEM news item ('Unearthing the Past Beneath the Waves') announced the report.
I could NOT open the PDF: espis.boem.gov was not attempted, and boem.gov, tethys.pnnl.gov and govinfo.gov were blocked. So the revised model's content, any validation, and any data release are unknown. This report, not the 2019 paper, is now the most current baseline, and the handoff should say so.
A search summary in this session also said Gusick et al. 2022 (Frontiers) reports 26 sediment cores from the Santarosae shelf, with locations chosen by sonar. That was not verified against the paper.

Sources: https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf ; https://tethys.pnnl.gov/sites/default/files/publications/Braje_et_al_2025.pdf ; https://www.govinfo.gov/app/details/GOVPUB-I-0a50046c4959304d79ac281519c2ca0f ; https://www.boem.gov/pc-14-04 ; https://www.boem.gov/sites/default/files/documents/environment/PC-14-04-Fact-Sheet.pdf ; https://www.boem.gov/newsroom/ocean-science-news/unearthing-past-beneath-waves

## How many early sites are known: checking the spec's 'only about 20'
- verdict: corrected | confidence: medium
- claim: Spec: 'Only about 20 early sites are known in the primary area (Frontiers 2022)'.

For the spec's own 8-14 ka window the published count is about 100, not 20. Braje et al. 2019 (citing Gusick & Erlandson 2019) say: 'archaeologists have identified nearly 100 subaerial Paleocoastal (~13,000-8,000 cal BP) sites on the NCI, including several radiocarbon dated between ~13,000 and 11,700 cal BP.' One published cluster on Santa Rosa and Santa Cruz islands alone holds 'at least 26 sites that produced crescents and CIB points and/or radiocarbon dates older than ~8500 cal BP' are known (Erlandson et al. 2019; Gusick & Erlandson 2019).
The count depends heavily on the age cutoff:
- Older than about 11.7 ka (Terminal Pleistocene): a handful. Braje 2019 names about 10 (see the next finding); with SRI-997/H and SRI-708, about 12 sites start at or before about 11.1 ka.
- Older than 10 ka: probably a few tens. Not verified.
- 13-8 ka (or older than about 8.5 ka): about 100.
So 'about 20' could fit a Terminal-Pleistocene-only count, but not the 8-14 ka window. I could not check what Gusick et al. 2022 actually says, because frontiersin.org was unreachable and the search budget ran out.
Three caveats on the about-100 figure:
(a) Many sites are dated only by diagnostic artifacts: Channel Island Barbed (CIB) points, Channel Island Amol points and crescents, which persist for about 4,000 years. A site's time slice is therefore uncertain by several thousand years unless it has 14C dates.
(b) Sites cluster tightly: several Paleocoastal sites cluster along a single drainage; SMI-678/679/680/701 form one complex. The effective independent sample is much smaller than the site count.
(c) 14C dates on marine shell need a local reservoir correction (delta-R).

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf ; https://www.frontiersin.org/articles/10.3389/feart.2022.941911

## Named Terminal Pleistocene / earliest Holocene sites (island-level only)
- verdict: confirmed | confidence: high
- claim: Task list: Arlington Springs CA-SRI-173, Daisy Cave CA-SMI-261, CA-SRI-512, CA-SMI-678/679, CA-SRI-26, CA-SRI-997.

All of these, and more, are named in Braje et al. 2019:
- CA-SRI-173, Arlington Springs (Santa Rosa): deeply buried human remains, about 13,000 cal BP (Johnson et al. 2002, Proc. 5th California Islands Symposium pp. 541-545; Orr 1968).
- CA-SRI-26 and CA-SRI-512 (Santa Rosa): two buried middens. SRI-512 has thousands of waterfowl and seabird bones and very small CIB points (Erlandson et al. 2011a Science 331:1181-85; Erlandson, Rick & Jew 2011b, Current Research in the Pleistocene 28:35-37).
- CA-SRI-723 and CA-SRI-706 (Santa Rosa): low-density middens (Rick et al. 2013, J. Field Archaeology 38(4):324-331, DOI 10.1179/0093469013Z.00000000065).
- CA-SMI-678, -679, -680, -701 (San Miguel; one site complex): several small shell middens and a massive lithic scatter (Erlandson et al. 2011a).
- CA-SMI-261, Daisy Cave (San Miguel): a low-density shell midden stratum (Erlandson et al. 1996, Radiocarbon 38(2):355-373).
- CA-SRI-708 (Santa Rosa): a large multicomponent shell midden. An indurated paleosol about 11,100 cal BP yields rocky-shore and estuarine shellfish, bird, fish and marine mammal bone, crescents and CIB points (Erlandson et al. 2019 Antiquity, 'in press' in 2019; final volume and pages not verified).
- CA-SRI-997/H (Santa Rosa): a discrete paleosol 14C-dated about 11,700-10,500 cal BP, with crescents, CIB points and thousands of debitage pieces. Carbonized Brodiaea-type corms and Calochortus bulbs show geophyte use by at least 11,600 cal BP (Gill 2015, 2016). It is one of several clustered Paleocoastal sites (Erlandson, Braje & Gill 2019, PaleoAmerica, DOI 10.1080/20555563.2019.1653157).
Ages for SRI-512 and the San Miguel complex sites were not given numerically in Braje 2019. From recollection (unverified), Erlandson et al. 2011 Science dated its three sites (SMI-678, SMI-679, SRI-512) to about 12,200-11,200 cal BP. Also from recollection (unverified): Daisy Cave's earliest stratum is about 11,500 cal BP, and it has Early Holocene fishing evidence (bone gorges, cordage) from about 10,000-8,600 cal BP.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf ; https://doi.org/10.5334/oq.66

## Santa Cruz Island early sites
- verdict: unverified | confidence: low
- claim: 

Braje et al. 2019 confirms only, generically, that Paleocoastal sites occur on Santa Cruz Island. It also cites Glassow, Perry & Paige 2008, 'The Punta Arena Site: Early and Middle Holocene Cultural Development on Santa Cruz Island' (SBMNH Contributions in Anthropology No. 3), and Gill 2015 (UCSB PhD on geophyte use, Santa Cruz Island).
Amy Gusick's UCSB dissertation (about 2012) covers Early Holocene Santa Cruz Island sites. I did not record trinomials I could not confirm. Next step: build the Santa Cruz list from Gusick & Erlandson 2019 (An Archaeology of Abundance, Univ. Press of Florida, pp. 59-97, DOI 10.5744/florida/9780813056166.003.0003) and Braje, Erlandson & Rick 2013 ('Points in space and time', in Jazwa & Perry eds., California's Channel Islands, Univ. Utah Press, pp. 72-106).

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Settlement-pattern factors published for early Channel Islands sites
- verdict: confirmed | confidence: high
- claim: Spec factor list (fresh water, river mouths, rocky shores/kelp, sheltered bays, raised ground, caves, tool stone).

Braje et al. 2019 state that Terminal Pleistocene and Early Holocene sites on the Northern Channel Islands 'occur near freshwater and toolstone sources, caves and rockshelters, productive kelp forest, estuarine, and wetland habitats, and on elevated landforms with strategic viewsheds'. This closely matches the spec's factor list. 'Strategic viewsheds' and 'wetlands' are not in the spec's list and could be added.
Supporting specifics:
- Most Crescent Bay sites are short-term camps overlooking a paleoestuary, where people retooled their hunting gear and hunted seabirds.
- SRI-997/H was probably placed for fresh water (an adjacent drainage) and plant foods (geophytes).
- Archaeological data show an estuary on Santa Rosa Island between about 11,200 and 5,000 years ago (Erlandson et al. 2019; Rick 2009). Pollen cores record estuarine habitat giving way to freshwater marsh over the last about 6,000-7,000 years (Anderson et al. 2010, J. Quaternary Sci. 25(5):782-797).
- Crescents are associated with lakes, marshes and coasts across the Far West (Moss & Erlandson 2013; Sanchez, Erlandson & Tripcevich 2016, North American Archaeologist).
- Preservation: prevailing north-west winds and waves favour survival on the protected south shore.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Distance of early sites from their contemporary shoreline (extrapolation risk)
- verdict: confirmed | confidence: high
- claim: Review note: sites on the modern islands mostly sat back from the shoreline of their day, several km inland.

Braje et al. 2019: paleogeographic reconstructions suggest CA-SRI-997/H 'may have been situated as much as 5 to 8 km from shoreline and coastal habitats during its occupation'. The authors note that sites near modern shorelines 'may have been far removed from the coast during time of habitation and characterized as inland sites prior to marine transgression, which can present different patterns of settlement and resource use' (citing Ford & Halligan 2010). This is direct published support for the review's covariate-shift warning.
Two more cautions from the paper:
- Buried paleoshorelines (Laws et al. 2019) mean that distances estimated from modern bathymetry may be wrong.
- The 2019 model relies on land-based analogs 'as one of numerous guiding factors'.
Published sea-level context: about 100-110 m lower at the LGM (Clark et al. 2014; Reeder-Myers et al. 2015). Santarosae was about 125 km long, largest at about 20 ka, began separating about 11 ka, and lost about 75% of its area. Near Crescent Bay, sea level in the Terminal Pleistocene stood about 65-55 m below present. The north-east Santa Rosa to north-west Santa Cruz land bridge was cut only after about 9,000 years ago. Note the tension with the spec's '80-85 m lower' at first arrival; this needs the sea-level workstream.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Toolstone: Cico chert (San Miguel) and Wima chert (Santa Rosa)
- verdict: unverified | confidence: low
- claim: Task premise: early sites associate with Cico chert on San Miguel and Wima chert on Santa Rosa.

Braje et al. 2019 says only 'near ... toolstone sources' and describes a 'massive lithic scatter' on San Miguel. From recollection, not verified: Erlandson et al. 2011 Science describe the San Miguel complex sites as tied to a local Cico chert source used for quarrying and workshop activity, and 'Wima chert' is a Santa Rosa Island source. I could not find a source naming the outcrops or their mapped extent this session. Both should be checked in Erlandson et al. 2011a and Braje et al. 2013 before 'distance to chert' becomes a factor. Offshore geology maps will not show these cherts anyway; they are known from island outcrops.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Tectonic uplift of the Northern Channel Islands (input to the sea-level workstream)
- verdict: new_information | confidence: high
- claim: Review note: check whether the Reeder-Myers curve includes tectonic vertical motion.

Braje et al. 2019: 'the NCI are uplifting at rates of 0.12-0.20 m/ka (Pinter et al., 2003; Laws et al., 2019)'. Over 13 kyr that is about 1.6-2.6 m, inside the spec's +/-5 m sensitivity test but not negligible. Chaytor et al. 2008 (GSA Bulletin 120(7-8):1053-1071, DOI 10.1130/B26316.1) interpreted an LGM shoreline at about 90 m depth on the southern Santa Cruz platform edge, and used submerged paleoshorelines to measure vertical motion.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## p3k14c: obfuscation, LocAccuracy, true-coordinate access, citation
- verdict: partially_confirmed | confidence: medium
- claim: Review notes (verified in session 1): in the public release, US and Canada coordinates are moved to the county/admin centroid; LocAccuracy runs 0-3 (1 = county for US, 2 = within 500 m, 3 = exact); a true-coordinate version is available via tDAR for archaeological professionals only. Spec: 180,070 dates.

I could not re-verify this session: p3k14c.org, core.tdar.org and nature.com were refused by the network proxy, and the search budget was exhausted. The obfuscation and LocAccuracy details stand as verified in session 1 from p3k14c.org/download and the codebook.
Citation, from recollection (medium-high confidence, unverified): Bird, D., Miranda, L., Vander Linden, M., Robinson, E., Bocinsky, R.K., Nicholson, C., Capriles, J.M., Finley, J.B., Gayo, E.M., Gil, A., d'Alpoim Guedes, J., Hoggarth, J.A., Kay, A., Loftus, E., Lombardo, U., Mackie, M., Palmisano, A., Solheim, S., Kelly, R.L. and Freeman, J. 2022. 'p3k14c, a synthetic global database of archaeological radiocarbon dates.' Scientific Data 9: 27. DOI 10.1038/s41597-022-01118-7. The 180,070-date figure in the spec is consistent with my recollection of the paper.
Implications for this project: all Santa Barbara County sites (every San Miguel, Santa Rosa and Santa Cruz site) collapse to one county centroid in the public file. p3k14c is useful only for site names, SiteIDs and dates, to cross-check the literature list, never for locations. Not verified: the exact meaning of code 0 (probably 'no/unknown coordinates') and the tDAR request workflow (probably a tDAR account plus a request to the dataset's confidential-access owner).

Sources: https://www.p3k14c.org/download ; https://doi.org/10.1038/s41597-022-01118-7

## Xronos
- verdict: unverified | confidence: low
- claim: Spec links p3k14c via https://xronos.ch/sites/10661.

xronos.ch was refused by the proxy, and no searches were left. From recollection, not verified: XRONOS is an open chronometric-data infrastructure run from the University of Bern (associated with Martin Hinz and Joe Roe). It aggregates radiocarbon datasets including p3k14c, with site pages at xronos.ch/sites/<id>. It probably inherits p3k14c's US coordinate obfuscation, so it cannot supply precise locations either. Which site /sites/10661 is was NOT checked. The formal Xronos citation was not found.

Sources: https://xronos.ch/sites/10661

## CHRIS: which Information Center covers the islands
- verdict: unverified | confidence: medium
- claim: Task: CCIC at UCSB for Santa Barbara County? SCCIC for Ventura County?

OHP and CHRIS pages were refused by the proxy, and no searches were left. From recollection (medium-high confidence):
- CHRIS is administered by the California Office of Historic Preservation (State Parks) through regional Information Centers housed at universities.
- The Central Coast Information Center (CCIC), Dept. of Anthropology, UC Santa Barbara, covers Santa Barbara and San Luis Obispo counties.
- The South Central Coastal Information Center (SCCIC), California State University Fullerton, covers Los Angeles, Orange and Ventura counties.
County assignment: San Miguel, Santa Rosa, Santa Cruz (and Santa Barbara Island) are in Santa Barbara County, so CCIC; site trinomials CA-SMI-, CA-SRI-, CA-SCRI- are issued there. Anacapa (CA-ANI-) and San Nicolas are in Ventura County, so SCCIC.
Inference: because published trinomials exist for the key sites, the Information Centers hold at least a basic record (DPR 523 forms) for each. NPS records (ASMIS) may be more complete or more current for park lands.

Sources: https://ohp.parks.ca.gov/

## CHRIS: access qualifications, forms, fees
- verdict: unverified | confidence: low
- claim: Review notes: records need professional standing, so access goes through collaborators.

Could not verify this session; the OHP site was unreachable. From recollection, not verified:
- Confidential archaeological location data are released only to users who meet the Secretary of the Interior's Professional Qualification Standards (36 CFR Part 61) in archaeology, or to people working under such a person.
- Users sign a CHRIS access/use agreement and submit a records-search request form to the relevant Information Center.
- Fees follow a statewide CHRIS fee schedule: hourly staff time, per-record and GIS-data charges, and priority surcharges. I do not have current dollar amounts and none should be quoted until checked.
Practical consequence: unchanged from the review. Site records require professional qualification, so access goes through a qualified collaborator. Access goes through a qualified collaborator, ideally the Braje/Gusick/Erlandson group, who already hold the data, plus the NPS.

Sources: https://ohp.parks.ca.gov/

## Channel Islands National Park, ARPA, and Santa Cruz Island land managers
- verdict: unverified | confidence: low
- claim: Spec: 'Federal law bars public release of where archaeological resources lie' (16 U.S.C. 470hh). Desk work only.

nps.gov was refused by the proxy. From recollection, not verified:
- Santa Rosa Island and eastern Santa Cruz Island (about 24%) are NPS-owned.
- Western Santa Cruz Island (about 76%) is owned by The Nature Conservancy. The UC Natural Reserve System's Santa Cruz Island Reserve (administered by UCSB) operates a field station there; researchers apply through UC NRS, and TNC must approve archaeological work.
- San Miguel Island is US Navy-owned and NPS-managed.
- Site location data on federal land are protected under ARPA (16 U.S.C. 470hh) and NHPA (54 U.S.C. 307103). Excavation or removal needs ARPA/park permits (43 CFR 7; NPS research permits through the Research Permit and Reporting System).
- Desk-based use of NPS site locations would need a data-sharing/confidentiality agreement with the park's cultural resources staff. The park's site inventory is held in NPS ASMIS.
None of these procedures or contacts were checked this session.

Sources: https://law.counselstack.com/usc/16/470hh

## Kvamme's gain: definition and how the spec's pass mark maps onto it
- verdict: new_information | confidence: medium
- claim: Spec pass mark: the top 10% of ranked land holds at least half of held-out sites.

Kvamme's gain = 1 - (proportion of area in the high-probability zone / proportion of sites in that zone). Values near 1 are strongly predictive, 0 is no better than random, and negative values mean the model is worse than random. The usual reference, from recollection and not re-verified online, is Kvamme, K.L. 1988, 'Development and testing of quantitative models', in Judge, W.J. and Sebastian, L. (eds.), Quantifying the Present and Predicting the Past, US Bureau of Land Management, Denver, pp. 325-428.
The spec's pass mark (10% of area holding at least 50% of sites) equals gain = 1 - 0.10/0.50 = 0.80 for the top-decile zone (my arithmetic). Report gain together with the zone's area share, because gain depends on where the cutoff is drawn. Also report the 'indicative value' or frequency ratio (proportion of sites / proportion of area; 5.0 at the pass mark), and a cumulative capture curve of sites against ranked area. I found no canonical 'good gain' threshold this session; do not cite one without a source.

Sources: 

## Small-sample uncertainty for the calibration test (computed)
- verdict: confirmed | confidence: high
- claim: Review note: with about 20 sites, 'half in the top 10%' is uncertain by about +/-20 points.

Clopper-Pearson 95% intervals for a 50% observed capture rate, my own exact binomial calculation:
- n=10: 19-81%
- n=15: 27-79%
- n=20: 27-73% (gain 0.80, 95% CI about 0.63-0.86)
- n=26: 30-70%
- n=30: 31-69%
- n=50: 36-64%
- n=100: 40-60% (gain CI about 0.75-0.83)
Against the 10% random null, the smallest significant count (one-sided p<0.05) is 5 of 20, 7 of 30, 10 of 50 and 16 of 100. So beating random is easy; showing the pass mark of at least 50% is met is not.
Recommendations:
- Pool held-out predictions across folds before computing the rate.
- Count site clusters or complexes as the unit (e.g. the San Miguel complex, a Santa Rosa drainage cluster) and bootstrap by cluster, because clustered sites inflate the apparent n.
- Report the CI and the random-null p-value next to the point estimate.
From recollection, not verified this session, the presence-only evaluation methods to add are the continuous Boyce index (Hirzel et al. 2006, Ecological Modelling 199:142-152) and spatial block CV (Roberts et al. 2017, Ecography 40:913-929; Valavi et al. 2019, the blockCV package, Methods in Ecology and Evolution 10:225-232).

Sources: 

## Braje 2019 can be re-implemented as an open baseline
- verdict: new_information | confidence: high
- claim: Spec: 'Overlay with Braje et al. 2019's high-probability landforms; explain where and why they disagree.'

The 2019 layers are not published. But the paper gives every parameter (buffer widths, values, slope classes, insolation classing, 10 m/100 m resolutions, millennial shorelines from 19 ka on the Clark et al. 2014 GIA), so the baseline can be rebuilt on the project's own merged DEM.
One exception: the insolation class breaks (408-568) are in the authors' units and specific to their DEM. Re-derive the seven standard-deviation classes from your own insolation raster rather than reusing the numbers.
The rebuilt baseline then gets the same held-out gain test as the project's model, which answers the spec's 'baseline comparison' quantitatively. When obtainable, compare it with the authors' actual layers or the BOEM 2025-032 revised model.

Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

# PROCEDURES

## Get the Braje et al. 2019 full text (works from this environment)
1. WebFetch https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf. The binary is saved under the session's tool-results folder. doaj.org, openquaternary.com and doi.org were not reachable.
2. Copy the PDF into its own new scratch directory and run: pdftotext -layout braje2019.pdf braje2019.txt
3. Methods are in Section 4 (pp. 4-6). Crescent Bay results are on pp. 6-9. Figure 3 is the heat map; Figure 4 is the Crescent Bay close-up with cores.
4. Do not digitize site locations from the figures into the public repo. Treat anything derived from them as private/.
Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Re-implement the Braje 2019 heuristic baseline
1. Inputs: the project's merged 10 m DEM, shorelines for each millennium from 19 ka to 8 ka (they used Clark et al. 2014 GIA; also try the local curve), and a stream network from flow routing on each slice.
2. For each millennial shoreline, buffer 200 m landward and assign 75. Buffer streams 100 m total (50 m each side) and assign 75. Give every other cell a background of 25. Where stream and coast buffers overlap, the value is 150 (estuary).
3. Slope modifier: 0-2 deg = 50, 2-5 deg = 30, >5 deg = 5.
4. Insolation: compute winter-solstice insolation on the DEM resampled to 100 m (ArcGIS Area Solar Radiation; GRASS r.sun is a substitute). Split into seven standard-deviation classes, map them to 0/5/25/40/65/80/100, and resample to 10 m.
5. Sum all components, combining the millennial coastline layers as the paper does (collapsed through time), then aggregate to 1-ha cells.
6. Evaluate it with the same spatial-CV gain test as the project's model.
Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf

## Get the BOEM 2025-032 final report (the newest baseline)
1. Allow espis.boem.gov (or tethys.pnnl.gov) in the session network settings. Then fetch https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf, or the Tethys mirror https://tethys.pnnl.gov/sites/default/files/publications/Braje_et_al_2025.pdf.
2. Read Section 5.1 (revised predictive model), the NCI model figure (about 1-9), the core results, and any data-availability or GIS-deliverable statement.
3. If GIS layers are not public, ask BOEM Pacific Region (Camarillo; David Ball was the 2019 BOEM co-author) and the PIs for them as part of the collaboration request.
Sources: https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf ; https://www.boem.gov/pc-14-04

## Build the early-site training list from literature (no coordinates in the public repo)
1. Start with the sites named in Braje 2019: SRI-173, SRI-26, SRI-512, SRI-706, SRI-723, SRI-708, SRI-997/H, SMI-261, SMI-678, SMI-679, SMI-680, SMI-701.
2. Extend it from Gusick & Erlandson 2019 (An Archaeology of Abundance, UP Florida, DOI 10.5744/florida/9780813056166.003.0003), Braje, Erlandson & Rick 2013 (Points in space and time), Erlandson et al. 2011 Science 331:1181-85, Rick et al. 2013 JFA 38(4):324-331, Erlandson, Braje & Gill 2019 PaleoAmerica (DOI 10.1080/20555563.2019.1653157), Erlandson et al. 2019/2020 Antiquity (estuaries), Gusick et al. 2022 Frontiers, and BOEM 2025-032.
3. For each site record: island, setting type (cave, bluff, canyon mouth, terrace, lithic source), dating basis (14C with lab number and material, or diagnostic artifacts only), age range in cal BP (with delta-R for marine shell), and cluster or complex ID. Keep any location only in private/.
4. Cross-check names and dates against p3k14c (public file; Province or County = Santa Barbara). Expect county-centroid coordinates; never use them as locations.
5. Decide the age cutoff explicitly and report the count under at least two cutoffs (older than 11.7 ka; 13-8 ka).
Sources: https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf ; https://www.p3k14c.org/download

## Request site records (through a qualified collaborator)
1. Find a collaborator who meets the Secretary of the Interior's Professional Qualification Standards in archaeology. Preferably this is the Braje, Gusick, Erlandson, Gill and Reeder-Myers group, who already hold the island site data.
2. CHRIS: Santa Barbara County islands (San Miguel, Santa Rosa, Santa Cruz) go to the Central Coast Information Center at UCSB. Anacapa (Ventura County) goes to the South Central Coastal Information Center at CSU Fullerton. Verify both assignments and the current forms and fee schedule on the OHP CHRIS pages first; they could not be checked this session.
3. NPS Channel Islands National Park: contact the park's cultural resources staff about a data-sharing and confidentiality agreement for ASMIS site locations (desk use only). Any field sampling needs NPS research or ARPA permits. San Miguel Island is Navy-owned.
4. Santa Cruz Island west of the NPS boundary: The Nature Conservancy (landowner), and the UC NRS Santa Cruz Island Reserve for research access.
5. Keep all received locations in the git-ignored private/ folder and generalize to 5 km or coarser in anything public.
Sources: https://ohp.parks.ca.gov/ ; https://law.counselstack.com/usc/16/470hh

## Evaluate models: gain and small-sample reporting
1. For each spatial-CV fold, rank the held-out region's cells, take the top 10% by area, and count held-out sites (or site clusters) inside it. Pool counts across folds.
2. Report: capture rate with a Clopper-Pearson 95% CI; Kvamme's gain = 1 - 0.10/capture rate (the pass mark of 50% equals gain 0.80); a one-sided binomial p-value against p=0.10; and the cumulative capture curve.
3. Bootstrap by site cluster rather than by site.
4. Add the continuous Boyce index as a presence-only check.
5. Run exactly the same evaluation on the re-implemented Braje 2019 baseline and a random baseline.
Sources: 

# UNREACHABLE
- https://doaj.org/article/922ecc5caa1347609245829c90a30151 (WebFetch: getaddrinfo ENOTFOUND, host not allowed)
- https://www.openquaternary.com/articles/10.5334/oq.66 (WebFetch: ENOTFOUND)
- https://www.boem.gov/pc-14-04 (WebFetch: ENOTFOUND)
- https://tethys.pnnl.gov/publications/archaeological-biological-assessment-submerged-landforms-pacific-coast-california (WebFetch: ENOTFOUND)
- https://www.govinfo.gov/app/details/GOVPUB-I-62dd977b8732a0dad97f1a0cf1803c2d (WebFetch: ENOTFOUND)
- https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf (not attempted: the tool advised stopping after repeated host failures; the host must be allowed)
- https://www.p3k14c.org (curl: proxy 403, host not allowed)
- https://core.tdar.org (curl: proxy 403)
- https://xronos.ch (curl: proxy 403)
- https://www.nature.com (curl: proxy 403; p3k14c Sci Data paper)
- https://ohp.parks.ca.gov (curl: proxy 403; CHRIS pages)
- https://www.nps.gov (curl: proxy 403)
- https://doi.org (curl: proxy 403)
- https://www.frontiersin.org/articles/10.3389/feart.2022.941911 (unreachable in session 1; not retried)
- WebSearch: the shared budget (200 calls across all agents) was exhausted after 2 searches in this agent, so items marked unverified rely on recollection and could not be checked

# OPEN QUESTIONS
- What does BOEM 2025-032 Section 5.1 (revised predictive model) contain? Was it validated, are GIS layers released, and what do the cores show (paleosols, any cultural material)?
- What exactly does Gusick et al. 2022 (Frontiers) say about the number of early sites? Is 'about 20' a Terminal-Pleistocene-only count? Check against Gusick & Erlandson 2019, which is behind the 'nearly 100' figure.
- How many of the about 100 Paleocoastal sites are 14C-dated rather than assigned by CIB, Amol or crescent diagnostics? What is the 14C-only count for 13-8 ka?
- Confirm the age and source details of Cico chert (San Miguel) and Wima chert (Santa Rosa), and whether their outcrops are mapped.
- List the Santa Cruz Island Early Holocene sites with trinomials (from Gusick & Erlandson 2019 and Glassow et al. 2008).
- Final publication details for Erlandson et al. 'Late Pleistocene estuaries, paleoecology, and humans on North America's Pacific Coast' (Antiquity, 'in press' in 2019) and for Laws et al. on Chirp paleoshoreline mapping (Quaternary Research?).
- CHRIS: confirm the CCIC and SCCIC county coverage, current access-agreement forms, the qualification wording and the 2025-2026 fee schedule. Has OHP launched a statewide online CHRIS data system?
- NPS Channel Islands: who handles data-sharing requests for site locations (park archaeologist or cultural resources chief), and what agreement is required for desk-only modeling use?
- The p3k14c tDAR true-coordinate request process (who approves it, what credentials are needed), and the meaning of LocAccuracy code 0.
- Current affiliations of Braje, Gusick, Maloney, Gill, Reeder-Myers, Nyers and Ball, needed for outreach; only the 2019 affiliations were verified.
- Were any 2023-2026 papers published on Santarosae submerged-landscape results (core analyses, sedaDNA, new site finds)? This could not be searched this session.
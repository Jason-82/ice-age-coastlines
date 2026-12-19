# Completeness critique of the 2026-12-19 research pass


## Contradictions

- **Issue:** Several plans still assume CSMP state-waters data exist around the islands. Bathymetry and subsurface agents found that the island CSMP blocks are only 'Partial', with no published map set, bathymetry, habitat, geology or sediment-thickness layer for San Miguel, Santa Rosa, Santa Cruz or Anacapa. Methods-tooling still relies on CSMP in three places: P1 merge priority 'CSMP > lidar > BlueTopo', a 3-nmi CSMP/BlueTopo seam to feather, and CSMP 'rock' substrate for cliff and rocky-shore detection in P4. The review notes ('CSMP/BlueTopo seam at 3 nm will create fake channels'; suggested next step 'pull CSMP layers for the islands') and spec step 1 make the same assumption.
  - Dimensions: bathymetry-elevation-data, subsurface-seismic-preservation, methods-tooling, review-notes, spec
  - Resolution hint: Rebuild the step-1 plan around what actually exists. Use BlueTopo as the base (it has per-pixel bathy_coverage and survey-date flags) and cross-check it against NCCOS merged CINMS bathymetry (NCEI 0304093; 2/4/8/16 m depth tiers). Add CoNED 1 m for the land–sea join, 2023-24 3DEP lidar or 2010 lidar onshore, and GMRT below -200 m. Treat survey-vintage boundaries, NCCOS tier boundaries and interpolated cells as the seam risks, not the 3-nmi line. Find a substrate layer for the island shelf separately; CSMP will not supply one.

- **Issue:** Two questions are settled inconsistently: what can supply the 'buried ground' correction (step 3), and how NAMSS is described. The spec says CSMP compiled 'statewide' sediment-thickness and transgressive-surface layers, and that NAMSS 'shows old land surfaces buried under sediment'. The review says to use the CSMP high-resolution seismic lines for the upper meters. Agents found three problems with this. The CSMP thickness and transgressive grids, and the OFR 2008-1246 chirp and minisparker lines behind them, cover only mainland state waters from Refugio to Hueneme. Industry MCS in NAMSS cannot resolve the upper ~10–50 m (USGS TM 2-E4). The review also calls NAMSS 'mostly 2D … principally USGS 1975–1990', but the subsurface agent reports 588 3D surveys and downloadable industry 3D volumes for the western Santa Barbara Channel (Kluesner et al. 2020).
  - Dimensions: subsurface-seismic-preservation, bathymetry-elevation-data, review-notes, spec
  - Resolution hint: State plainly that the island platform has no public sediment-thickness input. The only usable sources are the Maloney/Gusick chirp and cores (BOEM PC-14-04, NOAA OE 2021-23, late-2025 Sally Ride), which come through collaboration. Elsewhere, flag cells as 'needs sub-bottom survey'. Use CSMP mainland grids only as an analog. Query the NAMSS portal for any 3D or USGS high-resolution lines over the platform at less than 120 m before ruling it out entirely.

- **Issue:** Sources disagree on sea level at first occupation and in the Terminal Pleistocene. The spec and the sea-level agent's reading of Reeder-Myers 2015 put RSL at about -80 to -85 m at ~13 ka. The archaeology agent, reading the Braje 2019 full text, reports about -55 to -65 m near Crescent Bay in the Terminal Pleistocene. Erlandson et al. 2020 (ICE-6G_C/Argus) give -60 ± 5 m at 11.7 ka, and one citing paper gives ~-90 m. Taken together these imply 15–19 mm/yr of rise between 13 and 11.7 ka. A related tension: Reeder-Myers' -20 m (west) at 8 ka and Gusick 2022's 40 m contour as Santarosae at ~9 ka imply about 20 mm/yr between 9 and 8 ka.
  - Dimensions: sea-level-tectonics-paleogeography, archaeology-sites-data-access, spec
  - Resolution hint: Read the Reeder-Myers figures (open UNL copy) and the Braje 2019 text to pin down which age 'Terminal Pleistocene' refers to. Then fix one baseline curve and run the Clark/ANU and ICE-6G_C/Argus curves as explicit alternative scenarios, rather than averaging quoted numbers.

- **Issue:** Values for the LGM lowstand do not fit together. Reported figures are about -100 to -110 m (Braje 2019 citing Clark 2014 and Reeder-Myers), -106 m (spec/Hill), and the deepest Laws shoreline at ~104 m, which is read as LGM. The archaeology agent says Chaytor 2008 interpreted an LGM shoreline at ~90 m on the southern Santa Cruz platform edge, and BOEM 2013 used a eustatic Fairbanks curve (~-120 m). The sea-level agent also states that intermediate-field GIA (Clark et al. 2014) makes local lowstands DEEPER than eustatic, which is about -125 to -134 m (147 m is quoted at 44.5°N). A local value of -100 to -110 m is shallower than eustatic, which contradicts that mechanism unless southern California behaves differently.
  - Dimensions: sea-level-tectonics-paleogeography, archaeology-sites-data-access, subsurface-seismic-preservation, spec
  - Resolution hint: Get the actual Clark 2014 and Reeder-Myers predicted RSL at the NCI for 20 ka. Check whether -100 to -110 m includes uplift or is a model value. Record in config which lowstand each source assumed.

- **Issue:** Tectonic uplift rates conflict and are not independent of the sea-level curve. Laws 2020 gives 0.16 m/ka. Muhs 2014 gives 0.12–0.20 m/ka. Chaytor 2008 gives 1.44 ± 0.46 mm/yr, which the subsurface agent describes as 20–45 m of uplift over ~25 ka. A 2021 Muhs summary gives 0–0.09 m/ka for Santa Cruz Island. The sea-level agent attributes 0.12–0.20 m/ka to Muhs 2014, while the archaeology and SE Alaska agents report that Braje 2019 attributes it to Pinter et al. 2003 and Laws 2019; the sea-level agent describes Pinter 2003 as a paper on fold growth and isostatic subsidence. Shoreline-derived rates (Laws, Chaytor) depend on the RSL curve and LGM level each study assumed. Stacking Laws' rate on top of a different GIA curve, as the sea-level procedure proposes, may double-count or mismatch.
  - Dimensions: sea-level-tectonics-paleogeography, subsurface-seismic-preservation, archaeology-sites-data-access, southeast-alaska
  - Resolution hint: For each uplift rate, record the curve and LGM level it was derived with, and pair them as such in the scenario set. Verify which paper Braje 2019 actually cites for 0.12–0.20 m/ka. Treat Chaytor's rate as local to the SE platform corner unless re-derived.

- **Issue:** Reported paleoshoreline depths differ. Laws et al. 2020 gives seven chirp-mapped paleoshorelines at ~28–104 m (sea-level, subsurface and research-landscape agents). The bathymetry agent's snippet of BOEM 2025-032, from the same group, says ~22–90 m.
  - Dimensions: bathymetry-elevation-data, sea-level-tectonics-paleogeography, subsurface-seismic-preservation
  - Resolution hint: Read BOEM 2025-032 and check whether the difference comes from a different dataset, area, datum (MLLW vs MSL), or a buried vs seafloor depth convention.

- **Issue:** The size of the training set is disputed. The spec (citing Frontiers 2022) says ~20 early sites. The archaeology agent, reading Braje 2019 citing Gusick & Erlandson 2019, finds 'nearly 100' Paleocoastal sites for 13–8 ka, with ≥26 sites older than 8.5 ka around Crescent Bay alone. The research-landscape agent has a BOEM 2025 snippet saying '102 known Paleocoastal sites'. Methods-tooling's covariate budget (3–5 covariates, small-n jackknife) and the review's ±20-point CI both rest on n ≈ 20.
  - Dimensions: archaeology-sites-data-access, research-landscape-ethics-law, methods-tooling, spec, review-notes
  - Resolution hint: Report counts under explicit cutoffs (older than 11.7 ka; 13–8 ka) and by dating basis (14C vs diagnostic artifacts). Report them by spatial cluster as well, since clustering shrinks the effective n. Find where the spec's '~20' comes from in Gusick 2022. Re-size the covariate and CV plan once the number is known.

- **Issue:** The review and methods-tooling P5 propose using 'Braje et al. expert weights' as Bayesian priors on each covariate. The archaeology agent, from the full text, shows that Braje 2019 is an additive raster sum. It uses coastline and stream buffer scores (25/75/150), slope classes and insolation classes, taken from Snethkamp 1990 / ICF 2013 and called 'arbitrary but related'. It has no weights for fresh-water distance, fetch, rocky shore, cliffs or tool stone, and it was never fitted or validated on sites. So no per-covariate expert weights exist to centre priors on. The research-landscape agent adds that BOEM 2025-032, not Braje 2019, is now the current baseline.
  - Dimensions: methods-tooling, archaeology-sites-data-access, research-landscape-ethics-law, review-notes
  - Resolution hint: Use only the sign and rank information from Braje/Snethkamp (outer coast > aquatic > bluffs; estuary highest; low slope), or elicit priors from the collaborators. Re-implement Braje 2019 as one baseline and add the BOEM 2025 model when it can be obtained.

- **Issue:** Guidance on rate of sea-level rise pulls in opposite directions. The subsurface agent and the review score faster rise at drowning as better preservation (Belknap & Kraft). Braje 2019, per the archaeology agent, recommends targeting shorelines from slow-rise periods (Younger Dryas, post-8.2 ka) for longer, repeated occupation, while preferring coasts that were inundated quickly.
  - Dimensions: subsurface-seismic-preservation, archaeology-sites-data-access, review-notes
  - Resolution hint: Keep occupation intensity (habitat/time-on-shore) and preservation (rise rate at drowning) as separate components. Show both per target instead of collapsing them into a single 'rate' factor.

- **Issue:** The NOAA Ocean Exploration project is described differently. The subsurface agent treats SEASCAPES (Jan 2023, R/V Sally Ride) as Phase 3 of grant NA20OAR0110428, says the survey found no tar seeps in the NCI region, and gives Gusick (NHM) as PI and author of the final report. The research-landscape agent calls SEASCAPES a separate follow-up project with unknown phases and funding, says the award number was not seen, gives tar-seep sampling as its primary goal, and cites a snippet pointing to an SDSU-led award.
  - Dimensions: subsurface-seismic-preservation, research-landscape-ethics-law
  - Resolution hint: Read NOAA IR 66950 (final report, DOI 10.25923/60g0-2224) and the 23seascapes pages to settle the award structure, lead institution, seep findings and data archive.

- **Issue:** Details about people disagree. Roslynn King is described as a 'Scripps PhD 2022, CUESI developer' (subsurface) and as an 'SDSU alumna' (research-landscape). The late-2025 cruise is described as reaching sites 'buried up to 400 feet below the surface' (subsurface) and as working at ~400 ft (~120 m) water depth (research-landscape). Braje's move to UO MNCH is dated ~2022 (archaeology, from recollection) and late Aug 2023 (subsurface). Maloney's department and Gusick's title also differ between agents.
  - Dimensions: subsurface-seismic-preservation, research-landscape-ethics-law, archaeology-sites-data-access
  - Resolution hint: Read the SDSU magazine piece and the institutional pages. 400 ft is almost certainly water depth, not burial depth. Use the dated institutional pages for affiliations in the outreach list.

- **Issue:** Details of Gusick et al. 2022 differ between agents. The subsurface agent reports paleosol types Ahoy, Abaft (Psamment) and Riverwash; Box 6 cores (setting in the paper); and an author order with Retallack fourth. The sea-level agent reports a Xeroll (Mollisol) paleosol, places 'Crescent Bay' on Santa Rosa Island, and gives a different author order. The archaeology agent places Crescent Bay between Santa Rosa and Santa Cruz.
  - Dimensions: subsurface-seismic-preservation, sea-level-tectonics-paleogeography, archaeology-sites-data-access
  - Resolution hint: Read the open-access Frontiers full text and fix the author list, core settings and depths below seafloor. This is the key direct evidence for preservation.

- **Issue:** Bibliographic details conflict. Braje 2019 is cited as 'Open Quaternary 5: 13' (sea-level agent) and as '5: 10, article 10' (archaeology agent, from the publisher PDF). Laws et al. is given as Quaternary Research 93:1–22, 2020, DOI 10.1017/qua.2019.34, high confidence (sea-level and subsurface). Bathymetry calls that DOI unconfirmed, archaeology cites 'Laws et al. 2019' and asks which journal, and a research-landscape snippet suggests Maloney may not be an author. Braje 2019's time slices are given as starting at 19 ka (archaeology, full text) and as 20 ka and 10 ka (sea-level, snippets).
  - Dimensions: sea-level-tectonics-paleogeography, archaeology-sites-data-access, bathymetry-elevation-data, research-landscape-ethics-law, subsurface-seismic-preservation
  - Resolution hint: Use the publisher-PDF values for Braje 2019 (5:10; 19 ka maximum). Confirm the Laws metadata via Crossref.

- **Issue:** Details of the CSMP sediment-thickness grid conflict. Bathymetry gives a 50 m grid with high confidence; subsurface says the cell size is reported inconsistently (50 / 20 / 2 m). The merged Point Conception–Hueneme grid has a maximum of 31.95 m (bathymetry), while the Refugio–Hueneme grid it merged into ranges from 0 to 65 m (subsurface).
  - Dimensions: bathymetry-elevation-data, subsurface-seismic-preservation
  - Resolution hint: Read the DS 781 metadata. This matters only for using the mainland grid as an analog, so it is low priority.

- **Issue:** Install prerequisites for the BlueTopo tooling differ. Bathymetry and methods-tooling give noaabathymetry 0.8.3 with GDAL ≥ 3.9 (and Python ≥ 3.10). SE Alaska gives GDAL ≥ 3.4. The spec says to reuse 'the same download tool as the wreck project', which was probably the legacy BlueTopo 0.7.0 package.
  - Dimensions: bathymetry-elevation-data, methods-tooling, southeast-alaska, spec
  - Resolution hint: Standardise on noaabathymetry with GDAL ≥ 3.9 on conda-forge, as methods-tooling P0 does, and note that the legacy package is superseded.

- **Issue:** Several spec statements about Southeast Alaska and Haida Gwaii are corrected or contested. The spec says 'over 300 dated deposits'; Baichtal et al. 2021 used more than 720. The spec says '176 m in ~7,000 years'; the only figure found is ~160 m. The spec's Haida Gwaii '50 m drowned lake with tools' compares with a stone tool on a 53 m delta floodplain (Fedje & Josenhans 2000). The spec implies the Shakan trap has a date; its 11,100 yr age is inferred from the RSL curve, and the trap was found inside a model-guided survey area, so the blind test is partly circular.
  - Dimensions: southeast-alaska, spec
  - Resolution hint: Carry these corrections into the handoff. Design any blind test against the surveyed area and treat it as qualitative.


## Critical gaps

- **Gap:** Nobody has read BOEM OCS Study 2025-032 (Braje et al., June 2025, PC-14-04). Every dimension depends on it. It is the same group's newest predictive model of submerged sites on the northern Channel Islands and the current baseline. It probably holds the authoritative site count (the '102 Paleocoastal sites' snippet), the sea-level curve and uplift rate the group now uses, paleoshoreline depths (22–90 m vs Laws' 28–104 m), core results, and statements on data and GIS availability. Without it, the project's novelty claim, baseline, training-set size and collaboration pitch are all unverified.
  - Research prompt used: Obtain and read in full OCS Study BOEM 2025-032, 'Archaeological and Biological Assessment of Submerged Landforms off the Pacific Coast of California and Oregon, USA' (Braje, T.J., Maloney, J., Davis, L., et al.; Bureau of Ocean Energy Management, Pacific OCS Region, Camarillo, CA; June 2025; ~181 pp.; BOEM study PC-14-04; cooperative agreement M15AC00012). Try these copies: https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf, https://tethys.pnnl.gov/sites/default/files/publications/Braje_et_al_2025.pdf, and govinfo records GOVPUB-I-0a50046c4959304d79ac281519c2ca0f and GOVPUB-I-62dd977b8732a0dad97f1a0cf1803c2d. Report the following for the northern Channel Islands part only: (1) the exact author list from the title page; (2) the predictive-model method in Section 5.1 and related sections, i.e. input variables, weights or fitting method (heuristic additive vs statistical), resolution, time slices, whether state waters inside 3 nmi are included, and any validation statistic; (3) how 'Paleocoastal' is defined, how many known sites were used, their age range, and how many are 14C-dated vs dated by diagnostic artifacts; (4) the sea-level curve and GIA model used, the LGM lowstand value, and the tectonic uplift rate assumed; (5) the depths and ages of the mapped paleoshorelines, and why they might differ from Laws et al. 2020 (28–104 m); (6) core results, including paleosols, 14C dates, ΔR used, and any cultural material; (7) whether GIS layers, chirp SEG-Y, multibeam or core logs were released publicly and where (NCEI, ESPIS appendices, ScienceBase, etc.); (8) how the report handles confidentiality of model outputs and site locations; (9) recommended future survey methods and line spacing. Do not record or reproduce any site coordinates. Cite page numbers.

- **Gap:** The local relative sea-level curve is the backbone of pipeline steps 2 and 6, and it rests only on search snippets that contradict each other. Reeder-Myers 2015 is said to give -80 to -85 m at ~13 ka and a west/east pair of GIA curves. Braje 2019 reports -55 to -65 m near Crescent Bay in the Terminal Pleistocene, and Erlandson 2020 gives -60 ± 5 m at 11.7 ka. The local LGM value of -100 to -110 m is shallower than eustatic, even though intermediate-field GIA is described as deepening the lowstand. Nobody knows whether Reeder-Myers includes tectonic uplift, or which curve each uplift estimate (Laws 0.16 m/ka; Chaytor 1.44 mm/yr) was derived against. The numeric curve values are not in hand, so step 2 cannot be configured.
  - Research prompt used: Read these open-access texts in full: Reeder-Myers, L., Erlandson, J.M., Muhs, D.R., Rick, T.C. 2015, 'Sea level, paleogeography, and archeology on California's Northern Channel Islands', Quaternary Research 83(2):263–272, DOI 10.1016/j.yqres.2015.01.002 (open copy: https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub). Also read Clark, J., Mitrovica, J.X., Alder, J. 2014, J. Archaeol. Sci. 52:12–23, DOI 10.1016/j.jas.2014.07.030 (open copy: https://ir.library.oregonstate.edu/downloads/gq67js78x), and the sea-level methods of Erlandson et al. 2020, PLOS ONE 15(9):e0238866 (PMC7498104). Report: (1) the ice history, Earth model and site locations behind each Reeder-Myers RSL curve, and RSL values (m relative to present MSL) for the western and eastern NCI curves at every 500 or 1,000 years from 20 ka to 8 ka, from tables or carefully read from figures, with uncertainty; (2) whether any tectonic uplift or subsidence correction was applied, and at what rate; (3) the predicted LGM lowstand at the NCI, and how it compares with eustatic values (why it might be shallower than eustatic -120 to -134 m); (4) the timing of island separation and the maximum land area (check the ~2,147 km² figure and ~75% loss); (5) an explanation of the apparent mismatch between -80/-85 m at ~13 ka (Reeder-Myers), -60 ± 5 m at 11.7 ka (Erlandson 2020, Argus/ICE-6G_C) and -55 to -65 m 'Terminal Pleistocene' near Crescent Bay (Braje et al. 2019, Open Quaternary 5:10). Also find, from the abstracts or full texts of Laws et al. 2020 (Quaternary Research, DOI 10.1017/qua.2019.34) and Chaytor et al. 2008 (GSA Bulletin 120:1053–1071, DOI 10.1130/B26316.1), which sea-level curve and LGM level each used to derive its uplift rate (0.16 m/ka and 1.44 ± 0.46 mm/yr respectively). Give a clear statement of which curve plus uplift combinations are internally consistent.


## Other gaps

- No source was found for the 'surveyed ground' polygons that the spec's survey-bias fix needs. No dimension identified where systematic archaeological survey has been done on San Miguel, Santa Rosa and Santa Cruz (NPS ASMIS survey layers, published full-coverage surveys by Rick, Braje, Erlandson and others). Without these, background points cannot be drawn as the spec requires.

- There is no seafloor substrate (rock vs sediment) layer and no offshore geology for the island shelf, because CSMP habitat and geology maps do not exist there. Candidates not yet researched: NCCOS CINMS benthic habitat maps (NCEI 0304093 was built 'for benthic habitat mapping'), CSUMB MPA habitat grids, USGS OFR 2005-1170, CINMS habitat maps. This leaves the 'rocky shores and kelp', 'caves/cliffs' and 'tool stone' factors without inputs.

- Tool-stone sources are unverified. The Cico chert (San Miguel) and Wima chert (Santa Rosa) associations come from recollection, and no mapped outcrop extents or island geologic maps (e.g., Dibblee or Weaver island maps) were identified.

- Several evidence lines in the spec were not researched by any dimension: chance finds (fishing or diver recoveries) on the Santarosae shelf, sedimentary DNA from NCI cores, and ethnohistoric Chumash village locations (e.g., John R. Johnson's village lists) as space-for-time analogs.

- The review asked for space-for-time analog sites (later sites that sat on their contemporaneous shoreline) to address covariate shift. No dimension looked for candidate datasets.

- Kelp-forest extent through the deglaciation (Graham et al. 2003/2010; Kinlan et al. 2005) is unverified, and kelp is a named factor.

- Marine reservoir correction (ΔR) for the Santa Barbara Channel relative to Marine20 (14CHRONO database), and deglacial reservoir ages, were not verified. This affects how sites are assigned to time slices.

- The paleoclimate inputs are open: late-glacial wind and swell climate for fetch weighting, paleo-runoff for Fill–Spill–Merge, and modern spring locations on the islands as fresh-water analogs.

- Island-shelf seep, pockmark and tar-mound inventory: mapped layers exist only for the mainland shelf. On the island shelf, seep features are known only from the NOAA OE report (pockmarks north of Anacapa; possible seeps along the Santa Rosa Island Fault). This affects filtering of artifacts from paleolake detection.

- No published ravinement erosion depth exists for the NCI shelf, so the survival layer's erosion band is a sensitivity guess.

- Several bathymetry data checks remain open: BlueTopo tile coverage and source vintages around each island out to -120 m (needs anonymous S3 access); the vertical datum and CRS of NCCOS 0304093; CUDEM coverage of the islands; quality level, cell size and datum of the 2023-24 3DEP 'LA County and Channel Islands' lidar; and whether VDatum CAsouthn or the 2025 West Coast model returns valid values in island waters.

- NAMSS: which 2D or 3D lines actually cross the island platform at less than 120 m water depth, and whether Junger's 1973 NCI profiles (MF-991) exist as SEG-Y.

- Public availability of island-shelf geophysics and validation vectors is unknown: the Laws paleoshoreline traces; the Hill and Tahiry paleochannels; the 2016, 2021-22, 2023 and 2025 chirp, CSEM and core data (NCEI, MGDS, R2R). The routing validation and the sediment correction both depend on these.

- It is unknown whether the Braje 2019 heat map and the BOEM 2013 ICF 'Submerged Landforms' layer include state waters within 3 nmi of each island. ICF 2013 excludes them, and Braje follows the ICF method. Coverage is needed for a fair baseline comparison.

- The source of the spec's '~20 sites' figure in Gusick et al. 2022 was never checked.

- Data-access procedures are unverified: CHRIS Information Center assignment (CCIC at UCSB vs SCCIC at CSU Fullerton), access agreement and fees; the NPS Channel Islands ASMIS data-sharing route; the p3k14c tDAR true-coordinate request process; and the meaning of LocAccuracy code 0.

- Legal and regulatory citations were all recalled from memory: CPRA §7927.005/7927.000, PRC §6313, current CINMS sections of 15 CFR 922 Subpart G, the 1 nmi park boundary, seabed title around Anacapa under United States v. California (1978), and the status of the CINMS Chumash advisory seat or working group.

- NSF and other funding (2015-2026) for the Santarosae submerged-landscape work was not searched. The funder and data archive for the late-2025 Sally Ride cruise are unknown.

- The 2026 'West of the West' lead claiming earlier than 13 ka occupation is unvetted. If peer-reviewed, it would change the time window.

- Methods gaps the review raised remain unresolved by methods-tooling: how a cell's scores combine across time slices, how the three components are weighted, and how background ages are drawn from the site-age distribution (only partly sketched).

- Southeast Alaska: BlueTopo coverage of the west coast of Prince of Wales Island and Shakan Bay; the factors and validation of Monteleone's model (BAR S2917 / 2013 dissertation); the source of the '176 m' figure; any peer-reviewed publication on the weir; Baichtal 2021 supplementary data; access to AHRS and USFS records; the right Tlingit or Haida consultation partners.

- The 'shipwreck spec' and wreck project that the spec cites for the BlueTopo download tool are not in the repo (the repo has no commits; only docs/original-spec.md exists). Their conventions and tooling are unknown.

- Environment: most primary hosts were blocked in every agent (usgs.gov, pubs.usgs.gov, sciencebase, espis.boem.gov, tethys, frontiersin, oceanexplorer, repository.library.noaa.gov, nps.gov, ohp.parks.ca.gov, law.cornell.edu, ecfr.gov, p3k14c, tDAR, CRAN, GitHub API). The handoff needs a consolidated network allowlist and a note that many 'confirmed' items rest on search snippets.


## Weak claims

- Two dimensions mark Gusick et al. 2022 as confirmed with high confidence: sea-level ('confirmed', high) and research-landscape ('confirmed', high). No agent could open frontiersin.org. The paleosol types, the 40 m contour and the core-location details come from DOAJ and search snippets, and they conflict with the subsurface agent's details.

- Laws et al. 2020 is marked high confidence by the sea-level agent and confirmed/high within the subsurface SDSU-chirp finding. The paper is paywalled and was not read. The DOI, pages and author list are unverified (one snippet questions Maloney's authorship), and the seven shorelines and the 0.16 m/ka rate come from the abstract.

- The sea-level agent marks BOEM 2025-032 as high confidence, but no agent opened the report. Its author list differs across agents (with or without Gill and Ball), and its content is inferred from search snippets.

- The sea-level agent marks Muhs et al. 2014 as confirmed/high, but the volume, pages and DOI are from recollection. Other agents report that Braje 2019 attributes the 0.12–0.20 m/ka rate to Pinter 2003 and Laws, not to Muhs.

- Subsurface 'Factors controlling survival… key references' is marked confirmed/high, but its roughly 11 citations rest on snippets and recollection. Belknap & Kraft 1981 is given as volume 42 or 41 with different page ranges, and the Kraft et al. 1983 chapter title and pages are unverified.

- Subsurface marks the NOAA OE 2021–2023 project (grant number, three-phase structure including SEASCAPES, 'no tar seeps found') as confirmed/high. Neither the NOAA final report PDF nor the oceanexplorer pages were read, and the research-landscape agent contradicts the phase structure.

- Subsurface marks BOEM 2013-0115 as confirmed/high, but the PDF was unreadable. 'Eustatic Fairbanks curve' and 'excludes state waters' come from snippets and layer metadata.

- Subsurface marks USGS TM 2-E4 as confirmed/high, but the full text was not read. The report's own near-surface depth limit is quoted two ways (<100 m and <50 m below seafloor).

- The bathymetry agent states that every page except PyPI was seen only as a search snippet (usgs.gov, pubs.usgs.gov and sciencebase were blocked). Yet the CSMP grid specs, CSMP sediment-thickness coverage, CoNED SoCal TBDEM, USGS NCI multibeam releases, 2010 lidar and UTM split are all marked high. The UTM wording is also off: 120°W runs near the eastern end of Santa Rosa, so most of Santa Rosa (not only 'western Santa Rosa') falls in zone 10.

- BlueTopo is marked high in the bathymetry agent's findings. The tile structure was verified from package source, but the vertical datum (NAVD88, from an InPort snippet) and the 2–16 m nested resolutions (from the secondary ETOPO paper) were not. Tile coverage around the NCI is entirely unverified.

- SE Alaska marks the Shakan Bay discovery history ('side-scan sonar 2010, ROV 2022') as corrected/high. It rests on press summaries (Archaeology magazine, Fox, Yahoo, Juneau Empire) that returned proxy 403, so only snippets were seen, and the NOAA expedition page was unread.

- SE Alaska marks Baichtal et al. 2021 as corrected/high. The author order, volume and pages are unconfirmed, and the '>720 deposits' figure comes from a snippet.

- Archaeology marks the tectonic-uplift finding as high. It rests on a single sentence in Braje 2019, and its description of Chaytor 2008 ('LGM shoreline ~90 m') does not match the sea-level agent's account of that paper.

- Subsurface marks Braje et al. 2022 (World Archaeology) as confirmed/high inside the SDSU finding, but the paper is paywalled, only the abstract was seen, and the author list 'varies by source'.

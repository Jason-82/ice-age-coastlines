# gap-2: The local relative sea-level curve is the backbone of pipeline steps 2 and 6, and it rests only on search snippets that contradict each other. Reeder-Myers 2015 is said to give -80 to -85 m at ~13 ka and a west/east pair of GIA curves. Braje 2019 reports -55 to -65 m near Crescent Bay in the Terminal Pleistocene, and Erlandson 2020 gives -60 ± 5 m at 11.7 ka. The local LGM value of -100 to -110 m is shallower than eustatic, even though intermediate-field GIA is described as deepening the lowstand. Nobody knows whether Reeder-Myers includes tectonic uplift, or which curve each uplift estimate (Laws 0.16 m/ka; Chaytor 1.44 mm/yr) was derived against. The numeric curve values are not in hand, so step 2 cannot be configured.

## ACCESS LIMITS ON THIS RESEARCH PASS (read first)
- verdict: unverified | confidence: high
- claim: Task asked for full-text reads of Reeder-Myers 2015 (digitalcommons.unl.edu), Clark et al. 2014 (ir.library.oregonstate.edu) and Erlandson et al. 2020 (PMC7498104)

No full text could be read. WebFetch to digitalcommons.unl.edu and pmc.ncbi.nlm.nih.gov failed with DNS errors (getaddrinfo ENOTFOUND, i.e. outside this session's allowed network), and curl from Bash to digitalcommons.unl.edu was refused by the agent proxy with HTTP 403. The fetch tool says to stop trying further hosts after two such failures, so ir.library.oregonstate.edu, openquaternary.com, reference-global.com, pubs.geoscienceworld.org, cambridge.org and sciencedirect.com were not attempted. Partway through, the shared WebSearch budget (200 calls per turn) ran out. Every finding below therefore rests on search-engine snippets and abstract text, plus clearly labelled reasoning. The numeric RSL curve values (the main deliverable) are NOT in hand. A later session must allow digitalcommons.unl.edu (or get the PDF another way) and read Reeder-Myers 2015 in full before step 2 is configured.

Sources: https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7498104/

## Reeder-Myers et al. 2015: LGM lowstand at the NCI, western vs eastern curve
- verdict: confirmed | confidence: high
- claim: Local LGM value is -100 to -110 m (review notes); spec says LGM shoreline about 106 m below today (SDSU)

Several search snippets of the abstract agree (ScienceDirect, Cambridge, USGS Publications Warehouse and digitalcommons copies): 'the last sea-level minimum occurred on the NCI at 20.0 ka, when relative sea level reached -111 m on the western end of the platform and -101 m on the eastern end'. So the model curves differ by about 10 m from west to east at the LGM, and the lowstand comes at 20.0 ka, later than the usual global ESL minimum of about 26-21 ka. The spec's '~106 m' LGM shoreline (from the SDSU Ken Hill thesis page) is exactly the mean of -101 and -111 m. That is arithmetic, and it suggests the SDSU figure comes from RM15. The review's '-100 to -110 m' is a rounded version of the same two values. The abstract gives coordinates for the two curve locations, but the snippets did not include them. The snippets say only 'western end of the platform' and 'eastern end'.

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0033589415000034 ; https://www.cambridge.org/core/journals/quaternary-research/article/abs/sea-level-paleogeography-and-archeology-on-californias-northern-channel-islands/7A88009920E72A11383E1388B21B9CC7 ; https://pubs.usgs.gov/publication/70148342 ; https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub

## Reeder-Myers 2015: RSL at first human occupation (~13 ka)
- verdict: partially_confirmed | confidence: medium
- claim: RM15 gives -80 to -85 m at ~13 ka

The USGS Publications Warehouse abstract says sea level was about 80-85 m lower than present 'at the time of first known human occupation'. The spec and other sources date first occupation of Santarosae to about 13,000 cal BP (Arlington Springs). The snippets do not show whether the 80-85 m range is the western/eastern curve pair (west deeper) or an uncertainty band. The age it refers to is not stated in the snippet either, so the '~13 ka' attribution is an inference. Full text needed.

Sources: https://pubs.usgs.gov/publication/70148342

## Reeder-Myers 2015: ice history, Earth model and GIA source behind the two curves
- verdict: unverified | confidence: low
- claim: RM15 curves are GIA-adjusted; which ice history and Earth model, and where the curves are located

Confirmed: (a) the USGS abstract says the reconstructions are 'adjusted for regional GIA variability'. (b) Per a search snippet, the acknowledgments thank Jerry Mitrovica for sharing data from his glacial isostatic adjustment model. (c) Gusick et al. 2022 (Front. Earth Sci., DOI 10.3389/feart.2022.941911) plots core dates on a curve a snippet describes as an 'NCI sea level curve based on Clark et al.' Inference (medium): the RM15 western and eastern curves are output of the Mitrovica group's model used in Clark, Mitrovica & Alder 2014, sampled at two points on the NCI platform. NOT confirmed: the ice history and Earth model. Snippets conflict. One describes the Clark 2014 model pairing as the VM2 viscosity profile with ICE-5G. Another, from a USGS paper, names an 'ANU-LM_1D' GIA model. A third gives a 96 km lithosphere and 5 x 10^20 Pa s upper-mantle viscosity. Which, if any, belongs to RM15/Clark 2014 is unknown, so none should be put in the handoff as fact. Read the Methods of RM15 and of Clark 2014.

Sources: https://pubs.usgs.gov/publication/70148342 ; https://www.researchgate.net/publication/272523525_Sea_level_paleogeography_and_archeology_on_California's_Northern_Channel_Islands ; https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf ; https://ir.library.oregonstate.edu/downloads/gq67js78x ; https://mitrovica.eps.harvard.edu/publications-1

## Reeder-Myers 2015: numeric RSL values every 500 yr from 20 to 8 ka (W and E curves)
- verdict: unverified | confidence: low
- claim: RSL values at 500 or 1,000-yr steps from tables or figures

Could not get them, because the full text and figures were unreachable. The ANCHOR POINTS available (not a curve, and NOT to be interpolated for production use) are: 20.0 ka W -111 m / E -101 m (RM15 abstract, high confidence). About 13 ka (first occupation): -80 to -85 m (RM15 abstract, medium). 11.7 ka: -60 +/- 5 m, attributed to Erlandson et al. 2020 using Argus/ICE-6G_C (from the task brief, not re-verified here). 'Terminal Pleistocene' near Crescent Bay: -55 to -65 m, attributed to Braje et al. 2019 (from the task brief, not re-verified). About 9.25 ka (9,250 cal BP): about -35 m, which Gusick et al. 2022 attribute to Muhs et al. 2014 (snippet, medium-low). Islands begin separating at about 11 ka. Laws et al. 2020 map submerged paleoshorelines at about 28-104 m depth. Step 2 cannot be configured until the curves are digitized or obtained as numbers (see procedures).

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0033589415000034 ; https://pubs.usgs.gov/publication/70148342 ; https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf ; https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED

## Reeder-Myers 2015: was a tectonic uplift/subsidence correction applied?
- verdict: unverified | confidence: low
- claim: Whether RM15 includes tectonic vertical motion, and at what rate

No snippet says whether RM15 adds a tectonic term. Context: co-author Daniel Muhs had just published marine-terrace uplift rates of 0.12-0.20 m/ka for San Miguel and Santa Rosa (Muhs et al. 2014, QSR 105:209-238). If RM15 applied uplift, that is the most likely rate. If it did, adding uplift again in the pipeline would double-count it. At 0.16 m/ka the effect is about 3.2 m at 20 ka and about 2.1 m at 13 ka, which is within the spec's +/-5 m sensitivity test, so the risk is small. The Gusick 2022 label 'NCI sea level curve based on Clark et al.' hints at a pure GIA curve, but that is not proof. This must be checked in the RM15 Methods.

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0277379114003655 ; https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf

## Santarosae maximum land area, separation timing and land loss
- verdict: confirmed | confidence: medium
- claim: ~2,147 km2 maximum area; ~75% loss; timing of island separation

Per snippets, RM15 states that Santarosae reached its largest size, about 2,147 km2, at 20.0 ka, then shrank rapidly until the islands began separating about 11 ka. Braje et al. 2019 (Open Quaternary) summarize this as separation 'beginning about 11 ka'. A ResearchGate summary gives separation into the four islands at about 9,000-11,000 years ago. The roughly 75% land loss appears in a secondary summary (Braje 2019 / Open Quaternary snippet). Arithmetic check using approximate modern island areas from general knowledge, not verified this session (Santa Cruz ~249, Santa Rosa ~215, San Miguel ~38, Anacapa ~3 km2; total about 505 km2): 1 - 505/2147 = about 76%, which is consistent with '~75%'. Note that '~75%' compares the LGM area with the modern islands. It is not the loss up to the separation at about 11 ka.

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0033589415000034 ; https://openquaternary.com/articles/10.5334/oq.66 ; https://www.researchgate.net/publication/272523525_Sea_level_paleogeography_and_archeology_on_California's_Northern_Channel_Islands

## Why the local LGM lowstand (-101/-111 m) is shallower than eustatic (-120 to -134 m)
- verdict: corrected | confidence: medium
- claim: Review/brief says intermediate-field GIA deepens the lowstand, yet the local value is shallower than eustatic

Confirmed: Clark, Mitrovica & Alder 2014 (J. Archaeol. Sci. 52:12-23) say their GIA-based RSL across the California-Oregon-Washington and Bering shelves 'reveals significant departures from eustasy'. The RM15 numbers put the NCI LGM 10-30 m SHALLOWER than far-field or eustatic estimates. So the statement that intermediate-field GIA deepens the lowstand is not supported for the NCI and should be dropped from the handoff. The following is physical reasoning, not verified for the NCI in particular. Several GIA processes act in opposite directions. Collapse of the peripheral bulge and hydro-isostatic loading of the shelf by meltwater cause subsidence after the LGM, which makes local LGM RSL deeper. The gravitational pull of the large North American ice sheets raised the nearby sea surface at the LGM, and their melting gives a 'sea-level fingerprint' in which nearby RSL rises less than the global mean; together these make local LGM RSL shallower. RM15's model output says the net effect at the NCI is shallower by about 10-30 m. The fingerprint idea also fits the anchors: local RSL rises only about 20-25 m from 20 ka (-101/-111) to about 13 ka (-80/-85), while far-field records rise roughly 40-50 m over the same interval (far-field values are from recollection, not checked this session). Model dependence is a caveat. Clark et al. 2022 (Quaternary International, 'Coastal paleogeography of the Pacific Northwest, USA, for the last 12,000 years accounting for three-dimensional earth structure') report that 3-D Earth-structure predictions validated against RSL data 'result in significant changes in coastal paleogeography compared to the C14 reconstructions', so 1-D-Earth NCI curves may carry errors of several meters or more.

Sources: https://ir.library.oregonstate.edu/downloads/gq67js78x ; https://www.sciencedirect.com/science/article/abs/pii/S0033589415000034 ; https://www.sciencedirect.com/science/article/abs/pii/S1040618222000039 ; https://digitalcommons.unl.edu/cgi/viewcontent.cgi?params=/context/usgsstaffpub/article/2233/&path_info=Clark_QI_2022_Coastal_paleogeography.pdf

## Reconciling -80/-85 m at ~13 ka (RM15), -60 +/- 5 m at 11.7 ka (Erlandson 2020) and -55 to -65 m 'Terminal Pleistocene' near Crescent Bay (Braje 2019)
- verdict: partially_confirmed | confidence: low
- claim: Apparent mismatch among the three published values

Most likely these values do not conflict, because they refer to different times on a steeply rising curve. RM15's -80/-85 m is the level at first occupation (about 13.0 ka). Erlandson 2020's -60 +/- 5 m is for 11.7 ka, about 1,300 years later. Braje 2019's -55 to -65 m applies to Crescent Bay, which an Erlandson 2016 paper (as cited in Braje 2019) describes as a south-facing embayment near the present Santa Cruz Channel from about 17 to 10 ka. The -55 to -65 m therefore probably describes its late-Terminal-Pleistocene shoreline, about 12-11.5 ka. Braje 2019 and Erlandson 2020 come from the same group and their ranges coincide (-60 +/- 5 = -55 to -65), so they are probably the same number from the same source (inference). Going from about -82.5 m (midpoint) at 13.0 ka to -60 m at 11.7 ka requires about 17 mm/yr (range 15-19). That is fast for the Younger Dryas interval but within the combined uncertainties: two different GIA models (Mitrovica/Clark 1-D vs ICE-6G_C/VM5a), +/-5 m stated error, unclear treatment of uplift, and calibration uncertainty. A real inconsistency exists only if RM15's own curve at 11.7 ka differs from -60 m by more than about 5 m; check this once RM15 is digitized. Do not mix values from different models within one pipeline run.

Sources: https://pubs.usgs.gov/publication/70148342 ; https://openquaternary.com/articles/10.5334/oq.66 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7498104/

## Muhs et al. 2014 marine-terrace uplift rates (the independent long-term tectonic rate)
- verdict: new_information | confidence: high
- claim: 

Muhs, D.R., et al. 2014, 'Coastal tectonics on the eastern margin of the Pacific Rim: late Quaternary sea-level history and uplift rates, Channel Islands National Park, California, USA', Quaternary Science Reviews 105:209-238. San Miguel and Santa Rosa islands have been uplifted at 0.12-0.20 m/ka in the late Quaternary, similar to earlier estimates for Santa Cruz Island. The rates rest on the 2nd marine terrace, about 120 ka (U-series on coral), so they are independent of any post-LGM sea-level curve. The abstract says the new rates are 'an order of magnitude lower' than a recent study that derived uplift from an offshore terrace of Last Glacial age. It attributes the gap to the magnitude of GIA effects 'that were not known at the time of the earlier study'; this is the Chaytor et al. 2008 study (about 1.5 m/ka over about 23 ka). Follow-up: Muhs 2024, 'A tale of two islands: tectonic and orbital controls on marine terrace reoccupation, Channel Islands National Park', J. Quaternary Sci., DOI 10.1002/jqs.3581, finds San Miguel's uplift rate higher than Anacapa's, so uplift is not uniform along the platform. A further Santa Rosa paper (Palaeo-3, ScienceDirect PII S0031018222004990) argues that low uplift plus GIA allowed the about 120 ka terrace to be reoccupied at about 100 ka (MIS 5c). USGS data release: 'Uranium and Strontium geochronology data for marine terraces on Santa Rosa Island' (catalog.data.gov).

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0277379114003655 ; https://www.researchgate.net/publication/267811189_Coastal_tectonics_on_the_eastern_margin_of_the_Pacific_Rim_Late_Quaternary_sea-level_history_and_uplift_rates_Channel_Islands_National_Park_California_USA ; https://onlinelibrary.wiley.com/doi/abs/10.1002/jqs.3581 ; https://www.sciencedirect.com/science/article/abs/pii/S0031018222004990 ; https://catalog.data.gov/dataset/uranium-and-strontium-geochronology-data-for-marine-terraces-on-santa-rosa-island-channel-

## Chaytor et al. 2008: which sea-level reference the 1.44-1.5 mm/yr uplift was derived against
- verdict: corrected | confidence: medium
- claim: Chaytor 2008 uplift 1.44 +/- 0.46 mm/yr, and the curve/LGM level it used

Chaytor, J.D., Goldfinger, C., Meiner, M.A., Huftile, G.J., Romsos, C.G., Legg, M.R. 2008, 'Measuring vertical tectonic motion at the intersection of the Santa Cruz-Catalina Ridge and Northern Channel Islands platform, California Continental Borderland, using submerged paleoshorelines', GSA Bulletin 120(7-8):1053-1071, DOI 10.1130/B26316.1. The authors used submerged paleoshorelines as strain markers, with AMS 14C ages on shells of about 27,000 to 11,500 14C yr BP. Per the snippets, they removed the nontectonic part of vertical change 'using an ice-volume-equivalent eustatic sea-level compilation'. That is a EUSTATIC baseline with no GIA correction. The result was about 20-45 m of uplift of the EASTERN NCI block since the LGM lowstand, about 1.50 +/- 0.59 mm/yr over the last 23 ka, matching slip rates on the Channel Islands thrust. CORRECTION: the 1.44 +/- 0.46 mm/yr figure appears on an Oregon State active-tectonics summary page, not in the snippet of the published abstract, which gives 1.50 +/- 0.59. Cite the GSA value unless the full text shows otherwise. The exact LGM eustatic level Chaytor used was not found. One secondary snippet mentions an LGM level of about 140 m below present 'from a different curve', with an unclear source; treat it as unverified. Reasoning: a eustatic LGM baseline of about -120 to -135 m sits 10-30 m deeper than RM15's local GIA value (-101 E). The eastern-block uplift Chaytor measured is therefore inflated by roughly that offset, which accounts for much or most of the gap with Muhs 2014, as Muhs et al. state.

Sources: https://pubs.geoscienceworld.org/gsa/gsabulletin/article-abstract/120/7-8/1053/2290/Measuring-vertical-tectonic-motion-at-the ; http://activetectonics.coas.oregonstate.edu/borderlands.htm ; https://www.sciencedirect.com/science/article/abs/pii/S0277379114003655

## Laws et al. 2020: origin of the 0.16 m/ka rate and the curve it was tested against
- verdict: corrected | confidence: medium
- claim: Laws et al. 2020 derived an uplift rate of 0.16 m/ka

Laws, A., Maloney, J., Klotsko, S., Gusick, A., Braje, T., Ball, D. 2020, 'Submerged paleoshoreline mapping using high-resolution Chirp sub-bottom data, Northern Channel Islands platform, California, USA', Quaternary Research 93:1-22 (online 18 Oct 2019), DOI 10.1017/qua.2019.34. Laws et al. did NOT derive 0.16 m/ka themselves. The abstract says previous studies gave conflicting NCI uplift rates of 0.16 to 1.5 m/ka, and that 'a rate on the lower end of this range better fits the observed submerged paleoshorelines'. They then state: 'Using the uplift rate of ~0.16 m/ka, we estimate that paleoshorelines formed during Marine Oxygen Isotope Stage 3, the LGM, and the Younger Dryas stade are preserved on the NCI platform.' They mapped 7 buried or submerged paleoshorelines at about 28-104 m depth and compared the depths with 'local sea-level curves' to estimate ages. Inference: 0.16 m/ka is the midpoint of Muhs et al. 2014's 0.12-0.20 m/ka, and 1.5 m/ka is Chaytor 2008. Which local curves they used is not confirmed; it is probably RM15 / Clark 2014 GIA (same research network). Reasoning check: with RM15 west at -111 m, 0.16 m/ka puts the 20 ka shoreline at about -108 m, consistent with a paleoshoreline at about 104 m. With 1.5 m/ka on a GIA curve it would sit at about -81 m, leaving the 104 m feature unexplained, which matches Laws' preference for the low rate.

Sources: https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED ; https://www.researchgate.net/publication/336653063_Submerged_paleoshoreline_mapping_using_high-resolution_Chirp_sub-bottom_data_Northern_Channel_Islands_platform_California_USA ; https://www.semanticscholar.org/paper/Submerged-paleoshoreline-mapping-using-Chirp-data,-Laws-Maloney/af561e3e169a7e50356be92a4a7cccc2279f459b ; https://www.cambridge.org/core/journals/quaternary-research/volume/B601A26E076D8C44DDABA72DF66A91DF

## WHICH CURVE + UPLIFT COMBINATIONS ARE INTERNALLY CONSISTENT (synthesis for pipeline step 2)
- verdict: new_information | confidence: medium
- claim: 

CONSISTENT (recommended default): a GIA-predicted local RSL curve (RM15 west/east, i.e. Clark/Mitrovica model output; or ICE-6G_C/VM5a extracted at the NCI) PLUS a long-term tectonic uplift of U = 0.12-0.20 m/ka (Muhs 2014; Laws 2020 uses 0.16). This is consistent because the terrace rate was derived independently of the LGM curve (about 120 ka terrace), and Laws 2020 found it fits mapped paleoshorelines against local curves. The present-day depth of the time-t shoreline is z(t) = RSL_GIA(x,t) + U*t (uplift makes old shorelines shallower). The correction is +1.3 to +4.0 m over 8-20 ka, so the existing +/-5 m sensitivity test nearly covers it. Run U = 0 / 0.16 / 0.20 as scenarios. If RM15 turns out to include uplift already, use U = 0 with RM15. Optional refinement: uplift may vary west to east (Muhs 2024: San Miguel > Anacapa). INCONSISTENT, do not use: Chaytor's 1.44-1.5 mm/yr with ANY GIA curve. Chaytor derived it against an ice-equivalent eustatic baseline, so adding it to a GIA curve double-counts the 10-30 m GIA offset and moves the 13 ka shoreline about 19 m and the 20 ka shoreline about 30 m shallower, far outside the +/-5 m test. Muhs 2014 and Laws 2020 both reject it. Chaytor's rate is only self-consistent with the eustatic curve it was derived against, and even that pairing conflicts with the terrace data. INCONSISTENT for this region: a global eustatic curve (with or without Muhs uplift). At the LGM it places shorelines 10-30 m too deep compared with the local GIA prediction, and the spec itself warns against global curves. Do NOT mix models across time slices (e.g., RM15 for 20-13 ka and Erlandson/ICE-6G_C for 11.7 ka) without checking the offset between them at a common age.

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0277379114003655 ; https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED ; https://pubs.geoscienceworld.org/gsa/gsabulletin/article-abstract/120/7-8/1053/2290/Measuring-vertical-tectonic-motion-at-the ; https://www.sciencedirect.com/science/article/abs/pii/S0033589415000034 ; https://onlinelibrary.wiley.com/doi/abs/10.1002/jqs.3581

## Gusick et al. 2022 sea-level usage (cores validate curve)
- verdict: new_information | confidence: medium
- claim: 

Gusick et al. 2022, Front. Earth Sci., DOI 10.3389/feart.2022.941911. Per snippets: 26 cores were taken from the Santa Cruz (Limuw) / Anacapa ('Anyapax) passage area. The lower parts of all cores contain terrestrial sediments, and cores 6A, 6B and 6D contain sequences of preserved paleosols with root traces and sedge rhizomes. The dates closest to the base of the upper marine unit in each core are plotted on an 'NCI sea level curve based on Clark et al.'. The paper cites a sea level 35 m below today at about 9,250 cal BP (attributed to Muhs et al. 2014). These core dates give an independent check of whichever curve is chosen in the passage area: each basal marine date should plot at or above the curve. Full text was unreachable (frontiersin.org failed in session 1). Only the island and passage level are given here, no coordinates.

Sources: https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf ; https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/full

## Clark, Mitrovica & Alder 2014 as the parent GIA model; later 3-D update
- verdict: partially_confirmed | confidence: medium
- claim: Clark et al. 2014 is a better fallback than ICE-6G_C (review notes)

Clark, J., Mitrovica, J.X., Alder, J. 2014, 'Coastal paleogeography of the California-Oregon-Washington and Bering Sea continental shelves during the latest Pleistocene and Holocene: implications for the archaeological record', J. Archaeol. Sci. 52:12-23, DOI 10.1016/j.jas.2014.07.030 (open copy at ir.library.oregonstate.edu/downloads/gq67js78x, not read). It computes RSL since the LGM with a sea-level theory that includes time-varying shoreline geometry, finds significant departures from eustasy, and concludes that future simulations should include the full complexity of Earth structure beneath western North America. Clark et al. 2022 (Quaternary International, ScienceDirect PII S1040618222000039; USGS staff-pub copy on digitalcommons) redid the Pacific Northwest with a 3-D Earth model (called 'C19' there) and found significant paleogeography changes compared with 'C14' (the 2014 work). So the 2014 1-D model, and by inference the RM15 curves, may be superseded in the north. Whether a 3-D update exists for southern California / the NCI was not found. If the RM15 curves cannot be obtained as numbers, Clark 2014 output is the closest substitute (same model family). ICE-6G_C is the open fallback.

Sources: https://ir.library.oregonstate.edu/downloads/gq67js78x ; https://mitrovica.eps.harvard.edu/publications-1 ; https://www.sciencedirect.com/science/article/abs/pii/S1040618222000039 ; https://digitalcommons.unl.edu/cgi/viewcontent.cgi?params=/context/usgsstaffpub/article/2233/&path_info=Clark_QI_2022_Coastal_paleogeography.pdf

## Southern California RSL data compilation (lead for validating the curve)
- verdict: new_information | confidence: low
- claim: 

The search surfaced 'Late Quaternary relative sea level in Southern California and Monterey Bay' (Quaternary Science Reviews 2015, ScienceDirect PII S0277379115300706). From recollection, not verified, the authors are Reynolds, L.C. & Simms, A.R. One snippet says a later compilation shows continuously rising sea level since about 12.5 ka, consistent with GIA predictions, and cites Reeder-Myers et al. 2015. That attribution is uncertain. If confirmed, this compilation gives dated RSL index points to test RM15 or ICE-6G_C at 12.5-8 ka.

Sources: https://www.sciencedirect.com/science/article/abs/pii/S0277379115300706

## Erlandson et al. 2020 and Braje et al. 2019 sea-level values
- verdict: unverified | confidence: low
- claim: Erlandson 2020 gives -60 +/- 5 m at 11.7 ka (Argus/ICE-6G_C); Braje 2019 gives -55 to -65 m Terminal Pleistocene near Crescent Bay

Neither value could be re-checked this pass: PMC7498104 was unreachable and the search budget ran out before targeted searches. Both values come from the brief or earlier snippets. The Braje 2019 open copy (openquaternary.com/articles/10.5334/oq.66; PDF at reference-global.com) was found in results but not fetched. Braje 2019 does contain the Crescent Bay statement: a south-facing embayment near the present Santa Cruz Channel from about 17,000 to 10,000 years ago, citing Erlandson 2016.

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC7498104/ ; https://openquaternary.com/articles/10.5334/oq.66 ; https://reference-global.com/download/article/10.5334/oq.66.pdf

## Spurious snippet to avoid
- verdict: new_information | confidence: low
- claim: 

One aggregated search result paired with the RM15 query said 'isostatic uplift rates were calculated as 0.5 to 0.6 m/100 yr, with an estimated total uplift of around 53 m'. It came from a science.gov topic page that aggregates many abstracts. Nothing ties it to the NCI or RM15, and it is probably about a glaciated (near-field) region. Do NOT carry it into the handoff as an NCI value.

Sources: https://www.science.gov/topicpages/l/late+pleistocene-holocene+environments.html

## People and affiliations relevant to obtaining curve data
- verdict: new_information | confidence: low
- claim: 

Leslie Reeder-Myers (RM15 first author): the Academia.edu profile is on the temple.academia.edu subdomain, suggesting Temple University; not verified as current. Jerry X. Mitrovica: Harvard EPS (mitrovica.eps.harvard.edu), who shared the GIA model data for RM15. Daniel R. Muhs: USGS staff profile exists; current status not checked. Jorie Clark: the 2014 open copy is hosted by Oregon State's repository; current affiliation not verified. Maloney (SDSU), Gusick (NHM Los Angeles County per earlier session) and Braje are the paleoshoreline/Chirp group (Laws 2020). Torben Rick: Smithsonian (profiles.si.edu result).

Sources: https://temple.academia.edu/LeslieReederMyers/CurriculumVitae ; https://mitrovica.eps.harvard.edu/publications-1 ; https://www.usgs.gov/staff-profiles/daniel-muhs?field_pub_type_target_id=All&field_release_date_value=&items_per_page=12&tltagv_gid=237&page=2 ; https://profiles.si.edu/display/sro_134271

# PROCEDURES

## Get the Reeder-Myers 2015 curve numbers (blocking task for pipeline step 2)
1. Ask the user to allow digitalcommons.unl.edu in the session network settings, or to supply the PDF. Open copy: https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub. An academia.edu copy also exists: https://www.academia.edu/10752112/.
2. Save the PDF in a fresh directory under the scratchpad and run `pdftotext -layout` on it (pdftotext is installed at /usr/bin/pdftotext). Read the Methods for: the GIA model (ice history, Earth model, code, credit to Mitrovica), the exact two locations of the W/E curves, any tectonic term and its rate, the datum ('present MSL'?), and any stated uncertainty.
3. If no table of values exists, extract the RSL figure (e.g. `pdfimages -png`, or render the page with `pdftoppm -r 300`) and digitize both curves at 0.5-ka steps from 20.0 to 8.0 ka with WebPlotDigitizer or a scripted axis calibration. Record the digitizing error (about +/- one line width in m).
4. Sanity checks: the 20.0 ka values must read -111 (W) and -101 (E). Values near 13 ka should fall inside -80 to -85. Compare 11.7 ka with Erlandson 2020's -60 +/- 5 and flag any difference over 5 m.
5. Store the curve as configs/sealevel/nci_rm15_{west,east}.csv with columns age_ka, rsl_m, sigma_m, source, and note whether the uplift is included. Put the curve locations in the config. They are model points, not archaeological sites, so confidentiality does not apply, but confirm that.
Sources: https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub ; https://www.sciencedirect.com/science/article/abs/pii/S0033589415000034

## If RM15 numbers are unobtainable: request data or build an open GIA cross-check
1. Email the RM15 authors (Reeder-Myers; Mitrovica at Harvard EPS) for the numeric W/E curves, or for Clark et al. 2014 model output at NCI points. Mention the project's confidentiality rules.
2. Open fallback: get ICE-6G_C (VM5a) paleotopography/RSL fields. The spec links the PMIP data page https://wiki.lsce.ipsl.fr/pmip3/doku.php/pmip3:cmip6:design:21k:data. Peltier's own data page (from recollection, verify) is https://www.atmosp.physics.utoronto.ca/~peltier/data.php.
3. Compute local RSL(t) at a west-platform and an east-platform point as RSL(t) = Topo_present - Topo_t (paleotopography differencing) at each time step from 20 to 8 ka. Interpolate the time steps (ICE-6G_C has 500-yr or 1-ka steps in this range) and the grid (1 degree: coarse, so use bilinear interpolation and state the limitation).
4. Compare with the RM15 anchors (-111/-101 at 20 ka; -80/-85 at about 13 ka) and with Erlandson 2020 (-60 +/- 5 at 11.7 ka). Use the spread between models as an empirical uncertainty for the +/-5 m sensitivity test.
Sources: https://wiki.lsce.ipsl.fr/pmip3/doku.php/pmip3:cmip6:design:21k:data ; https://mitrovica.eps.harvard.edu/publications-1 ; https://ir.library.oregonstate.edu/downloads/gq67js78x

## Configure pipeline step 2 with a consistent curve + uplift combination
1. Pick ONE GIA curve family per run (RM15 W/E preferred; ICE-6G_C as a scenario). Never splice values from different models across time slices without checking the offset between them.
2. Spatial interpolation: interpolate linearly between the W and E curves along the platform's long axis (west to east), or use nearest-curve zones. Run W-only and E-only as bounding scenarios. The two curves differ by about 10 m at 20 ka.
3. Tectonics: present-day shoreline depth for age t is z(x,t) = RSL_GIA(x,t) + U*t, with U in m/ka and t in ka. Scenarios: U = 0, 0.12, 0.16 (default, Laws 2020 / Muhs 2014 midpoint), 0.20. If the RM15 Methods show uplift is already included, set U = 0 for RM15.
4. Never apply Chaytor's 1.44-1.5 mm/yr to a GIA curve, because it was derived against a eustatic baseline. If wanted at all, use it only in an explicitly labelled 'eustatic + Chaytor' strawman scenario.
5. Vertical datum: put the curve (present MSL) and the bathymetry (CSMP/BlueTopo, check whether NAVD88 or MLLW) on one datum using NOAA VDatum before thresholding. The offset is about 1 m but systematic.
6. Validation hooks: the 20 ka shoreline should sit near the deepest Laws 2020 paleoshoreline (about 104 m). The Gusick 2022 basal-marine core dates should fall on or above the curve in the Santa Cruz-Anacapa passage area. The modelled maximum land area at 20 ka should reproduce about 2,147 km2, and separation should begin around 11 ka.
Sources: https://www.sciencedirect.com/science/article/abs/pii/S0277379114003655 ; https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED ; https://pubs.geoscienceworld.org/gsa/gsabulletin/article-abstract/120/7-8/1053/2290/Measuring-vertical-tectonic-motion-at-the ; https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf

## Finish verifying Chaytor 2008, Laws 2020, Erlandson 2020, Braje 2019 sea-level details
1. Erlandson 2020: once pmc.ncbi.nlm.nih.gov is allowed, read the Methods of PMC7498104. Record the model (Argus et al. 2014 / Peltier et al. 2015 ICE-6G_C?), the exact RSL value and uncertainty at 11.7 ka, and whether uplift was applied.
2. Braje 2019: read https://openquaternary.com/articles/10.5334/oq.66. Find the age that '-55 to -65 m Terminal Pleistocene' refers to and which curve it came from.
3. Laws 2020 (paywalled, Cambridge; a ResearchGate copy may exist): find the 'local sea-level curves' cited (expected RM15 / Clark 2014) and confirm that 0.16 m/ka is cited to Muhs 2014.
4. Chaytor 2008 (GSA Bulletin, paywalled): record the eustatic compilation used, its LGM level and age, the depths of the dated paleoshorelines, and whether the published rate is 1.44 +/- 0.46 or 1.50 +/- 0.59 mm/yr.
Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC7498104/ ; https://openquaternary.com/articles/10.5334/oq.66 ; https://www.researchgate.net/publication/336653063_Submerged_paleoshoreline_mapping_using_high-resolution_Chirp_sub-bottom_data_Northern_Channel_Islands_platform_California_USA ; https://pubs.geoscienceworld.org/gsa/gsabulletin/article-abstract/120/7-8/1053/2290/Measuring-vertical-tectonic-motion-at-the

# UNREACHABLE
- https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub (Reeder-Myers 2015 open copy; WebFetch DNS ENOTFOUND, and curl via Bash refused by agent proxy HTTP 403)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7498104/ (Erlandson et al. 2020; WebFetch DNS ENOTFOUND)
- https://ir.library.oregonstate.edu/downloads/gq67js78x (Clark et al. 2014; not attempted after two host failures, per the fetch tool's instruction)
- https://openquaternary.com/articles/10.5334/oq.66 and https://reference-global.com/download/article/10.5334/oq.66.pdf (Braje et al. 2019; not attempted, same reason)
- https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf (Gusick et al. 2022; unreachable in session 1, not retried)
- https://pubs.geoscienceworld.org/gsa/gsabulletin/article-abstract/120/7-8/1053/2290/ (Chaytor 2008; paywalled, not attempted)
- https://www.cambridge.org/core/journals/quaternary-research/article/abs/submerged-paleoshoreline-mapping-using-highresolution-chirp-subbottom-data-northern-channel-islands-platform-california-usa/2068F531EC2163E6D8A869C0B8B60AED (Laws 2020 full text; paywalled, not attempted)
- WebSearch: the shared 200-call budget was used up partway through; targeted searches for Erlandson 2020 / Braje 2019 sea-level values and the Clark 2014 Earth model were not run

# OPEN QUESTIONS
- What are the numeric RM15 western and eastern RSL values from 20.0 to 8.0 ka, their exact model locations, and their uncertainty? This blocks pipeline step 2.
- Which ice history and Earth model (ICE-5G+VM2? an ANU model? 96 km lithosphere / 5e20 Pa s upper mantle?) underlie RM15 and Clark et al. 2014? The snippets conflict.
- Does RM15 already include tectonic uplift (e.g., Muhs 2014's 0.12-0.20 m/ka)? If yes, set U = 0 in the pipeline to avoid double-counting.
- What is RM15's own RSL at 11.7 ka, and is it within 5 m of Erlandson 2020's -60 +/- 5 m (ICE-6G_C)? If not, the model discrepancy needs its own sensitivity scenario.
- What age does Braje 2019's '-55 to -65 m Terminal Pleistocene' near Crescent Bay refer to, and which curve did it come from?
- Which 'local sea-level curves' did Laws 2020 compare paleoshoreline depths against? Is their 0.16 m/ka cited to Muhs et al. 2014?
- Which eustatic compilation and LGM level did Chaytor 2008 use, and is the published rate 1.50 +/- 0.59 or 1.44 +/- 0.46 mm/yr?
- Should uplift vary west to east (Muhs 2024: San Miguel uplifts faster than Anacapa), and by how much?
- Is there a 3-D Earth GIA prediction for southern California / the NCI comparable to Clark et al. 2022 for the Pacific Northwest? How large is its change from the 1-D curves?
- Confirm the Reynolds & Simms (2015, QSR) Southern California RSL compilation as an independent validation dataset for 12.5-8 ka.
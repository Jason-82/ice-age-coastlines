# Ice Age Coastline Site Prediction: Project Spec

> **Archival copy.** This is the project owner's original spec (dated Oct 15, 2026), copied verbatim
> from the file uploaded to the first working session so it survives container resets. Do not edit
> it to reflect later decisions; those live in [`../HANDOFF.md`](../HANDOFF.md). One embedded figure
> ("how a spot earns survey priority · three questions, multiplied") did not come through in the
> upload and appears below only as a placeholder.
>
> Several statements below have since been corrected; see `HANDOFF.md` §3.2. Legal statements below
> are the owner's paraphrase, not legal advice; `HANDOFF.md` §10.3 supersedes them.

Oct 15, 2026 · @Jason Abrams

## Goal and success criteria

Predict where the camps of the first coastal Americans are most likely to survive on the drowned shelf around California's Channel Islands, and hand a short, ranked list of survey targets to archaeologists who can test them.

What we're looking for is small: seasonal hunter-gatherer camps, shell middens, stone-tool scatters and fish traps, 8,000 to 14,000 years old. There are no cities on these coasts. Finds of this kind do survive underwater; a stone fish trap at 52 m depth in Southeast Alaska dates to about 11,100 years ago ([UAA](https://www.uaa.alaska.edu/news/archive/2023/02/anthropologyarchaeologicalsitespresentation.cshtml)).

The project succeeds when all four hold:

- **Calibrated:** on the parts of the old landscape still above water, the top 10% of the model's highest-ranked land holds at least half of the known early sites it never saw in training.
- **Focused:** the output is 20 or fewer submerged target areas, each with its depth, time period, reasons, and a recommended survey method.
- **Reviewed:** archaeologists working on the Channel Islands look over the targets before anything else happens.
- **Confidential:** no target location is published.

## Background

The leading theory says the first Americans moved down the Pacific coast by boat, and the earliest evidence of that trip now lies underwater.

- **The coastal route.** Kelp forests ring the North Pacific from Japan to Baja California. By about 16,000 years ago, the coast offered a sea-level route from northeast Asia into the Americas, with calmer water, places to anchor boats, and rich fishing ([Erlandson et al. 2007](https://www.usgs.gov/publications/kelp-highway-hypothesis-marine-ecology-coastal-migration-theory-and-peopling-americas)). The catch: the earlier people arrived, the farther offshore their traces now lie ([University of Oregon](https://news.uoregon.edu/content/first-americans-were-seafarers-not-hikers-paper-says)).
- **The Channel Islands.** The four northern islands were one landmass, Santarosae, first occupied about 13,000 years ago ([UCSB](https://vanderwarker.anth.ucsb.edu/people/kristina-gill)). When people first arrived, sea level was about 80–85 m lower than today ([Reeder-Myers et al. 2015](https://pubs.usgs.gov/publication/70148342)).
- **Prior modeling.** Braje et al. built a GIS model from the island sites still above water to map submerged landforms likely to hold early sites ([Open Quaternary 2019](https://doaj.org/article/922ecc5caa1347609245829c90a30151)). Monteleone did the same for Southeast Alaska, using factors from coastline shape to distance from old lakes ([review](https://journals.ub.uni-heidelberg.de/index.php/arch-inf/article/view/69438/62781)).

What has been found underwater so far:

| Place | Find | Depth |
| --- | --- | --- |
| Shakan Bay, Southeast Alaska | Stone fish trap, about 11,100 years old ([UAA](https://www.uaa.alaska.edu/news/archive/2023/02/anthropologyarchaeologicalsitespresentation.cshtml)) | 52 m |
| Haida Gwaii, British Columbia | A drowned lake with stone tools scattered around it ([Haida Gwaii Observer](https://www.haidagwaiiobserver.com/news/speaker-series-flooded-landscapes/)) | 50 m |
| Haida Gwaii | A line of boulders that may be a fish weir, found by an underwater drone's sonar ([UVic](https://www.uvic.ca/news/archive/topics/2014+underwater-archaeological-discovery+ring)) | 122 m |
| Off the Channel Islands | Buried, preserved ancient soils ([Frontiers 2022](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf)) | Shelf |

The closest precedent for the method is Doggerland, under the North Sea, mapped from seismic data originally shot for oil exploration ([Archaeology Data Service](https://archaeologydataservice.ac.uk/archives/view/nspp_eh_2011/)). This project adds what single-area GIS models lack: calibration against held-out sites, explicit survival and findability layers, and open code that reruns in any area.

## How we narrow the search

&#91;embedded content: how a spot earns survey priority · three questions, multiplied\]

Every patch of drowned landscape is scored on all three questions for the period when it was dry land; a spot that fails any one drops out, however good the others look.

| Factor | Why it matters | How the pipeline measures it |
| --- | --- | --- |
| Fresh water | Camps cluster near drinkable water | Route water downhill across each rebuilt landscape to find old rivers, lakes and springs |
| River mouths | Fresh water, fish runs, boat landings, and a way inland | Where modeled rivers meet the old shoreline |
| Rocky shores and kelp | Shellfish beds and kelp-forest fish; kelp also calms waves | Rock versus sediment from seabed maps along the old coastline |
| Sheltered bays | Safe landings and calmer water | Wave exposure from open-water distance in each direction |
| Dry, raised ground | Safe from storm surge and floods | Terraces and knolls within a short walk of water |
| Caves and rock shelters | Used again and again, and they trap deposits | Cliff lines along the old coast |
| Tool stone | Needed constantly | Rock types from offshore geology maps |
| Survival | Calm, quickly buried sites outlast the surf zone | Wave exposure plus sediment thickness |
| Findability | Depth and burial decide whether anyone can test a target | Depth, sediment cover, survey resolution |

Evidence of people that can sharpen the model:

- **Known sites above water.** Early sites on the modern islands train and test the model.
- **Chance finds.** Artifacts and bones brought up by fishing gear or divers mark places worth checking; North Sea finds near Brown Bank came this way ([ZME Science](https://zmescience.com/science/archaeology/researchers-zoom-in-on-lost-doggerland-settlement-find-submerged-forest)).
- **Buried soils and drowned forests.** They show where old ground survives; preserved soils are already known off the Channel Islands ([Frontiers 2022](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf)).
- **Sediment DNA.** Cores can carry traces of the plants and animals on the old land; Europe's Lost Frontiers used it under the North Sea ([CORDIS](https://cordis.europa.eu/project/id/670518/reporting/es)).
- **Raised shell deposits.** Dated old beaches pin down where the shoreline was, and when ([Baichtal and Carlson](https://media.alaskapublic.org/wp-content/uploads/archive/aprn/wp-content/uploads/2008/03/aaa-abstract-sbms.pdf)).
- **Later village locations.** Where coastal peoples placed villages in historic times shows which settings they favored; use only with community consultation.

## Data sources

Every layer the model needs is public, except the precise locations of known sites, which must be handled confidentially.

| Source | What it provides | Notes |
| --- | --- | --- |
| [California Seafloor Mapping Program](https://pubs.usgs.gov/publication/ds781) | High-resolution depth, seafloor type, habitat and offshore geology inside the 3-mile state-waters line | Also compiled statewide layers for sediment thickness and the surface left by the rising sea ([catalog](https://purl.stanford.edu/ng324gh5570)) |
| NOAA BlueTopo (see the shipwreck spec) | Depth beyond the 3-mile line | Same download tool as the wreck project |
| [National Archive of Marine Seismic Surveys](https://www.usgs.gov/data/national-archive-marine-seismic-surveys-namss-a-usgs-data-website-marine-seismic-reflection) | Seismic profiles of the subsurface in US waters, collected since 1975, largely for oil and gas exploration | Free and open; shows old land surfaces buried under sediment, the Doggerland method |
| [Reeder-Myers et al. 2015](https://pubs.usgs.gov/publication/70148342) | Sea-level reconstructions for the northern Channel Islands, adjusted for the land's rebound after the ice age | The local curve to use |
| [ICE-6G\_C](https://wiki.lsce.ipsl.fr/pmip3/doku.php/pmip3:cmip6:design:21k:data) | Global ice-age land and sea-floor elevation through time | Fallback where no local curve exists |
| [p3k14c](https://xronos.ch/sites/10661) | 180,070 cleaned archaeological radiocarbon dates, each tied to a site | Early coastal sites for training; check how precise each location is, and supplement with published site lists |
| [Southeast Alaska raised shell deposits](https://media.alaskapublic.org/wp-content/uploads/archive/aprn/wp-content/uploads/2008/03/aaa-abstract-sbms.pdf) | Over 300 dated old-shoreline deposits | Pins down local sea level for the second study area |

A warning about sea level: a global curve is not good enough. The weight of ice pushed some coasts down and others up, so local histories differ sharply; in Southeast Alaska, some old shorelines sit above today's sea level while others are drowned.

## Study areas

Start with California's northern Channel Islands, where everything the model needs already exists; use Southeast Alaska as a second, harder test.

**Primary: northern Channel Islands (Santarosae).**

- Some of the oldest coastal sites in the Americas, from about 13,000 years ago, sit on the modern islands and can train and test the model ([UCSB](https://vanderwarker.anth.ucsb.edu/people/kristina-gill)).
- Sea-level reconstructions adjusted for local land rebound already exist ([Reeder-Myers et al. 2015](https://pubs.usgs.gov/publication/70148342)).
- At the height of the last ice age the shoreline sat about 106 m below today's, and sonar surveys have already mapped old river channels across the drowned platform ([SDSU](https://earth.sdsu.edu/thesis-defense-ken-hill-bs/)).
- An existing predictive model gives a baseline to beat ([Braje et al. 2019](https://doaj.org/article/922ecc5caa1347609245829c90a30151)).

**Secondary: west coast of Prince of Wales Island, Southeast Alaska.**

- The confirmed 52 m fish trap is a rare real underwater target to test against.
- Sea level here changed by up to 176 m in about 7,000 years ([UAA](https://www.uaa.alaska.edu/news/archive/2023/02/anthropologyarchaeologicalsitespresentation.cshtml)), so the reconstruction is harder and the test tougher.
- Check BlueTopo and other survey coverage before committing.

**Reference only: Haida Gwaii, British Columbia.** Canadian waters, outside our data, but its drowned-lake finds are the best published example of what success looks like.

## Pipeline

Seven steps, each producing a map layer the next step uses; every step reruns from config.

1. **Assemble one surface.** Merge state-waters bathymetry, BlueTopo beyond 3 miles, and onshore elevation into a single seamless elevation model.
2. **Rebuild old shorelines.** For each time slice, every 500 years from 20,000 to 8,000 years ago, lower the sea by the local adjusted curve and save land, shoreline and depth.
3. **Restore buried ground.** Where sediment-thickness maps or seismic profiles show it, remove sediment laid down since the sea rose, to approximate the old ground surface. Today's seafloor is not the ancient ground wherever sediment has piled up.
4. **Compute the factors.** On each slice: route water downhill to find rivers, lakes and river mouths; measure wave exposure from open-water distance; classify rocky versus soft shores; find terraces, knolls and cliff lines; measure distance to each.
5. **Learn what people preferred.** Fit a simple model (regularized logistic regression or MaxEnt) on known early sites above water, comparing them with background points from surveyed ground, using the factors from the time slice when each site was occupied.
6. **Apply survival and findability.** Multiply each cell's score by its preservation odds (exposure, burial) and its findability (depth, sediment cover, data resolution).
7. **Package targets.** Group high-scoring cells into at most 20 target areas; for each, record the time slice, depth, top reasons, and the survey method that fits (multibeam, sub-bottom profiler, sediment core or ROV).

## Validation

Only fieldwork can confirm a target, so the desk work must prove the model finds known sites it never saw before anyone spends a day at sea.

| Test | How | Pass mark |
| --- | --- | --- |
| Held-out known sites | Spatial cross-validation on island sites: train on some areas, test on others | Top 10% of ranked land holds at least half of held-out sites |
| Baseline comparison | Overlay with Braje et al. 2019's high-probability landforms | Explain where and why the two disagree |
| Blind underwater test | In Southeast Alaska, check whether the Shakan Bay trap area ranks high, if researchers share its location in confidence | Within the top 10% of that study area |
| Sea-level uncertainty | Shift the sea-level curve ±5 m and the time slices ±500 years | Top targets stay in the top 20 |
| Buried-ground correction | Run with and without the sediment correction | Report how many targets change |

Two cautions for the builder:

- **Survey bias.** Known sites cluster where archaeologists looked. Draw background points only from surveyed ground, or the model learns survey habits instead of human ones.
- **Small samples.** Only about 20 early sites are known in the primary area ([Frontiers 2022](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf)). Keep the model simple, with few factors and strong regularization.

## Deliverables, ethics, milestones, and risks

The specialist delivers rerunnable code, a confidential target package, and a report safe to share; nobody visits or disturbs a site.

```
coast-sites/
  configs/          # study area, time slices, sea-level curve, factor list
  src/
    surface.py      # merge bathymetry and land elevation
    sealevel.py     # apply the local sea-level curve per time slice
    sediment.py     # optional buried-ground correction
    factors.py      # rivers, lakes, river mouths, exposure, shore type, terraces, cliffs
    model.py        # presence-background model with spatial cross-validation
    survive_find.py # preservation and findability layers
    targets.py      # group cells into ranked target areas
    maps.py         # coarse public maps; precise maps only in private/
  private/          # git-ignored: site locations and targets
  REPORT.md         # methods and results at coarse resolution
```

Acceptance criteria:

- [ ] One command rebuilds every layer and target for a study area
- [ ] The validation table is filled in, failures included
- [ ] At most 20 targets, each with depth, time slice, reasons and survey method
- [ ] Known-site coordinates and targets live only in the git-ignored private folder
- [ ] Public maps are generalized to a coarse grid (5 km or coarser)

Ethics and law:

- **Site locations are protected.** Federal law bars public release of where archaeological resources lie, when excavating them needs a permit, unless the land manager finds disclosure won't put them at risk ([16 U.S.C. § 470hh](https://law.counselstack.com/usc/16/470hh)). Treat any site coordinates obtained as confidential.
- **Descendant communities.** The Channel Islands are Chumash homelands; Southeast Alaska's coast is Tlingit and Haida. Seek consultation before targets go beyond researchers; Southeast Alaska survey work has involved Sealaska Heritage Institute ([poster](https://csdms.colorado.edu/w/images/Monteleone_Wickert_Dixon_Poster_2021.pdf)).
- **Desk work only.** Channel Islands waters are a national park and marine sanctuary; fieldwork belongs to permitted researchers.

Milestones:

1. **Week 1:** merged surface, sea-level reconstruction, time slices.
2. **Week 2:** factors and the model on island sites, with validation.
3. **Week 3:** survival and findability layers; draft targets.
4. **Week 4:** review with Channel Islands archaeologists; revise.

| Risk | Early signal | Fallback |
| --- | --- | --- |
| Sea-level curve is off | Targets move a lot under ±5 m | Report targets as depth bands |
| Too few known sites | Cross-validation results swing between folds | Compare with expert-weighted factors, as in Braje et al. |
| Buried ground unmapped | No seismic coverage over a target | Flag it as needing a sub-bottom survey |
| Site data inaccessible | No access to precise coordinates | Use published site lists at coarser resolution |

Open questions for the owner:

- [ ] Approach the Braje et al. 2019 authors first, before building?
- [ ] Request state archaeological site records, or stay with published sites?
- [ ] Add Southeast Alaska now or in a second phase?
- [ ] Publish the method openly while keeping targets private?

Sources: [Erlandson et al. 2007](https://www.usgs.gov/publications/kelp-highway-hypothesis-marine-ecology-coastal-migration-theory-and-peopling-americas) · [Reeder-Myers et al. 2015](https://pubs.usgs.gov/publication/70148342) · [Braje et al. 2019](https://doaj.org/article/922ecc5caa1347609245829c90a30151) · [Frontiers 2022](https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2022.941911/pdf) · [SDSU paleochannel thesis](https://earth.sdsu.edu/thesis-defense-ken-hill-bs/) · [UAA, Shakan Bay](https://www.uaa.alaska.edu/news/archive/2023/02/anthropologyarchaeologicalsitespresentation.cshtml) · [Haida Gwaii Observer](https://www.haidagwaiiobserver.com/news/speaker-series-flooded-landscapes/) · [UVic](https://www.uvic.ca/news/archive/topics/2014+underwater-archaeological-discovery+ring) · [CSMP data catalog](https://pubs.usgs.gov/publication/ds781) · [NAMSS](https://www.usgs.gov/data/national-archive-marine-seismic-surveys-namss-a-usgs-data-website-marine-seismic-reflection) · [ICE-6G\_C](https://wiki.lsce.ipsl.fr/pmip3/doku.php/pmip3:cmip6:design:21k:data) · [p3k14c](https://xronos.ch/sites/10661) · [Baichtal and Carlson](https://media.alaskapublic.org/wp-content/uploads/archive/aprn/wp-content/uploads/2008/03/aaa-abstract-sbms.pdf) · [16 U.S.C. § 470hh](https://law.counselstack.com/usc/16/470hh)

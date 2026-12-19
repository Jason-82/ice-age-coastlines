# Ice Age Coastlines: Project Handoff

**Project:** predict where early coastal hunter-gatherer camps (8,000–14,000 cal BP) are most likely to survive on the drowned shelf of California's northern Channel Islands. Southeast Alaska is a possible second area.
**Owner:** Jason Abrams (GitHub `Jason-82`).
**Status as of 2026-12-19:** desk research and planning, plus the first data audit. **No pipeline code and no outreach yet.** Experiment E1's BlueTopo part is done: [`docs/data-audit/bluetopo-coverage.md`](docs/data-audit/bluetopo-coverage.md), produced by [`scripts/bluetopo_audit.py`](scripts/bluetopo_audit.py). Everything is pushed to branch `claude/eager-meitner-lmdnws`.
**Repository:** `Jason-82/ice-age-coastlines`. **This repository is PUBLIC.** Read §10 before committing anything.

This document is written so a new agent or person can take over without the earlier chat history. It covers what the project is, what has been done, what we learned (with how sure we are), the procedures to follow, the experiments still to run, and the decisions still open. Where this document and the original spec disagree, **this document wins**. The spec is kept unedited as a record.

---

## Contents

0. [Read this first](#0-read-this-first)
1. [Project summary](#1-project-summary)
2. [History: what has been done](#2-history-what-has-been-done)
3. [Key findings](#3-key-findings)
4. [Knowledge base](#4-knowledge-base)
5. [Data catalog and access](#5-data-catalog-and-access)
6. [Procedures: the revised pipeline](#6-procedures-the-revised-pipeline)
7. [Validation plan (revised)](#7-validation-plan-revised)
8. [Future experiments](#8-future-experiments)
9. [Decisions and open questions](#9-decisions-and-open-questions)
10. [Confidentiality, ethics and law: hard rules](#10-confidentiality-ethics-and-law-hard-rules)
11. [Risks](#11-risks)
12. [Revised milestones](#12-revised-milestones)
13. [Environment and tooling notes for agents](#13-environment-and-tooling-notes-for-agents)
14. [Glossary](#14-glossary)
15. [References](#15-references)
16. [File map and changelog](#16-file-map-and-changelog)

**Confidence tags used throughout:**

- **[V] Verified.** Read in a primary source (full text, official metadata, or package source code) or computed here.
- **[P] Partly verified.** Seen in abstracts or search snippets, often several that agree, but the full text was not read.
- **[U] Unverified.** From memory or from one weak snippet. Check it before relying on it.

Most web pages could not be opened from the session sandbox (§13). Many facts are therefore [P], not [V].

---

## 0. Read this first

### 0.1 What the project is, in one paragraph

About 13,000 years ago, people lived on Santarosae. That was a single large island made of today's San Miguel, Santa Rosa, Santa Cruz and Anacapa islands, when sea level was 80+ m lower. About 70–75% of that land is now underwater. The plan is a rerunnable desk pipeline. The seven steps below use the spec's numbering, which §6 also uses:

1. Assemble one elevation surface from bathymetry and onshore lidar.
2. Rebuild old shorelines with a local sea-level curve.
3. Restore buried ground, only where sub-bottom data exist.
4. Compute factors where people likely camped (fresh water, river mouths, shelter, rocky shore, raised ground).
5. Learn people's preferences from known early sites still above water.
6. Discount each cell by how likely a site is to have survived drowning (survival) and by how testable it is today (findability).
7. Package **20 or fewer ranked, confidential target areas**. Hold them for review by archaeologists and descendant communities before anyone acts on them.

### 0.2 Five things the next agent must know

1. **A research group already does this work on this shelf, and their newest model has not been read yet.** Braje, Maloney, Gusick, Erlandson and co-authors (SDSU, NHM Los Angeles County, U. Oregon, BOEM) published:
   - a heuristic GIS model in 2019 [V];
   - chirp-mapped buried paleoshorelines (2020) [P];
   - preserved seafloor soils (2022) [P];
   - BOEM OCS Study 2025-032 in June 2025 [P]. This is their final report, with a revised predictive model for the northern Channel Islands. **Nobody has read it, because the hosts were blocked.**

   They also had seagoing surveys in 2021, 2022, 2023 and late 2025. They hold the site records, the sub-bottom data and the tribal partnership. **Working with them is the go/no-go decision. Read BOEM 2025-032 first.** (§3.1, §4.4)
2. **Public site data cannot train the model.** p3k14c's public file moves every US site to its county centroid [P: checked by web search in session 1; p3k14c.org was unreachable in session 2]. True coordinates require professional standing and data agreements. The training set therefore has to come through collaborators. The spec's "about 20 early sites" is wrong for its own 8–14 ka window. Published counts are **"nearly 100"** [V, Braje 2019] or **102** [P, BOEM 2025-032] Paleocoastal sites (about 13,000–8,000 cal BP). They are tightly clustered, and many are dated only by artifact style. (§4.3)
3. **Testing on land does not validate the underwater targets.** When early sites on today's islands were occupied, they often sat km inland. One site sat possibly 5–8 km from the shore of its day [V, Braje 2019]. The settings we most want to rank (the shoreline itself, river mouths, estuaries) have no training examples. Flag extrapolation explicitly. (§3.1)
4. **The data available differs from what the spec assumed.**
   - The California Seafloor Mapping Program (CSMP) has **no** published map set around the islands [P].
   - There is **no public sediment-thickness or "transgressive surface" layer** for the island shelf [P].
   - Industry 2D seismic in NAMSS was found "in most cases" unsuitable for near-surface work [P, USGS TM 2-E4, an Alabama pilot]. The island shelf's thin post-glacial cover (meters to tens of meters) falls in that unresolved zone [reasoning].
   - The usable public bathymetry is NOAA BlueTopo, the NCCOS merged sanctuary bathymetry and the USGS CoNED 1 m topobathy model. Onshore, use the 2010 and 2023–24 lidar. (§5)
   - **BlueTopo audit result** [V, computed 2026-12-19 and independently recomputed]. Of the 1,833 km² of island-platform seafloor between 0 and −120 m, about 93% is multibeam from 2000 or later. Detail varies with depth:
     - 0 to −80 m is almost all contiguous 4 m data;
     - at −80 to −120 m, the LGM and earliest-occupation shoreline depths, only 5% is contiguous 4 m. The rest is modern data on a coarser grid, probably 8–16 m [P].

     The remainder is 4.6% interpolated 1933–37 soundings (northern shelf edge and north of Anacapa, −80 to −120 m) and 2.6% filler in a nearshore fringe. *[interpretation]* BlueTopo is a sound base surface. (§5.1, [`docs/data-audit/bluetopo-coverage.md`](docs/data-audit/bluetopo-coverage.md))
5. **Sea level: there is a consistent recipe, but the numbers are not in hand yet.** Use a local glacio-isostatic (GIA) curve plus low tectonic uplift.
   - **Provisional curve:** Reeder-Myers et al. 2015, a west/east pair reading −111 m west and −101 m east at 20.0 ka [P]. Braje 2019 used Clark 2014 directly, and BOEM 2025-032 compares several curves with local data. If BOEM's adopted curve supersedes Reeder-Myers, use it.
   - **Uplift:** 0.12–0.20 m/ka [V via Braje 2019; P via Muhs 2014].
   - **Do not** add Chaytor et al. 2008's ~1.5 m/ka uplift to a GIA curve. Per abstract snippets it was derived against a eustatic baseline [P; confirm in E0], and its study site is at the SE platform corner, so the rate may be local.
   - The curve values (0.5 ka steps, §6.2) have not been digitized, which blocks pipeline step 2. (§4.2)

### 0.3 Immediate next actions, in order

| # | Action | Needs | Section |
|---|---|---|---|
| 1 | Get network access to the blocked hosts (§13.3), or have the owner place the key PDFs in the durable private store (§9.1 item 7). Never commit PDFs to this repo | Owner | §13 |
| 2 | Read **BOEM OCS Study 2025-032** in full and fill in the open items in §9.3 | #1 | §8 E0 |
| 3 | Read Reeder-Myers 2015, Gusick 2022 and Laws 2020; digitize the sea-level curves | #1 | §8 E3 |
| 4 | Owner decides on outreach to the Braje/Maloney/Gusick group; draft the pitch (§9.1) | Owner | §9 |
| 5 | Run the no-collaboration experiments: finish E1 (NCCOS, lidar, NAMSS; BlueTopo part **done**), then E2–E5, E6 as a visual reproduction only, E7 as public island-level counts only | BlueTopo and NOAA lidar S3 are reachable now; NCEI, USGS and OpenTopography need network access; a pip virtualenv covers the raster work, and conda is needed only for `noaabathymetry`/`osgeo` (§13.1) | §8 |
| 6 | Only after collaborators agree: E6 cross-validation, E8 and later (site coordinates, surveyed-ground polygons, model fitting, targets) | Collaboration | §8 |

### 0.4 Decisions waiting on the owner

See §9.1 for the full list with recommendations. Short version:

- Approach the existing research group first: **yes, recommended.**
- Site records versus published sites: **site records, through collaborators.**
- Southeast Alaska now or later: **phase 2.**
- Publish the method: **yes, but keep fitted parameters private.**
- New: **make this repo private?** It is public today.
- New: **network allowlist** for the agent sandbox.
- New: **a durable private store** for confidential files. Git-ignored `private/` does not survive a container reset.
- New: **confirm the map-rule scope.** Fine-resolution maps of public source data only are allowed (§9.1 item 8).

---

## 1. Project summary

### 1.1 Goal

Predict where the camps of the first coastal Americans are most likely to survive on the drowned shelf around California's northern Channel Islands. Hand a short, ranked list of survey targets to archaeologists who can test them. Fieldwork is out of scope: **desk work only**.

Target site types are small. They include seasonal camps, shell middens, stone-tool scatters and fish traps, 8,000–14,000 years old.

### 1.2 Success criteria (from the spec) and recommended amendments

| Spec criterion | Spec wording | Recommended amendment |
|---|---|---|
| **Calibrated** | On land still above water, the top 10% of model-ranked land holds ≥ half of held-out known early sites | Measure the top 10% **of surveyed land in held-out folds**. Pool predictions across folds. Count site *clusters*, not sites. Report a 95% CI and the chance baseline. The pass mark equals a Kvamme gain of 0.80. Say plainly that this checks inland settlement preference only, not underwater targets (§3.1, §7) |
| **Focused** | ≤ 20 submerged target areas, each with depth, time period, reasons and survey method | Keep. Also give each target its three component scores (habitat, survival, findability), its extrapolation flag (MESS/AOA) and its sub-bottom data status |
| **Reviewed** | Channel Islands archaeologists review the targets before anything else happens | Keep. Add tribal review (Santa Ynez Band of Chumash Indians and others, §10.4) **before** targets leave the team |
| **Confidential** | No target location is published | Keep, and extend: fitted model parameters and private configs are also confidential, because together with public bathymetry they reproduce the targets (§3.4). Public maps use a ≥5 km grid |

### 1.3 Study areas

- **Primary:** the northern Channel Islands (paleo-Santarosae), out to about the −120 m contour.
- **Secondary (recommended for phase 2):** the west coast of Prince of Wales Island, Southeast Alaska, including Shakan Bay.
- **Reference only:** Haida Gwaii, British Columbia.

---

## 2. History: what has been done

### 2.1 Session 1 (2026-10-15): spec review

- The owner shared the spec. It is now archived verbatim at [`docs/original-spec.md`](docs/original-spec.md).
- I delivered a review. Its notes are at [`docs/research/session-1-review-notes.md`](docs/research/session-1-review-notes.md).
- Verified at the time:
  - p3k14c's public US coordinates are moved to county centroids.
  - Gusick et al. 2022 is the "Frontiers 2022" paper.
  - NAMSS is mostly 1970s–80s 2D data.
  - Clark, Mitrovica & Alder 2014 exists.
- Main messages: three potential project-killers (collaboration and data, public site data, land-versus-sea extrapolation); method fixes; a confidentiality gap; recommendations on the four open questions.

### 2.2 Session 2 (2026-12-19): research pass and this handoff

- The container had been reset. The uploaded spec was lost, so it was restored into the repo from the conversation.
- A multi-agent research workflow ran:
  - seven dimensions: bathymetry and elevation; subsurface and preservation; sea level and tectonics; archaeology and data access; research landscape, ethics and law; methods and tooling; Southeast Alaska;
  - a completeness critic;
  - two gap follow-ups (BOEM 2025-032; the sea-level curve).
- Output was about 460,000 characters, stored at [`docs/research/2026-12-19/`](docs/research/2026-12-19/). It was audited for, and stripped of, archaeological-site detail finer than island level. **Those files hold hundreds of source URLs and detailed procedures; consult them for anything this summary compresses.** Where they disagree with this document, this document wins; known errata are listed in that folder's `README.md`.
- An adversarial review of this document (a cold-start usability check, a fact-check against the notes and a confidentiality audit) was run, and its fixes were applied before the first commit.
- Braje et al. 2019 was read **in full** from the publisher PDF (CC-BY): `https://storage.googleapis.com/jnl-up-j-oq-files/journals/1/articles/66/submission/proof/66-1-1199-1-10-20191022.pdf`. Facts tagged [V] with "Braje 2019" come from that read.
- Python package APIs were checked from PyPI metadata and wheel source code. That host was reachable.

### 2.3 Not done yet

- No pipeline code or committed environment file. The only code so far is the E1 audit script, run from a throwaway virtualenv.
- BOEM 2025-032, Reeder-Myers 2015, Gusick 2022 (full text), Laws 2020 (full text), Clark 2014 (full text) and the NOAA OE final report have **not** been read.
- ~~No BlueTopo tile-coverage check.~~ Done in session 3 (§2.4).
- No contact with any researcher, agency or tribe.
- The "shipwreck spec" the original spec mentions (as the source of a shared BlueTopo download tool) is **not** in this repo and has not been seen.

### 2.4 Session 3 (2026-12-19, later): BlueTopo coverage audit (E1, part)

- Ran [`scripts/bluetopo_audit.py`](scripts/bluetopo_audit.py) on the newest tile scheme (`BlueTopo_Tile_Scheme_20261218_152446`): 143 delivered tiles, 1.87 GB, SHA-256 checked.
- Results: [`docs/data-audit/bluetopo-coverage.md`](docs/data-audit/bluetopo-coverage.md), `summary.json` and two maps.
- Headline [V]: about 93% of the 0 to −120 m island-platform seafloor (1,833 km²) is 2000+ multibeam. Below −80 m it is mostly on a coarser native grid (8–16 m [P]); only 5% of that band has contiguous 4 m data.
- Weak spots [V]:
  - a nearshore fringe;
  - 1933–37 interpolated soundings on the northern shelf edge (north of Santa Rosa and Santa Cruz) and north of Anacapa;
  - pixel-scale interleaving of coarse-grid node pixels and upsampled cells below −80 m.
- Side result [V]: land plus seafloor above a uniform −106 m MSL comes to 2,145 km², against RM15's reported maximum of ~2,147 km² [P]. With 0.16 m/ka uplift the effective level is about −102.8 m, giving about 2,079 km².
- Environment finding [V]: the rasterio and pyogrio wheels bundle GDAL, so a plain `pip` virtualenv suffices for this work. Conda is needed only for the `osgeo` bindings (e.g. `noaabathymetry`).
- Verification. An independent agent wrote separate code and recomputed the class areas at native resolution and on a 20 m grid. That check caught a resampling bias in the first version, about 13 km² moved from full-res to upsampled in the deep band, and the script now counts natively. A second agent reviewed every number and claim. Both ran before the commit.

### 2.5 Limits of the research so far

- The sandbox proxy blocked most primary hosts (§13.3).
- A shared web-search budget (200 calls per turn across all agents) ran out partway through, so several dimensions fell back on recollection. Those items are tagged [U].
- Treat [P] and [U] items as leads, not facts.

---

## 3. Key findings

### 3.1 The three potential project-killers (updated with evidence)

**(1) Others already do this work, and their newest model is unread.**

- The lineage of the existing model [V, from Braje 2019 and BOEM records]:
  - Snethkamp et al. 1990 (MMS weights);
  - ICF International et al. 2013 (BOEM OCS Study 2013-0115, Pacific OCS heuristic model);
  - Braje et al. 2019 (Open Quaternary 5:10, the island application);
  - BOEM OCS Study 2025-032 (June 2025; the final report of BOEM study PC-14-04, cooperative agreement M15AC00012) [P].
- The 2025 report's list of figures includes "GIS predictive model of archaeological site potential offshore San Miguel / Santa Rosa / Santa Cruz Island" and "Generated LGM stream network" [P].
- Fieldwork by the same network:
  - about 190 km of chirp sub-bottom data plus four 1 km² boxes surveyed at 25 m line spacing (Braje 2019) [V];
  - 26 vibracores (Gusick 2022) [P];
  - NOAA Ocean Exploration award NA20OAR0110428 (Sept 2020–Aug 2023; 2021–22 chirp plus controlled-source electromagnetics). Whether the January 2023 SEASCAPES ROV cruise belongs to this award is disputed between sources [P];
  - a Thanksgiving-week cruise on R/V Sally Ride, probably November 2025 (year inferred), with Santa Ynez Chumash partners [P].
- **What this project still adds** (true against the 2019 model [V]; unknown against 2025):
  - a model **fitted** to sites, not heuristic;
  - **held-out calibration** with honest uncertainty;
  - explicit **survival** (time of drowning) and **findability** layers;
  - **open, rerunnable code**.
- The 2019 model reports **no validation statistic** [V]. One snippet says BOEM 2025-032 used the Oregon coast as "the baseline for model testing" [P]. Check in E0 whether the 2025 report validated its model.
- **Decision:** read BOEM 2025-032 before building anything, and pitch the project as a complement to their programme (§9.1).

**(2) Public site data is unusable for training.**

- p3k14c (Bird et al. 2022) public file: US and Canadian coordinates are moved to the county or administrative centroid. The `LocAccuracy` field: 1 = county (US), 2 = within 500 m, 3 = exact. True coordinates come through tDAR, for archaeological professionals only [P: web search in session 1; re-read the p3k14c download page and codebook in E0].
- All Santa Barbara County island sites collapse to one point. Factors work at 10–500 m scales.
- The spec's fallback ("published site lists at coarser resolution") **does not work** for fitting.
- Site records (CHRIS, NPS) require professional standing and data-use agreements (§5.4), so the realistic route is through collaborators.

**(3) Calibration on land does not validate offshore targets (covariate shift).**

- Braje 2019 [V] says CA-SRI-997/H "may have been situated as much as 5 to 8 km from shoreline". It adds that sites near today's shoreline "may have been … inland sites prior to marine transgression, which can present different patterns of settlement and resource use."
- Braje 2019 [V] also warns that buried paleoshorelines make distance-to-shore estimates from modern bathymetry unreliable.
- Consequence: the training covariates seldom include "distance to contemporaneous shore ≈ 0", river mouths or estuary margins. Any model ranks those submerged settings by extrapolation.
- Required response:
  - a **MESS/AOA extrapolation mask** on every target;
  - **space-for-time analog tests** (later sites that sat on their own shoreline);
  - success-criterion wording that admits the limit (§1.2).

### 3.2 Corrections to the original spec

| Spec statement | Finding | Tag | Where |
|---|---|---|---|
| "Only about 20 early sites are known in the primary area (Frontiers 2022)" | "Nearly 100 subaerial Paleocoastal (~13,000–8,000 cal BP) sites" (Braje 2019, citing Gusick & Erlandson 2019); BOEM 2025-032 Table 3.1.1 lists **102**. "About 20" may count only Terminal Pleistocene sites; the source line in Gusick 2022 is unchecked | V / P | §4.3 |
| CSMP provides high-resolution depth, habitat and geology inside 3 nmi (implied around the islands) | Island CSMP blocks are only "partial". No State Waters Map Series set exists for San Miguel, Santa Rosa, Santa Cruz or Anacapa. All Santa Barbara Channel sets are mainland blocks | P | §5.1 |
| CSMP "statewide layers for sediment thickness and the surface left by the rising sea" | None is statewide. These are regional DS 781 grids (about 50 m) for **mainland** state waters, Refugio/Gaviota to Hueneme. Nothing covers the island shelf | P | §5.2 |
| `purl.stanford.edu/ng324gh5570` is a statewide catalog | It is the Stanford copy of the DS 781 per-block **collection**, not one statewide layer | P | §5.2 |
| NAMSS "shows old land surfaces buried under sediment, the Doggerland method" | USGS TM 2-E4 (an Alabama pilot) found industry 2D multichannel seismic "in most cases" unsuitable for near-surface work, defined there as <100 m or <50 m below the seafloor. Doggerland used 3D volumes in thick sequences. NAMSS also holds 588 3D surveys (mostly Gulf of Mexico) and some USGS high-resolution lines; check the portal for platform coverage | P | §5.2 |
| "BlueTopo … depth beyond the 3-mile line; same download tool as the wreck project" | BlueTopo covers state waters too wherever surveys exist. The current tool is **`noaabathymetry` 0.8.3** (`nbs fetch` / `nbs mosaic`), which replaces the legacy `bluetopo` 0.7.0 | V (tool, bands, RAT fields: package source; datum, resolutions and island-shelf coverage: E1 audit, 2026-12-19) / P (state-waters coverage elsewhere) | §5.1 |
| Reeder-Myers 2015 is "the local curve to use" | It is a **pair** of GIA curves (west and east) differing by about 10 m at the LGM, not one curve. Whether it includes tectonic uplift is unknown. The group's 2025 report compares "several sea level curves" | P | §4.2 |
| "At the height of the last ice age the shoreline sat about 106 m below today's" | Reeder-Myers 2015: −111 m (west) and −101 m (east) at 20.0 ka. 106 m is their mean. Braje 2019: "~100–110 m" | P / V | §4.2 |
| ICE-6G_C as a "fallback where no local curve exists" | Fine as an independent alternative scenario. Erlandson et al. 2020 already used an Argus/ICE-6G_C-family curve here (−60 ± 5 m at 11.7 ka). A 1° grid cannot resolve the west–east gradient | P | §4.2 |
| Braje et al. 2019 "built a GIS model from the island sites" | It is a **heuristic additive** raster sum with expert weights taken from older West Coast studies. Sites guided it only qualitatively. **No fitting and no validation** | V | §4.4 |
| Expert-weighted factors "as in Braje et al." as a fallback | Braje has weights only for coast and stream buffers, slope and insolation. There are none for fresh water, fetch, rocky shore, cliffs or tool stone, so there is no per-factor prior to borrow. Use sign and rank information or elicit priors | V | §6.5 |
| Shakan Bay fish trap "about 11,100 years old" | Not a direct date. It is inferred from the local sea-level curve ("at least 11,100 years based on sea level reconstruction"). It was found in 2010 on **side-scan sonar** inside a model-guided survey area and confirmed by ROV in May 2022, so a blind test on it is partly circular | P | §4.6 |
| Southeast Alaska: "over 300 dated deposits" | Baichtal et al. 2021 (*Geosphere*, DOI 10.1130/GES02359.1) uses **more than 720** shell-bearing deposits | P | §5.5 |
| Southeast Alaska: "176 m in about 7,000 years" | Source not found; about 160 m is the closest figure cited. Do not use 176 m as an input | U | §9.3 |
| Haida Gwaii: "50 m drowned lake with stone tools" | Fedje & Josenhans 2000 report a stone tool from a drowned delta floodplain at **53 m**. A separate 50 m lake find is unconfirmed | P | §4.6 |
| Haida Gwaii: 122 m possible fish weir | The depth is confirmed. It is an **unconfirmed candidate**; the investigators themselves were "far from certain" | P | §4.6 |
| Monteleone "review" link (Heidelberg) | It is a **book review** (Bynoe 2019) of Monteleone 2019, *Uncovering Submerged Landscapes*, BAR International Series 2917 | P | §4.6 |

### 3.3 Corrections to session-1 review statements

- "Clark 2014 is a better fallback than ICE-6G_C." Reeder-Myers 2015 is itself built on the Clark/Mitrovica GIA framework (Mitrovica is thanked for model data [P]), so the two are the same family. The **independent** alternative is ICE-6G_C/Argus.
- "NAMSS is mostly 2D, principally USGS 1975–1990." That is out of date. As of December 2023, NAMSS held 594 2D surveys and 588 3D surveys, about 25 TB (Kluesner et al. 2024, *Perspectives of Earth and Space Scientists*) [P]. The near-surface resolution limit still applies.
- "~20 sites → ±20 points." The site count is about 100. Clustering shrinks the *effective* n, so uncertainty must be estimated by cluster bootstrap (§7). The exact interval for 10 of 20 is 27–73%.
- "Use Braje expert weights as Bayesian priors." Not possible per factor (see §3.2). Use sign and rank constraints or elicited priors.
- "Pull CSMP layers for the islands" as a first data step. They do not exist. Use BlueTopo, NCCOS and CoNED (§5.1).
- The "3-nmi CSMP/BlueTopo seam" as the main seam risk. The real seams are survey-vintage boundaries, NCCOS depth-tier boundaries, interpolated BlueTopo cells and the lidar/bathymetry join (§6.1).

### 3.4 The confidentiality gap

The factor layers all come from public bathymetry. Anyone holding the code plus the fitted coefficients or private config can regenerate the precise target map. Coarse public maps do not prevent that.

**Rule:** fitted parameters, private configs, site coordinates, survey polygons and targets are confidential, all in git-ignored `private/`. The public code runs on a synthetic demo area (§6.8, §10).

### 3.5 Design tensions resolved in this document

- **Slow or fast sea-level rise?**
  - Braje 2019 suggests targeting shorelines from slow-rise periods: the Younger Dryas (~12.9–11.7 ka) and after 8.2 ka. Those allowed longer, repeated occupation. They also prefer coasts that were drowned quickly.
  - Preservation literature (Belknap & Kraft 1981) says fast rise at the moment of drowning helps a site survive.
  - **Resolution:** keep two separate quantities. *Time-on-shore* (how long a cell was within reach of the shore) goes into habitat and occupation intensity. *Rate of rise at drowning* goes into survival. Report both for each target.
- **How a cell's score combines across time slices** (the spec is silent): see §6.5.
- **How the three layers combine:** rank by H × S × F, but always store and report H, S and F separately, and run a weighting sensitivity test (§6.7).

---

## 4. Knowledge base

### 4.1 Study area and paleogeography

| Fact | Value | Tag / source |
|---|---|---|
| Santarosae at the LGM | One island about 125 km long; maximum extent about 20 ka | V (Braje 2019) |
| Maximum land area | About 2,147 km² at 20.0 ka; confirm in RM15 | P (RM15 snippet) |
| Land lost to today | About 70–75% | V (Braje 2019 p. 4) |
| Island separation | Began about 11 ka, and the Santa Rosa–Santa Cruz land bridge was cut only after ~9 ka [V, Braje 2019 pp. 3, 6]. RM15 snippets give Anacapa first at ~10.5 ka, Santa Cruz–Santa Rosa at 9.4–9.7 ka, and final separations at 9.4–9.1 ka [P]. These conflict; resolve in E0 before using separation timing as a strict check | V / P |
| Shelf shape | Narrowest and steepest NW and S of Santa Cruz Island. Flatter and wider off NW San Miguel and Santa Rosa and under the 10–16 km wide Santa Cruz Channel, which the south-flowing Santa Cruz submarine canyon cuts | V (Braje 2019 p. 4) |
| Faults | E–W Santa Rosa Island fault; NW–SE Santa Cruz Island fault (left-lateral strike-slip). They shape drainage | V (Braje 2019 p. 4) |
| Prevailing wind and waves | From the NW. The north shore is more eroded; the protected south shore is favoured for preservation | V (Braje 2019) |
| Published top submerged locality | The submerged paleolandscape between Santa Rosa and Santa Cruz islands ("Crescent Bay"). A south-facing embayment sheltered from NW waves, about 17–10 ka, with five large drainages feeding the Santa Cruz canyon (Erlandson 2016; Braje 2019) | V |
| UTM zones | The 120°W meridian (the zone 10/11 boundary) crosses Santa Rosa Island. Inputs come in both zones, so reproject to one CRS | P |
| Ownership | NPS: Santa Rosa and eastern ~24% of Santa Cruz. The Nature Conservancy: western ~76% of Santa Cruz. US Navy: San Miguel, managed by NPS | U |
| Park and sanctuary | Channel Islands National Park includes waters within 1 nmi. The national marine sanctuary (CINMS) extends about 6 nmi. Inside 3 nmi are state submerged lands; beyond is federal Outer Continental Shelf (OCS) | U |

### 4.2 Sea level and tectonics

**Anchor values. These are not a curve; do not interpolate them for production use.**

| Age | Relative sea level (m, present = 0) | Source | Tag |
|---|---|---|---|
| 20.0 ka (local LGM) | **−111 west, −101 east** | Reeder-Myers et al. 2015 (RM15) abstract | P (several agreeing abstract snippets) |
| LGM, generally | ~−100 to −110 | Braje 2019 citing Clark 2014 and RM15 | V |
| ~13 ka (first occupation) | −80 to −85 | RM15 abstract | P |
| "Terminal Pleistocene", age unspecified, Crescent Bay area | −55 to −65 | Braje 2019 p. 6 | V (quote); the age is ambiguous |
| 11.7 ka, Santa Rosa Island | −60 ± 5 (Argus/ICE-6G_C-family GIA) | Erlandson et al. 2020, PLOS ONE | P |
| ~9.25 ka | ~−35 | Gusick 2022, citing Muhs 2014 | P (low) |
| ~9 ka | Santarosae ≈ the 40 m contour | Gusick 2022 figure | P |
| 8 ka | about −20 west, −15 east | RM15 snippets | P (low) |
| ~2 ka | within 2 m of present | RM15 snippet | P (low) |

**Known conflicts in this table.** −35 m at 9.25 ka followed by the −40 m contour at 9 ka is non-monotonic. The values imply ~20 mm/yr of rise from 9 to 8 ka and 15–19 mm/yr from 13 to 11.7 ka. The ~13 ka age for −80/−85 m is itself an inference. **Use none of these rows as a strict check until E0.**

**Uplift (tectonic vertical motion):**

- **Muhs et al. 2014** (*QSR*): marine terraces dated by U-series, about 120 ka. San Miguel and Santa Rosa rise at **0.12–0.20 m/ka**, independent of any post-LGM curve [P]. A later paper (Muhs 2024, *J. Quaternary Sci.*, DOI 10.1002/jqs.3581) finds San Miguel rising faster than Anacapa, so uplift is not uniform [P]. Another summary gives Santa Cruz Island 0–0.09 m/ka [U].
- **Braje 2019** states "uplifting at rates of 0.12–0.20 m/ka" and cites Pinter et al. 2003 and Laws et al. 2019 [V]. "Laws et al. 2019" is the same paper as Laws et al. 2020 (online 18 Oct 2019).
- **Laws et al. 2020** (*Quaternary Research* 93:1–22, DOI 10.1017/qua.2019.34): seven buried or submerged paleoshorelines at ~28–104 m. They did **not** derive 0.16 m/ka themselves. They found the low end of the published 0.16–1.5 m/ka range fits, and used ~0.16 m/ka [P].
- **Chaytor et al. 2008** (*GSA Bulletin* 120:1053–1071): about 1.50 ± 0.59 mm/yr (some pages say 1.44 ± 0.46) for the eastern block. It was derived against an **ice-volume-equivalent eustatic** baseline with no GIA [P]. Muhs 2014 attributes the order-of-magnitude difference to GIA effects unknown at the time [P]. Chaytor interpreted an LGM shoreline at ~90 m near the southern Santa Cruz platform edge [V, via Braje 2019].

**Consistent combinations for pipeline step 2** [synthesis, medium confidence]:

- **Default:** a GIA curve (RM15 west/east; or ICE-6G_C/VM5a as an alternative scenario) **plus** U = 0.12–0.20 m/ka.
  - Present-day depth of the shoreline of age t: **z(x, t) = RSL_GIA(x, t) + U · t** (t in ka, U in m/ka). Uplift makes old shorelines shallower today.
  - The effect is about +1.0 to +4.0 m over 8–20 ka for U = 0.12–0.20 m/ka.
  - Scenarios: U ∈ {0, 0.12, 0.16, 0.20}.
  - If RM15 already includes uplift, use U = 0 with RM15.
- **Do not:**
  - add Chaytor's rate to any GIA curve. That would double-count an offset of 10–30 m. If wanted at all, run it only as an explicitly labelled "eustatic + Chaytor (eastern block)" strawman scenario.
  - use a global eustatic curve. It puts LGM shorelines 10–30 m too deep here.
  - splice values from different models across time slices.
- **Interpolate between the west and east curves** along the platform's long axis. Run west-only and east-only as bounding cases.
- **Validation hooks.** These are soft checks until E0 resolves the open values in §9.3:
  - Compare the modelled LGM shoreline with the Laws paleoshoreline that Laws 2020 or BOEM 2025-032 assigns to the LGM, on the matching (west or east) curve. The deepest Laws feature (~104 m) may be MIS 3, not the LGM; the east curve gives about −98 m at 20 ka with U = 0.16.
  - After correcting sample elevations to MSL and for uplift (+U·t): marine-limiting dates (e.g. the marine cap in Gusick 2022 cores) must plot **on or below** the RSL curve. Terrestrial-limiting dates (paleosols, rhizomes) must plot **on or above** it. The core area is disputed between sources (§4.4), so pick the curve after E0.
  - Modelled maximum area should be within ±10% of ≈2,147 km² at 20 ka.
  - Separation should begin between about 11.0 and 10.0 ka.

**Local versus eustatic LGM** [U / reasoning]. RM15's abstract values (−101/−111 m) are 10–30 m shallower than recalled eustatic estimates (−120 to −134 m, [U]). One possible mechanism: near large ice sheets, gravitational "fingerprint" effects can make local RSL shallower, while bulge collapse makes it deeper. That mechanism is unverified here, and whether RM15 includes uplift is open. Settle it from the RM15 and Clark 2014 methods in E0 before treating "shallower than eustatic" as established. Do not state that intermediate-field GIA *deepens* the lowstand here; nothing found supports that for this area.

**Global context, all [U] (recalled, not checked this session):**

- Meltwater Pulse 1A: about 14.65–14.31 ka, 14–18 m (Deschamps et al. 2012).
- MWP-1B: about 11.4–11.1 ka; contested.
- Lambeck et al. 2014 (*PNAS*): an ice-equivalent LGM of about −134 m.
- Rough average local rise from 20 to 8 ka: about 7–8 mm/yr.

**Open sea-level questions:** see §9.3.

### 4.3 Archaeology: known early sites and what they imply

**Counts:**

- "Nearly 100 subaerial Paleocoastal (~13,000–8,000 cal BP) sites", "including several radiocarbon dated between ~13,000 and 11,700 cal BP" [V, Braje 2019 citing Gusick & Erlandson 2019].
- BOEM 2025-032 Table 3.1.1: "102 Known Paleocoastal sites from the Northern Channel Islands (adapted and updated from Gusick and Erlandson 2019)" [P].
- One published cluster on Santa Rosa and Santa Cruz islands alone holds "at least 26 sites" with crescents, Channel Island Barbed (CIB) points or ¹⁴C dates older than ~8,500 cal BP [V, Braje 2019 p. 8].

**Count caveats:**

- Many sites are dated only by diagnostic artifacts (crescents, CIB points, Amol points) that span about 4,000 years, which makes time-slice assignment coarse.
- Sites cluster tightly, so the effective n is far below 100.
- Marine shell dates need a local reservoir correction (ΔR).
- Always report counts by age cutoff (older than 11.7 ka; 13–8 ka) and by dating basis. Report by spatial cluster once coordinates are available (E8).

**Named early sites.** Island level only, published sources. **Never add locations below island level to this public repo.**

| Site | Island | Note | Tag |
|---|---|---|---|
| CA-SRI-173 (Arlington Springs) | Santa Rosa | Human remains, about 13,000 cal BP. Consider trinomial-only naming for human-remains sites once consultation begins | V (Braje 2019) |
| CA-SRI-26, CA-SRI-512 | Santa Rosa | Buried middens. SRI-512 has many waterfowl and seabird bones and small CIB points (Erlandson et al. 2011, *Science* 331:1181–85) | V |
| CA-SRI-706, CA-SRI-723 | Santa Rosa | Low-density middens (Rick et al. 2013, *J. Field Archaeology* 38:324–331) | V |
| CA-SRI-708 | Santa Rosa | Multicomponent midden; paleosol about 11,100 cal BP with rocky-shore and estuarine shellfish, crescents and CIB points | V |
| CA-SRI-997/H | Santa Rosa | Paleosol about 11,700–10,500 cal BP; geophyte use by at least 11,600 cal BP (Gill 2015, 2016); possibly 5–8 km from shore when occupied | V |
| CA-SMI-261 (Daisy Cave) | San Miguel | Early shell-midden stratum; Early Holocene fishing evidence | V (name) / U (ages) |
| CA-SMI-678, -679, -680, -701 | San Miguel | One complex: small shell middens and a large lithic scatter. Linked to a local chert source | V / U (chert link) |
| Santa Cruz Island sites | Santa Cruz | List not compiled (sources: Gusick & Erlandson 2019; Glassow, Perry & Paige 2008) | U |

**Settlement factors published for these sites** [V, Braje 2019]: early sites "occur near freshwater and toolstone sources, caves and rockshelters, productive kelp forest, estuarine, and wetland habitats, and on elevated landforms with strategic viewsheds". This matches the spec's factor list. **Add wetlands and viewshed** as candidate factors. Most sites in that published cluster are described as short-term camps overlooking a paleo-estuary.

**Dating:**

- Calibrate marine shell with **Marine20** and a ΔR recomputed relative to Marine20 (14CHRONO Marine Reservoir Database).
- Calibrate terrestrial samples with IntCal20.
- Run a time-varying ΔR sensitivity case (Kennett et al. 1997 [U]; deglacial reservoir ages from Santa Barbara Basin, Hendy et al. 2013 [U]).
- Mixing ΔR values from different curves causes 100–200 yr errors.

**Tool stone:** Cico chert (San Miguel) and Wima chert (Santa Rosa) are recalled, not verified. Outcrop maps have not been found [U]. Offshore geology maps will not show them.

**Unvetted 2026 lead:** a low-quality web item ("West of the West…", July 2026) may claim occupation earlier than 13 ka. Check peer-reviewed sources before changing the time window [U].

### 4.4 Prior work and the baseline

**Braje et al. 2019** model. Full text read [V]. These are the exact parameters for re-implementing it as a baseline:

- Paleolandscape at its maximum, 19,000 cal BP. Shorelines every millennium from 19 ka, using Clark et al. 2014 GIA. **All slices are summed into one surface; there is no per-slice output.**
- 10 m DEM, aggregated to 1-hectare cells.
- Coastline buffer of 200 m landward = 75. A further 200 m inland stands in for headlands, which were not mapped (Braje 2019 p. 6; note 04's re-implementation step omits this).
- Stream buffer of 100 m total (50 m each side) = 75. Background = 25. Coast and stream overlap ("estuary") = base 150.
- Slope modifier: 0–2° = 50; 2–5° = 30; >5° = 5.
- Winter-solstice insolation on a 100 m DEM in 7 standard-deviation classes scored 0/5/25/40/65/80/100, then resampled to 10 m. **Re-derive the class breaks** on your own DEM; the published 408–568 breaks are specific to theirs.
- Bay/estuary, river mouth and coastal bluff were deliberately not separate categories, to avoid double-counting.
- Weights are "arbitrary" but follow Snethkamp et al. 1990 (outer coast > aquatic settings > islands and bluffs) and Jenevein 2010.
- Output: one heat map (Fig. 3) and a Crescent Bay close-up with cores (Fig. 4). **No validation and no data release.**

**Braje 2019 fieldwork** [V]:

- About 190 km of EdgeTech 512i chirp in 65 regional lines plus Klein 455 side-scan, from R/V Shearwater.
- Four 1 km² boxes at 25 m line spacing: Reson 7125 multibeam plus chirp from R/V Point Loma; gaps filled from R/V Sally Ride (EM712, 3.5 kHz).
- Results: dunes; paleochannels into the Santa Cruz canyon; possible estuarine deposits; seven paleoshorelines. Three of them are attributed respectively to the Younger Dryas (~12.9–11.7 ka), an earlier slow-rise interval (~18.5–13 ka per the source) and the LGM.

**Other group outputs:**

- Laws et al. 2020 [P].
- Braje et al. 2022, *World Archaeology* 54(1), DOI 10.1080/00438243.2022.2077825. Chirp-corrected distance-to-shore at site clusters [P].
- Gusick et al. 2022, *Front. Earth Sci.* 10:941911. Cores with preserved paleosols. The core area is described differently by different agents (near western Santa Cruz Island / Santa Cruz Passage, or the Santa Cruz–Anacapa passage); read the paper. The cores held paleosols (soil types reported variously as Abaft, Ahoy, Fiale and Riverwash) and carbonized tule-like rhizomes, i.e. wetland, before about 7,600 cal BP. A buried paleovalley off western Santa Cruz Island about 3.5 km wide and 16 m deep. Dates are from the marine cap above the paleosols (~9,900–5,800 cal BP) [P; details conflict between agents, so read the full text].
- SDSU theses (Maloney lab): Hill (BS 2018, paleochannels), Tahiry (MS 2019, four paleovalleys), Johnson (MS 2020, cores plus seismic), Laws (MS), Poser (BS 2019), Wilson (BS 2017) [P].

**Earlier BOEM work:**

- OCS Study BOEM 2013-0115 (ICF International / SEARCH / Davis Geoarchaeological Research). A Pacific OCS paleolandscape model using a **eustatic** (Fairbanks/Barbados) curve.
- Its GIS layer "Submerged Landforms" is on Data Basin (dataset `962828b2df61429ab31cae12fbb38a8c`) and an Oregon MapServer. It **excludes state waters** [P].
- BOEM PC-22-05 (Washington) aims to refine the Pacific-wide model [P].

**NOAA Ocean Exploration "Paleolandscapes, Paleoecology, and Cultural Heritage on the Southern California Continental Shelf"** [P]:

- PIs: Gusick (NHM LA) and Maloney (SDSU); team from Scripps (Constable and King; controlled-source electromagnetics) and UNC Wilmington (Klotsko).
- Final report: NOAA IR 66950, DOI 10.25923/60g0-2224.
- Phases: R/V Beyster, Sept–Oct 2021; R/V Shearwater, March 2022; SEASCAPES, R/V Sally Ride, Jan 2023, 13 ROV dives under 120 m.
- Found the first known shallow (<100 m) cold seep in southern California, north of Anacapa, plus pockmarks.
- The award structure, lead institution and whether tar seeps occur in the survey area are described inconsistently in sources; settle them by reading the report.

**Thanksgiving-week R/V Sally Ride cruise, probably November 2025 (year inferred)** (SDSU Magazine, Spring 2026) [P]:

- Led by Maloney, with PhD student Jimmy Futty as chief scientist, plus Gusick.
- Aimed in part at identifying culturally significant areas for the Santa Ynez Band of Chumash Indians.
- "400 ft" is almost certainly water depth.
- Data are not public.

### 4.5 Preservation science (for the survival layer)

- **Mechanism.** As sea level rises, the surf zone sweeps across every point and cuts a **wave-ravinement surface**. It erodes the top meters and planes off relief.
- **What drives preservation** [P]:
  - rate of rise at drowning (faster is better);
  - shelter, meaning low fetch at that time;
  - gentle slope;
  - rapid burial in valleys, estuaries, lagoons and back-barrier settings;
  - sediment supply.
- **Key references:** Belknap & Kraft 1981 (*Marine Geology*); Kraft, Belknap & Kayan 1983; Bailey & Flemming 2008 (*QSR* 27:2153–2165); Flemming, Harff & Moura 2017; Cattaneo & Steel 2003; Zecchin & Caffau 2019; Cook Hale, Benjamin et al. 2021 (*QSR* 258:106867), on shell middens surviving transgression.
- **Ravinement depth on this shelf:** no published value [P]. Treat it as a sensitivity parameter, for example 0 / 5 / 10 / 15 m. Values are smaller in sheltered valleys and larger on exposed headlands.
- **Direct local evidence of survival:** preserved paleosols in a sheltered valley or wetland setting (Gusick 2022); buried paleoshorelines (Laws 2020).
- **A "sediment-stripped" surface is the post-ravinement unconformity, not the ancient ground.** Label it that way. Valley fills *below* the ravinement (estuarine, fluvial, paleosol) are **targets, not overburden**.
- **Seep artifacts:**
  - The mainland shelf has large seep fields with pockmarks (CSMP unit "Qmp") and tar mounds up to about 30–80 m across with 2–3 m relief [P].
  - The island shelf has the Anacapa cold seep with pockmarks, and possible seeps along the Santa Rosa Island fault [P]. Sources conflict on tar seeps in the island survey area; beach-tarball geochemistry suggests seepage off west Santa Cruz Island along the Santa Cruz fault [P].
  - Pockmarks are false closed depressions; tar mounds are false knolls or dams.

### 4.6 Underwater precedents (corrected)

- **Shakan Bay, SE Alaska** [P]:
  - Five or six semicircular stone structures at about 52 m (about 170 ft), as publicized by NOAA and SHI and stated in the spec. Add nothing finer (§10.1).
  - Seen by Kelly Monteleone on side-scan sonar in 2010 during her UNM dissertation survey; confirmed by ROV in May 2022.
  - Partner: Sealaska Heritage Institute (SHI).
  - Age "at least 11,100 years based on sea level reconstruction", not a direct date.
  - No peer-reviewed paper found.
  - Its stewards publish the location only at bay level. Record nothing finer.
- **Monteleone's model:**
  - 2013 UNM dissertation, *Lost Worlds: Locating Submerged Archaeological Sites in Southeast Alaska* [P].
  - 2019 monograph, BAR International Series 2917, ISBN 9781407316567 [P].
  - Dixon & Monteleone 2014 chapter, DOI 10.1007/978-1-4614-9635-9_6 [V, via Braje 2019 references].
  - Its factors and validation have not been read.
- **SE Alaska sea level and deglaciation:**
  - Baichtal et al. 2021, *Geosphere* [P].
  - Lesnek et al. 2018, *Science Advances* 4:eaar5040: Baker Island not ice-free at the LGM; glaciers there until about 15.5 ka, so early slices need ice masks [P].
  - Shugar et al. 2014, *QSR* 97:170–192, covers **Canada's** Pacific coast, not Prince of Wales [P].
- **Haida Gwaii** [P]:
  - Fedje & Josenhans 2000, *Geology* 28:99–102: drowned forests, and a stone tool at 53 m on a drowned delta floodplain.
  - Josenhans et al. 1997, *Science* 277:71–74.
  - 2014 UVic/Parks Canada AUV (autonomous underwater vehicle) work (Mackie, Fedje, Proctor): a 122 m boulder line, an unconfirmed candidate.
  - Spec correction: the Haida Gwaii tool find was on a delta floodplain at 53 m; a separate 50 m drowned-lake find is unconfirmed.
  - A paleoshoreline-modeling precedent paper in *American Antiquity* (believed Fedje & Christensen 1999) [U].
- **Doggerland:** mapped from 3D seismic in thick sequences; the method does not transfer directly to this thin-cover shelf [P].
- **Other submerged site settings:** Murujuga, Australia, with artefacts at a submerged freshwater spring at −14 m (Benjamin et al. 2020, 2023). This supports drowned springs as a target setting [P].

### 4.7 People and institutions

Use institutional pages only. Affiliations change; verify them before contact.

| Person | Role here | Affiliation (as found) | Tag |
|---|---|---|---|
| Todd J. Braje | Lead author of Braje 2019 and BOEM 2025-032; PI of PC-14-04 | Executive Director, U. Oregon Museum of Natural and Cultural History (since 2022 or Aug 2023; sources differ). SDSU lists him as on leave | P |
| Jillian M. Maloney | Chirp and coring lab; co-PI of NOAA OE; led the 2025 cruise | SDSU Geological Sciences / Earth & Environmental Sciences | P |
| Amy E. Gusick | Lead author of Gusick 2022; PI of NOAA OE; tribal partnerships; NAGPRA role | Natural History Museum of Los Angeles County | P |
| Jon M. Erlandson | Paleocoastal archaeology; co-author | U. Oregon (likely emeritus) | U |
| Leslie Reeder-Myers | Lead author of RM15 | Temple University (2019) | V (2019 affiliation, Braje 2019) / U (current) |
| Kristina M. Gill | Paleoethnobotany (geophytes) | UO MNCH / Santa Barbara Botanic Garden (2019) | V (2019 affiliation) / U (current) |
| Loren G. Davis | ICF 2013 lineage; Oregon side of BOEM 2025 | Oregon State University (2019) | V (2019 affiliation) / U (current) |
| David Ball | BOEM Pacific OCS Region archaeologist; co-author | BOEM, Camarillo (2019) | V (2019 affiliation) / P (current) |
| Shannon Klotsko | Chirp and paleodrainage | UNC Wilmington | P |
| Jimmy Futty | SDSU PhD student; 2025 chief scientist | SDSU | P |
| Daniel R. Muhs | Marine terraces and uplift; RM15 co-author | USGS | P |
| Jerry X. Mitrovica | GIA model behind Clark 2014 and RM15 | Harvard EPS | P |
| Torben C. Rick | Channel Islands archaeology | Smithsonian NMNH | U |
| Kelly Monteleone | SE Alaska model; Shakan Bay | U. Calgary adjunct (per BAR page; current status unknown) | U |
| Andrew (Alan) Wickert | Fill–Spill–Merge co-author; SE Alaska poster | U. Minnesota | U |

---

## 5. Data catalog and access

All entries are public unless marked **collaboration only**. "Status" means what has been verified about the dataset itself.

### 5.1 Bathymetry and elevation

| Dataset | What it gives | Resolution / datum | Access | Status and notes |
|---|---|---|---|---|
| **NOAA BlueTopo** (National Bathymetric Source) | National best-available bathymetry with per-pixel uncertainty and source contributor | Tiles over the islands: 141 at 4 m (0.075° × 0.075° each) and 2 at 16 m (1.2° wide; they hold data only where no 4 m tile does, and none on the platform). Vertical **NAVD88** [V: GeoTIFF metadata; NOAA VDatum 4.2, region CAsocal01, GEOID12B]. Horizontal NAD83 / UTM 10N or 11N, so one mosaic per UTM zone | `pip install noaabathymetry` (0.8.3, needs the GDAL Python bindings ≥ 3.9, so install GDAL from conda-forge). `nbs fetch -d DIR --geom=-120.65,33.75,-119.25,34.25`; the `=` is required because the value starts with `-`, and `-g <value>` fails. Then `nbs mosaic -d DIR`. Public S3 bucket `noaa-ocs-nationalbathymetry-pds` (anonymous; **reachable from the sandbox, HTTP 200 on 2026-12-19**); tile scheme at `BlueTopo/_BlueTopo_Tile_Scheme/`. Use the larger fetch AOI (below) for the fetch/exposure domain | [V] tool and structure (from package source): 3 bands (Elevation, Uncertainty, Contributor). The raster attribute table (RAT) has `source_survey_id`, `survey_date_start/end` and `bathy_coverage`. **`bathy_coverage = 0` does not mean "interpolated"**: it is also set on every `.upsampled` record (real modern multibeam) and on fill records. Classify by the `source_survey_id` suffix [V, E1]. **Coverage verified 2026-12-19** [V]. About 93% of the 0 to −120 m platform is 2000+ multibeam; the 2017–2022 NOAA sanctuary surveys (H13082–H13093, H13205–H13210, H13322–H13325, H13552–H13556) are ingested. Details and maps: `docs/data-audit/bluetopo-coverage.md`. RAT semantics: contributor 0 = "NBS Generalization" fill; `.interpolated` = interpolation between soundings; `.upsampled` = a modern survey on a coarser native grid [P]. Below −80 m, coarse grids also show up as isolated "full-resolution" node pixels at 2–4 px pitch. A "Modeling" variant is on a low-water datum |
| **NCCOS merged CINMS bathymetry 1998–2022** | Merged multibeam over the sanctuary from 20+ surveys (NOAA, USGS, MBARI, CSUMB, OET) | Depth tiers: 2 m (<40 m), 4 m (36–80), 8 m (72–160), 16 m (144–320). Tiers overlap. Vertical datum **unconfirmed** (likely MLLW) | NCEI accession 0304093: `https://www.ncei.noaa.gov/archive/accession/download/304093` | [P]. Best purpose-built shelf compilation found. Handle seams at tier boundaries |
| **USGS CoNED SoCal / Channel Islands TBDEM** (Danielson & Tyler 2018) | 1 m integrated topobathy from the Mexican border to Point Conception, including the islands | 1 m; NAVD88; NAD83 | DOI 10.5066/P9UZIYI8. NOAA Digital Coast copy, dataset 8658: `https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/dem/CA_Southern_CoNED_DEM_2016_8658/` | [P]. Bathymetry from 1930 to 2014; **predates the 2017–22 surveys**. Use the spatial-metadata geodatabase to see each cell's source |
| USGS NCI multibeam 2004 (Dartnell & Cochrane 2016) | Shelf multibeam and backscatter, north and south | 5 m | DOI 10.5066/F7S46Q1J | [P]. A few northern lines are missing |
| USGS San Miguel Passage 2007 (Cochrane et al. 2018) | SWATHplus bathymetry and backscatter to 89 m | 2 m; **MLLW**; UTM 10N | DOI 10.5066/F78G8HVC | [P] |
| NOAA hydrographic surveys (H-/W-numbers) | Per-survey BAGs (bathymetric grids) and reports | MLLW | NCEI `https://www.ngdc.noaa.gov/nos/`; AWS `noaa-ocs-hydrodata` | [P] |
| NCEI Santa Barbara 1/3″ coastal DEM (2008) | About 10 m DEM spanning all four islands | **MHW**; WGS84 | NCEI DEM 603; Carignan et al. 2009, NOAA TM NESDIS NGDC-29 | [P]. Old; cross-check only |
| Coastal Relief Model, SoCal v2; CUDEM | 1″ and 3″ regional; about 3 m tiles | MSL; NAVD88 | NCEI | [P]. CUDEM coverage of the islands is unconfirmed |
| **2010 USGS Channel Islands lidar** | Bare-earth lidar for all five park islands | 1 m DEMs; NAVD88 (GEOID18 on the NOAA copy); UTM 11N | OpenTopography DOI 10.5069/G95D8PS7; Digital Coast dataset 1398 | [P]. Hydro-flattened water (−1 m) |
| **2023–24 USGS 3DEP lidar, "Los Angeles County and Channel Islands"** | Newer onshore lidar | Quality level and cell size unconfirmed | InPort 80274; OpenTopography `CA_LosAngeles_1_B23` (work units 300609: Santa Cruz and Anacapa; 300610: San Miguel and Santa Rosa) | [P]. Supersedes 2010 if confirmed |
| GMRT | Gridded multibeam synthesis, about 100 m; fill below −200 m | No tidal datum | `gmrt.org` GridServer | [P] |
| CSMP (DS 781) | Mainland blocks only (e.g. SIM 3225, 3254, 3261, 3281, 3302, 3319; OFR 2018-1023/1024) | 2 m; NAVD88 | `https://pubs.usgs.gov/ds/781/` | [P]. **Not for the islands**; mainland analog only |

**Vertical datums and offsets** [P]. Santa Barbara tide station 9411340, 1983–2001 epoch, metres above MLLW: MSL 0.849, NAVD88 0.042. So:

- MSL ≈ NAVD88 + 0.81 m
- MLLW ≈ NAVD88 − 0.04 m
- MHW is about 1.37–1.41 m above MLLW (Prisoners Harbor 1.368).

Offsets are small (under 1.5 m) but systematic. Sea-level curves are relative to present MSL, so **z_MSL = z_NAVD88 − 0.81 m**. Use NOAA VDatum (region CAsouthn, or the 2025 West Coast package) for tidal datums. Pin EPSG:5703 in configs, because NAPGD2022 is expected to replace NAVD88 in 2026–27.

**Target CRS (decided):** NAD83(2011) / UTM zone 11N (EPSG:6340), with NAVD88 heights (EPSG:5703). Reproject the UTM 10N inputs first.

**Two areas of interest** (study-area boxes, not site locations; store them as bounding boxes in `configs/{area}.yaml`):

- `aoi_study`: lon −120.65 to −119.25, lat 33.75 to 34.25. The islands and shelf to about −120 m.
- `aoi_fetch`: about lon −120.8 to −118.9, lat 33.6 to 34.6. It adds the mainland coast from Point Conception to Point Mugu, which the fetch/exposure step needs to capture sheltering by the channel. A coarser grid (50–100 m) is fine here.

### 5.2 Subsurface: sediment, buried surfaces and seismic

| Dataset | Coverage | Use | Status |
|---|---|---|---|
| CSMP sediment thickness and "transgressive contours" (Johnson, Wong & Phillips 2012; Point Conception–Hueneme merge c. 2016) | **Mainland** state waters only | Analog for how thick sediment gets in different settings (e.g. uplifted sediment-poor shelf mean about 3.5 m; Refugio–Hueneme 0–65 m, mean 12 m) | [P]. Method: Wong et al. 2012, USGS OFR 2012-1161. Picks on chirp and minisparker lines 1–2 km apart; 1,500 m/s in water and 1,600 m/s in sediment; about 50 m grids (cell size reported inconsistently); no error grid |
| USGS high-res seismic, OFR 2008-1246 (Sliter et al.) | Mainland shelf, Gaviota–Mugu | The lines behind the CSMP thickness grids | [P]. SEG-Y |
| USGS 2018-645-FA (DOI 10.5066/P93M68CN); 2014-645-FA (DOI 10.5066/F7CV4FW6) | Mainland channel; deep basins | Context | [P] |
| Junger 1979, USGS MF-991 | 1973 reflection survey **around the NCI platform**, lines about 1 mile apart | Possibly the only legacy public lines on the platform; whether digital SEG-Y exists is unknown | [P] |
| **NAMSS** (`walrus.wr.usgs.gov/NAMSS/`) | US EEZ; 2D lines throughout the Santa Barbara Channel; some 3D volumes in the western channel | Deep structure only (faults, folds, deep incision). **Not** the top 10–50 m | [P]. Query the portal for lines under 120 m water depth over the platform |
| **Maloney/Gusick chirp, controlled-source electromagnetics and cores** (2016 BOEM; 2021 Beyster; 2022 Shearwater; 2023 Sally Ride; late-2025 Sally Ride) | **The island platform** | The only data that resolve the top meters there: paleoshorelines, paleochannels, paleosols | **Collaboration only.** No public archive found in NCEI, MGDS or ScienceBase |
| BOEM 2013 ICF "Submerged Landforms" layer | Federal OCS; excludes state waters | Coarse baseline comparison | [P]. Data Basin `962828b2df61429ab31cae12fbb38a8c` |
| Seep and tar inventory, USGS OFR 2009-1225 (Lorenson et al.) | Santa Barbara Channel and southern Santa Maria Basin | Mask false depressions and mounds | [P]. Mainland-focused; island seeps come only from the NOAA OE report |

**Bottom line for pipeline step 3 (buried ground):** the island platform has **no public** sediment-thickness input. Where chirp control exists (through collaboration), grid the picked ravinement surface only within about 250–500 m of lines. Elsewhere, flag cells as "needs sub-bottom survey". Use sediment thickness as an input to **survival** (thicker cover preserves better) and **findability** (thicker cover is harder to test). Do not only subtract it from elevation.

### 5.3 Sea level

| Source | Use | Access | Status |
|---|---|---|---|
| Reeder-Myers, Erlandson, Muhs & Rick 2015, *Quaternary Research* 83(2):263–272, DOI 10.1016/j.yqres.2015.01.002 | Baseline west/east GIA curves | Open copy: `https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1948&context=usgsstaffpub` (blocked from the sandbox) | [P]. **Digitize the curves** (§8 E3) |
| Clark, Mitrovica & Alder 2014, *J. Archaeol. Sci.* 52:12–23, DOI 10.1016/j.jas.2014.07.030 | Parent GIA model | Open copy: `https://ir.library.oregonstate.edu/downloads/gq67js78x` | [P]. No public grids found |
| ICE-6G_C (VM5a) | Independent alternative scenario | PMIP page in the spec; Peltier's data page [U] | [U] format and steps |
| Yousefi, Milne, Love & Tarasov 2018, *QSR* 193:288–311 | Size of the GIA uncertainty band on the US West Coast | Journal | [P]; southern extent unverified |
| Reynolds & Simms 2015, *QSR* 126:57–66 | Southern California Holocene RSL index points (check for 8–10 ka) | Journal | [P] |
| Muhs et al. 2014, *QSR* (vol. 105 [U]) | Uplift 0.12–0.20 m/ka | Journal | [P] |
| Laws et al. 2020 | Paleoshoreline depths as validation | Paywalled; traces through collaboration | [P] |
| Gusick et al. 2022 core dates | Curve check near the core area (disputed between sources; read the paper) | Open access (frontiersin.org blocked) | [P] |

### 5.4 Archaeology and site data

| Source | What | Access | Status |
|---|---|---|---|
| p3k14c (Bird et al. 2022, *Sci. Data* 9:27 [U]) | About 180,070 ¹⁴C dates with site names | Public file has **county-centroid coordinates for the US**. True coordinates via tDAR for professionals | [P] obfuscation (web search, session 1). Use for names and dates only |
| Gusick & Erlandson 2019 (*An Archaeology of Abundance*, UP Florida, pp. 59–97) | The Paleocoastal site table behind "nearly 100" and "102" | Book chapter | [P] |
| BOEM 2025-032, Table 3.1.1 | 102 Paleocoastal sites | `https://espis.boem.gov/final%20reports/BOEM_2025-032.pdf`; govinfo `GOVPUB-I-62dd977b8732a0dad97f1a0cf1803c2d` | [P]. **Read it** |
| CHRIS (California Historical Resources Information System) | State site records (DPR 523 forms) | Believed: Central Coast Information Center at UCSB for Santa Barbara County (San Miguel, Santa Rosa, Santa Cruz); South Central Coastal IC at CSU Fullerton for Ventura County (Anacapa). Requires professional qualification (Secretary of the Interior's Standards, 36 CFR 61), an access agreement and fees | [U]. Verify on the Office of Historic Preservation (OHP) site |
| NPS Channel Islands NP (ASMIS) | Park site inventory | Data-sharing and confidentiality agreement with park cultural-resources staff | [U] |
| Surveyed-ground polygons (for background sampling) | Where systematic survey has happened | **No public source found.** NPS or collaborators | Gap |

### 5.5 Southeast Alaska (phase 2)

| Source | Status |
|---|---|
| Baichtal et al. 2021, *Geosphere*, DOI 10.1130/GES02359.1. Free PDF on Briner's U. Buffalo site; more than 720 deposits; get the supplementary table | [P] |
| Lesnek et al. 2018 (*Sci. Adv.*) and 2020 (*Quaternary Research*): ice masks | [P] |
| BlueTopo coverage of the Prince of Wales west coast and Shakan Bay: audit the RAT first | [U] |
| Alaska 5 m IfSAR (statewide, 2012–2019) for onshore | [P] |
| Monteleone 2013 dissertation and 2019 BAR monograph: baseline model | [P] |
| Site records: Alaska Heritage Resources Survey (AHRS, confidential) and USFS Tongass | [U] |

### 5.6 Known data gaps (nothing found yet)

- **Seafloor substrate (rock vs sediment) for the island shelf.** Candidates to check: NCCOS CINMS benthic habitat maps, CSUMB MPA habitat grids, USGS OFR 2005-1170, backscatter from USGS 2004 and 2007. This gap blocks the rocky-shore and kelp, cliff and tool-stone factors.
- **Surveyed-ground polygons** for background sampling. If none are available, consider *target-group background* built from all-period site records as a survey-effort proxy (Phillips et al. 2009). That also needs confidential records.
- Tool-stone outcrop maps (island geologic maps, e.g. Dibblee).
- Island-shelf seep and pockmark inventory.
- Published ravinement depth for this shelf.
- Paleoclimate: late-glacial wind and swell for fetch weighting; paleo-runoff for lake filling.
- Kelp-habitat reconstructions (Graham et al. 2003 and 2010; Kinlan et al. 2005) [U].
- Space-for-time analog datasets (mid- and late-Holocene shoreline sites; ethnohistoric Chumash villages, the latter **only with consultation**).
- Chance finds (fishing or diver recoveries) on this shelf; sedimentary DNA from island-shelf cores. Not researched. Chance-find locations are site locations: `private/` only.

---

## 6. Procedures: the revised pipeline

The spec's seven steps stand, with the changes below. Detailed tool APIs and alternative choices are in [`docs/research/2026-12-19/06-methods-tooling.md`](docs/research/2026-12-19/06-methods-tooling.md) (procedures P0–P9). **Where that file disagrees with this document, this document wins.** Known stale items in it:

- P5's "~20 sites" and "priors centred on Braje weights".
- P5.1's "3–5 covariates" (use 4–6).
- P1/P4's reliance on CSMP data around the islands.
- P9's `coast-sites/` layout.

The full errata list is in `docs/research/2026-12-19/README.md`.

### 6.0 Repository layout and environment

Planned layout (not created yet). It extends the spec:

```
configs/            # {area}.yaml (public parts only, incl. aoi_study/aoi_fetch bboxes), sealevel/*.csv,
                    # data_manifest.yaml (committed: URL, DOI, datum, CRS, sha256 for every download)
src/coast_sites/    # surface.py sealevel.py sediment.py factors.py model.py survive_find.py targets.py maps.py
workflow/Snakefile  # one command: snakemake --cores all --config area=santarosae
workflow/schemas/   # JSON schema exported from pydantic config models
tests/              # unit tests + synthetic demo end-to-end + privacy tests
private/            # GIT-IGNORED: site data, survey polygons, fitted params, targets, config.local.yaml
data/               # GIT-IGNORED: raw downloads and derived rasters (manifest lives in configs/)
outputs/            # GIT-IGNORED: run outputs and logs
public/             # generalized (>=5 km) maps only
REPORT.md           # methods and results at coarse resolution
```

**Environment** [V versions on PyPI as of 2026-12-19]. The authoritative pins are in `06-methods-tooling.md` P0; this list summarizes them.

- Python **3.13** (rioxarray 0.25.2 needs ≥ 3.13; pymc 6.5 needs < 3.16).
- conda-forge for `gdal>=3.11 rasterio=1.5 pyproj=3.8 geopandas=1.2 shapely=2.2 xarray dask scipy scikit-image numba`.
- pip for `rioxarray rio-cogeo pyflwdir==0.6.* whitebox-workflows==2.0.6 xdem==0.2.* elapid==1.0.4 python-glmnet 'scikit-learn>=1.10,<1.12' verde==1.9.* scikit-gstat pymc==6.5.* bambi arviz==1.3.* glum statsmodels exactextract h3 noaabathymetry==0.8.* noaa-coops snakemake==9.* pydantic==2.* pre-commit nbstripout`.
- Avoid `richdem` from PyPI: its wheels end at CPython 3.7.
- scikit-learn 1.10 deprecates `C` and `liblinear`, so code against `alpha` and `l1_ratio`, and install `python-glmnet` for elapid.
- Optional R through Snakemake rules: `waver`, `WEMo`, `blockCV`, `CAST`, `ENMeval`.

### 6.1 Step 1: assemble one surface

1. Download data into `data/raw/` and record each dataset's datum and CRS in a manifest with sha256 hashes.
2. Merge priority:
   - **Onshore:** 2023–24 3DEP lidar, else 2010 lidar. Clip at the shoreline; lidar water is hydro-flattened.
   - **Land–sea join:** CoNED 1 m, blended over tens of meters.
   - **Shelf (0 to −320 m):** modern multibeam. Use BlueTopo as the base: about 93% of the platform is 2000+ multibeam (E1). Treat `.upsampled` cells as real but coarser data. Flag `.interpolated` and generalization cells. Cross-check against the NCCOS tiers where both exist; differences beyond the stated uncertainty indicate datum or processing problems.
   - **Known BlueTopo weak spots** (E1):
     - below −80 m, pixel-scale interleaving of coarse-grid node pixels and upsampled cells; the effective resolution there is about 8–16 m;
     - the 1933–37 interpolation strip on the northern shelf edge and north of Anacapa;
     - the nearshore fill fringe.

     Resample to the effective resolution before deriving slope or curvature there.
   - **Gaps:** BlueTopo interpolated cells or CoNED legacy soundings, flagged.
   - **Below the deepest valid multibeam (or −320 m):** GMRT, blended across the overlap.
3. Put everything on one datum (VDatum) and one CRS. Warp to a target-aligned grid: `-r average` when downsampling, `bilinear` when upsampling, float32, explicit nodata.
4. Remove vertical bias in overlap bands with `xdem.coreg` (VerticalShift / Deramp). Blend with distance-to-valid-data weights, w = d₁²/(d₁²+d₂²), over a few hundred meters.
5. Also write rasters for **`source_id`**, **survey vintage**, **interpolated flag** and **vertical uncertainty**. Findability and depression analysis both need them.
6. **Seam QA.** Look for linear artifacts along survey-vintage edges, NCCOS tier boundaries and interpolated areas, using hillshade, curvature and later flow accumulation. Check against the published paleochannels and paleoshorelines.
7. **Acceptance checks** (with the sea-level curve; soft until E0, see §4.2):
   - land area at 20 ka within ±10% of ~2,147 km²;
   - first separation between about 11.0 and 10.0 ka;
   - the LGM shoreline compared with the Laws shoreline that the source assigns to the LGM. Report the offset; do not use it as a gate yet.

### 6.2 Step 2: rebuild old shorelines (sea level)

1. Digitize the RM15 west and east curves at 0.5 ka steps from 20.0 to 8.0 ka into `configs/sealevel/nci_rm15_{west,east}.csv`, with columns `age_ka, rsl_m, sigma_m, source, uplift_included`. Sanity checks: 20.0 ka must read −111 (west) and −101 (east). Provisionally, ~13 ka should fall within −80 to −85 (that age is inferred). Compare 11.7 ka with −60 ± 5 and flag differences over 5 m.
2. Interpolate RSL west to east along the platform axis.
3. Present-day shoreline depth: z(x, t) = RSL_GIA(x, t) + U·t, with the scenario set U ∈ {0, 0.12, 0.16, 0.20} m/ka. U is spatially uniform in the default scenarios. Once Muhs 2024 is read, add one scenario with U(x) interpolated west to east, faster at San Miguel and slower at Santa Cruz and Anacapa.
4. **Per-cell time of drowning** (replaces relying only on 500-yr slices). Invert the monotonic curve: for each cell elevation z (MSL datum, optionally sediment-stripped), find the latest t at which the cell was dry. Also record the **rate of rise at that time**. Both are deterministic, non-sensitive rasters.
5. **Near-shore window per cell.** The time interval during which the cell was within a set distance or walking cost of the shoreline. Compute it continuously from the curve and the DEM.
6. Keep discrete slices (500 yr, optionally 250 yr in fast-rise intervals) **only** for flow routing and fetch, which need a full landscape.
7. Run the scenario set:
   - {RM15 west/east-interpolated, west-only, east-only, ICE-6G_C}
   - × {U values}
   - × {modern seafloor, sediment-stripped where chirp control exists}.

   This replaces the flat ±5 m and ±500 yr test, which you can still report. If ICE-6G_C cannot be obtained (its hosts are blocked, §13.3), run the RM15 scenarios only and record the gap in §9.3.

### 6.3 Step 3: restore buried ground

Use this only where island-platform chirp is available (collaboration). See §5.2 for the procedure and §4.5 for the "post-ravinement surface" labeling rule.

Run with and without the correction. Report how many targets change and how many sit in cells **without** sub-bottom control.

### 6.4 Step 4: compute the factors (per slice)

**Fresh water** (keep the paleolakes):

- Mask the paleo-sea as nodata. In pyflwdir, cells next to nodata become outlets.
- Estimate DEM error (RMSE and correlation range) per data-source zone from overlap variograms.
- Run **stochastic depression analysis** (whitebox-workflows `stochastic_depression_analysis`, at least 100 iterations) to get the probability that each cell is in a depression. Measure depth with `depth_in_sink`.
- Call a depression a candidate real lake if:
  - probability ≥ 0.7–0.8;
  - depth > 2–3 × RMSE;
  - area above a minimum;
  - not at a seam;
  - not pockmark-like (small, steep, circular, clustered along faults);
  - not floored in Holocene drape.
- Optionally run Fill–Spill–Merge (Barnes, Callaghan & Wickert 2021, C++) with uncertain paleo-runoff to decide which basins held water.
- Route flow with real basins kept as sinks. Use `pyflwdir.from_dem(..., max_depth=...)`, or `breach_depressions_least_cost(fill=False)` followed by a depth-limited fill.
- **Validate the routing against the published paleochannels** before using it.

**River mouths:** stream cells above an upstream-area threshold that touch the slice's shoreline.

**Shelter and fetch:**

- An in-house numba ray-caster on each slice's land mask at 50–100 m. Cast 36 bearings, each averaged over ±3 sub-rays, capped at d_max. Rays that leave the domain over water are flagged "ocean-exposed".
- The domain must include the paleo-mainland coast so that sheltering by the channel is captured.
- Three indices:
  - unweighted mean fetch. Burrows et al. 2008 found average fetch explained over 50% of the first principal component of rocky-shore community composition, and adding wind data had a negligible effect;
  - a wind-weighted index using modern climatology, as a **sensitivity case only**;
  - swell-window exposure from the NW sector.
- Cross-check about 50 points against `waver::fetch_len_multi` or NOAA WEMo.

**Landforms:**

- geomorphons (whitebox-workflows) and multiscale TPI/BPI.
- Terraces: flat, shoulder or footslope at < ~5° slope near water.
- Knolls: peak, ridge or spur.
- Cliffs: slope > 35–45° with relief > 5–10 m. **Only where resolution is ≤ 5 m**; elsewhere mark "unknown". Per E1 that excludes most of the −80 to −120 m band (only 5% contiguous 4 m data).

**Rocky shore and kelp, tool stone:** blocked until a substrate layer is found (§5.6).

**Distances:** Euclidean (`scipy.ndimage.distance_transform_edt`) and walking cost (`skimage.graph.MCP_Geometric` with a Tobler hiking-function cost).

### 6.5 Step 5: learn what people preferred

1. **Pre-register** 4–6 standardized, mostly linear covariates before looking at cross-validation results. Example: distance to fresh water, distance to the contemporaneous shore, shelter index, terrace/flat class, wetland or estuary proximity, viewshed. Record the choice in `private/`.
2. **Background:** 10⁴–10⁵ points sampled **only from surveyed ground**. Give each background point an age drawn from the kernel density of site calibrated ages, and extract covariates from that age's slice. Presences use the slice nearest their own calibrated age. Sample across each site's age distribution if it is broad.
3. **Main model:** a Bayesian point-process model in PyMC.
   - Likelihood: log L = Σ_presences log λ(x) − Σ_background a_j λ(x_j).
   - Priors: **sign and rank constraints** from published settlement knowledge, or priors elicited from collaborators. Braje has no per-factor weights.
   - Run sensitivity checks with weakly-informative and horseshoe priors.
4. **Benchmarks:**
   - infinitely weighted logistic regression with scikit-learn `LogisticRegression(alpha=…)` and large background weights (Fithian & Hastie 2013 [U]);
   - elapid MaxEnt with `feature_types=['linear']`, `beta_multiplier` 2–4, never the default hinge/product features;
   - **the Braje 2019 baseline re-implemented**;
   - distance-to-shore alone.
5. **Combining across slices:**
   - H(x, t) is defined where the cell is land.
   - **Primary summary:** max over t within 14–8 ka, the project window. 13.5 ka is an acceptable alternative start if justified by first-occupation dates. Record the argmax slice as the target's "time period".
   - **Secondary:** a mean weighted by the cell's near-shore window.
   - Pre-register the choice.
6. Save fitted parameters **only** in `private/`.

### 6.6 Step 6: survival and findability

**Survival S(x):**

- Rate of rise at drowning: faster is better.
- Paleo-fetch at the drowning slice: lower is better.
- Local slope: gentler is better.
- Setting: valley, embayment, lagoon or estuary is better (from routing and chirp).
- Burial thickness where known.
- Ravinement-depth sensitivity band.
- Follow the Belknap & Kraft logic. Keep every component on disk.

**Findability F(x):**

- Depth: diver range under ~40 m; ROV/AUV deeper.
- Burial: thick cover means chirp plus vibracore.
- Data resolution and vintage (from the `source_id` and uncertainty rasters).
- Sub-bottom control present or absent.

### 6.7 Step 7: package targets

1. Score = H × S × F. Threshold at the top q% of eligible submerged area.
2. Label connected components (8-connectivity), drop small ones, and split large ones with a watershed from local maxima (min_distance ~1–2 km).
3. Rank, then keep ≤ 20 with a minimum separation.
4. For each target, record:
   - depth range;
   - drowning-age window and argmax slice;
   - H, S and F separately;
   - top covariates;
   - MESS/AOA flag;
   - sub-bottom status;
   - recommended survey method: multibeam, chirp, vibracore or ROV, by depth and burial. Line-spacing benchmarks: BOEM's 2011 guidance (30 CFR 285, since superseded) capped spacing at 150 m. A 2022–23 Gulf of Mexico study profile cites 300 m in under 60 m of water with chirp. Current 30 CFR 585 spacing is unverified [P].
5. Write to `private/targets.gpkg` **only**.
6. **Weighting sensitivity:** rerun with H^a·S^b·F^c for a, b, c ∈ {0.5, 1, 2} and report how stable the ranking is.

### 6.8 Public outputs and privacy engineering

- Public maps **of model outputs** (habitat classes, scores, targets). Maps of public source data only (bathymetry, data class, survey vintage), with no archaeological or model content, are exempt, e.g. `docs/data-audit/`. The owner is asked to confirm this exemption (§9.1 item 8):
  - show at most coarse habitat (H) classes; never publish findability (F) or the final H×S×F score, which would advertise accessible high-potential places;
  - fixed-origin 5 km UTM grid;
  - max-of-class aggregation;
  - 3–4 ordinal classes;
  - suppress cells that would identify a single small target;
  - a unit test asserts public raster pixel size ≥ 5,000 m.
- A **synthetic demo area** (synthetic DEM, synthetic sites) so the public code runs end to end in CI without private data.
- `.gitignore` (in place now, tested):
  - ignores `private/` anywhere (re-asserted last, so no negation can re-include it), root `/data/`, `/outputs/` and `.snakemake/`;
  - ignores geodata, tabular, model-artifact and PDF formats, except in `public/` and `tests/fixtures/` and the sea-level CSVs in `configs/sealevel/`;
  - ignores `*.local.*` configs and `.env*`.
  - It is a safety net, not a substitute for the pre-commit hook.
- pre-commit:
  - `check-added-large-files`;
  - `detect-private-key`;
  - `nbstripout`;
  - gitleaks (verify the hook id first);
  - a local hook that blocks geodata files outside `public/` and `tests/fixtures/`, and coordinate-like numbers inside the study-area bounding box.
- A CI test that `git ls-files private/` is empty.
- Share private inputs only encrypted (SOPS/age, git-crypt) or through an access-controlled remote. If something leaks: `git-filter-repo`, and tell the data owners.

---

## 7. Validation plan (revised)

| Test | How | Pass mark / report |
|---|---|---|
| Held-out known sites | Spatial CV with **leave-one-cluster-out** (sites clustered at 2–5 km linkage). Also leave-one-island-out, though only about 3 islands makes too few folds. Also buffered leave-one-out. Background is redrawn per fold from training-fold surveyed ground. **Pool held-out predictions across folds.** | Capture at 10% of surveyed land ≥ 50% (Kvamme gain ≥ 0.80). Report: the Clopper–Pearson CI; a **cluster bootstrap** CI (≥ 2,000 draws); a Monte Carlo null (random points in surveyed land); the gain curve over 1–50% of area; the continuous Boyce index as secondary. Avoid AUC as the headline |
| Baseline comparison | The same CV on the **Braje 2019 re-implementation**, plus the **BOEM 2025-032 model** when available, plus distance-to-shore only | Explain where and why they disagree |
| Extrapolation | MESS (Elith et al. 2010) and AOA (Meyer & Pebesma 2021) for every submerged cell relative to the training background | Flag targets outside the training envelope; report the share of targets flagged |
| Space-for-time | Score later sites that sat on their own shoreline (if data are obtainable) | Does the model rank shoreline settings sensibly? |
| Sea-level scenarios | The §6.2 scenario set | Top targets stay in the top 20 across most scenarios; report the persistence matrix |
| Buried-ground correction | With and without, where chirp exists | Number of targets changed; number without control |
| Weighting | H^a·S^b·F^c grid | Rank stability (Kendall τ) |
| Blind underwater test (phase 2) | Shakan Bay, if shared in confidence | Compare against the **surveyed area**, not the whole study area. It is partly circular (found inside a model-guided survey; age taken from the curve). n = 1, so it would pass by chance about 10% of the time. Report it qualitatively |

**Statistics already computed** [V, exact binomial]:

- For n = 20 independent sites, passing needs ≥ 10 sites in the top 10%.
- P(pass | random) = 7.2 × 10⁻⁶.
- The 95% CI for 10/20 is 27–73%.
- Power: 0.59 if the true capture rate is 0.5; 0.98 if it is 0.7.
- 95% CI for 50% capture at other n: n = 10 → 19–81%; n = 30 → 31–69%; n = 50 → 36–64%; n = 100 → 40–60%.
- Clustering makes these too narrow.

Beating chance is easy; showing ≥ 50% is not.

---

## 8. Future experiments

Ordered roughly by dependency. **No-collaboration scope: E0–E5, E6 as a visual reproduction only, and E7 as public island-level counts only.** E6's cross-validation and E8 onward need collaborator data.

| ID | Experiment | Question / hypothesis | Method | Inputs | Success metric | Needs |
|---|---|---|---|---|---|---|
| **E0** | Read the unread key documents | What does BOEM 2025-032's model do (variables, weights, validation, state-waters coverage, sea-level curve, uplift, site table, data release, confidentiality, survey recommendations)? Does our novelty claim survive? | Download, run `pdftotext -layout`, and grep for the terms listed in `docs/research/2026-12-19/08-gap-boem-2025-032.md`. Also read RM15, Gusick 2022, Laws 2020, Clark 2014, the NOAA OE report (IR 66950) and the p3k14c download page and codebook | PDFs | Every [P]/[U] item in §9.3 tied to BOEM or the sea level resolved | Network access (§13.3) |
| **E1** | Data availability audit | Is the shelf out to −120 m covered by modern multibeam? What datum is NCCOS? What quality level and cell size is the 2023–24 lidar? | Intersect the BlueTopo tile scheme with the area of interest. Tabulate the RAT (`survey_date`, `bathy_coverage`, resolution). Read the NCCOS 0304093 and InPort 80274 metadata. Query NAMSS for platform lines | Public | A coverage table in `docs/`. **BlueTopo part done** (`docs/data-audit/bluetopo-coverage.md`); NCCOS, lidar, NAMSS and CUDEM still open | NCEI and USGS access (the S3 bucket is reachable) |
| **E2** | Merged surface v0 | Can we build a seamless DEM without seam-induced artifacts? | §6.1 | E1 | Seam QA passes; the source/uncertainty/vintage rasters exist | E1 |
| **E3** | Sea-level curves and acceptance checks | Do RM15 (digitized) and ICE-6G_C, with the uplift scenarios, reproduce ~2,147 km² at 20 ka, separation about 11 ka, and the 104 m shoreline? How far apart are they at 11.7 ka? | §6.2 | E0 (RM15 PDF), E2 | Checks within tolerance; a documented model offset | E0, E2 |
| **E4** | Paleodrainage and lake detection | Do routed channels match published paleochannels? Which depressions are real? | §6.4 hydrology. Stochastic depression analysis per data zone; seep masking | E2, E3 | Overlap with mapped channels (traces through collaboration, or digitized from published figures **into private/ only**); depression counts by class | E2, E3 |
| **E5** | **Synthetic-site recovery test** | Does the whole pipeline (time-matched background, CV, metrics, target extraction) recover a known truth? | Simulate an inhomogeneous point process with chosen coefficients over the real island landscapes, restricted to a synthetic survey mask. Fit, cross-validate and evaluate. Repeat ≥ 100 times with clustering on and off. Keep synthetic points on the real landscape out of `public/` | Public layers only | Coefficient recovery, calibration of the CIs, power at realistic n (run locally). A reduced version on a synthetic DEM in `tests/fixtures/` is the public CI demo (§6.8) | E2–E4 |
| **E6** | Braje 2019 baseline re-implementation | Can we reproduce Fig. 3 qualitatively? | §4.4 parameters. Use the digitized RM15 curves (same Clark/Mitrovica family) at 1 ka steps from 19 ka as the stand-in for Clark 2014, and note the substitution | E2, E3, E4 | Visual match now; the same CV as our model later (needs E8) | E2–E4 |
| **E7** | Training-site list from literature | How many sites by age cutoff and dating basis? | Compile trinomial, island, dating basis and ¹⁴C lab numbers from Braje 2019, Gusick & Erlandson 2019, BOEM 2025-032 and Erlandson et al. 2011/2019/2020. Setting details and any locality group go in the private table only. True cluster IDs are assigned in E8 from collaborator coordinates. **No coordinates in the public repo** | Literature | A count table (public, island level); the full table in the private store | E0 |
| **E8** | Model fitting and spatial CV | Does a fitted model beat the baselines on held-out clusters? | §6.5, §7 | Site coordinates and surveyed-ground polygons | Capture@10% CI excludes the baseline's; gain ≥ 0.80 | **Collaboration** |
| **E9** | Extrapolation mapping | What share of the submerged shelf lies outside the training envelope? | MESS/AOA | E8 | A map plus a share of targets flagged | E8 |
| **E10** | Space-for-time | Do shoreline-adjacent later sites score high? | Score mid- and late-Holocene shoreline sites | Site records | Capture rate on the analog set | Collaboration, **consultation** for villages |
| **E11** | Survival sensitivity | How sensitive are targets to ravinement depth and to the rise-rate weighting? | §6.6 grid | E3, E4 | Rank stability | E3, E4 |
| **E12** | Buried-ground correction | Do targets move when the ravinement surface is used? | §6.3 | Chirp picks | Number of targets changed | Collaboration |
| **E13** | Sea-level robustness | Are targets stable across the scenario set? | §6.2 item 7 | E3, E8 | Persistence matrix | E3, E8 |
| **E14** | Layer weighting | How sensitive is the ranking to H/S/F exponents? | §6.7 item 6 | E8, E11 | Kendall τ | E8, E11 |
| **E15** | SE Alaska feasibility (phase 2) | Is Prince of Wales feasible? | BlueTopo RAT audit; Baichtal 2021 curve fit; Lesnek ice masks; Monteleone model review; SHI contact | Public plus partnership | A go/no-go memo | Owner decision |

---

## 9. Decisions and open questions

### 9.1 Owner decisions (with recommendations)

1. **Approach the Braje / Maloney / Gusick group before building?** **Yes; this is the go/no-go.**
   - Read BOEM 2025-032 first, so the pitch says exactly what this adds: fitted model, held-out calibration, survival and findability layers, open code.
   - Contact Gusick (NHM LA) and Maloney (SDSU) as the active field PIs, and Braje (UO MNCH) as the model lead, optionally with David Ball (BOEM). Institutional pages only.
   - Offer to work under their data agreements and tribal-partnership framework.
   - Agree up front on authorship, data custody and "no target leaves the team without tribal and agency review".
   - **If they decline:** build only the public-data pipeline with synthetic validation (E1–E6), and **produce no targets**.
2. **State site records or published sites?** Site records, through a qualified collaborator. Published sites cannot train the model.
3. **Southeast Alaska now or later?** Phase 2:
   - harder sea-level history (forebulge, ice masks);
   - unknown bathymetry coverage;
   - the blind test is n = 1, partly circular, and needs confidential sharing;
   - partnership with Monteleone and SHI needed.
4. **Publish the method openly?** Yes, with a synthetic demo, but **never** the fitted parameters or private configs.
5. **New: this repository is public.** Either make it private, or keep it public and enforce §10 strictly. Recommendation: keep code public, keep anything sensitive out of git entirely, and consider a separate private repo or storage for collaboration data.
6. **New: network access for agents.** Allow the hosts in §13.3, or download the key PDFs for the agent.
7. **New: durable private store.** Git-ignored `private/` in a cloud container is wiped on reset. Options:
   - (a) a separate **private** GitHub repo checked out at `./private`, the simplest;
   - (b) SOPS/age-encrypted files committed under a dedicated folder;
   - (c) owner-managed cloud storage.

   Recommendation: (a). Until this is decided, confidential material should not be collected.
8. **New: confirm the map-rule scope.** Agents may publish fine-resolution maps of **public source data only** (bathymetry, data class, survey vintage; e.g. `docs/data-audit/`), while the ≥5 km rule stays for anything derived from site data or model scores. This exemption was added by an agent in session 3, so it needs your sign-off. If you decline, remove the PNGs under `docs/data-audit/bluetopo/` and restore the stricter wording.

### 9.2 Technical decisions already taken in this document (revisit if evidence changes)

- A GIA curve plus low uplift. Chaytor's rate is never applied to GIA curves.
- Per-cell time of drowning, with slices used only for routing and fetch.
- Three separate component layers, reported separately.
- Sign/rank or elicited priors, not "Braje weights".
- Leave-one-cluster-out CV with pooled metrics and a cluster bootstrap.
- BlueTopo + NCCOS + CoNED + lidar as the surface. CSMP is not used for the islands.
- "Post-ravinement surface" naming; valley fills are targets.

### 9.3 Open technical questions

**Answer from BOEM 2025-032:**

- Model variables, weights, fitting, resolution and time slices.
- State-waters coverage and validation.
- Definition and dating breakdown of the 102 sites.
- Adopted sea-level curve, LGM value and uplift.
- The "22–90 m" vs "28–104 m" paleoshoreline depths. The 22–90 m figure comes from one bathymetry-agent snippet that the gap follow-up could not reproduce; it may conflate Chaytor's 90 m LGM shoreline.
- Core results: paleosol ages, ΔR, any cultural material.
- Data release and archive IDs.
- Confidentiality handling.
- Survey recommendations.
- Why BOEM pages show PC-14-04 "completed 2021" when the report is dated 2025.

**Answer from Reeder-Myers 2015:**

- Ice and Earth model.
- West and east curve locations.
- Numeric values.
- Whether uplift is included.
- Its value at 11.7 ka versus −60 ± 5.

**Other:**

- The age that Braje 2019's "−55 to −65 m Terminal Pleistocene" refers to.
- Which curves Laws 2020 compared against.
- Chaytor's eustatic baseline and exact rate.
- West–east uplift variation (Muhs 2024).
- Any 3-D GIA prediction for southern California.
- Where the spec's "~20 sites" comes from in Gusick 2022.
- Gusick 2022 core area: sources disagree between near western Santa Cruz Island / Santa Cruz Passage and the Santa Cruz–Anacapa passage.
- Data and spatial checks:
  - ~~BlueTopo coverage and vintages around each island~~ (done, E1). New: confirm the native resolution of `.upsampled` cells, likely 8–16 m, from the NOAA survey metadata or the NBS documentation;
  - the NCCOS datum;
  - CUDEM coverage;
  - quality level, cell size and datum of the 2023–24 lidar;
  - VDatum validity in island waters.
- Archives of the 2016–2025 chirp, electromagnetic and core data (NCEI, MGDS, R2R cruise IDs).
- Island-shelf substrate layer.
- Surveyed-ground polygons.
- Tool-stone outcrops.
- CHRIS Information Center assignment, forms and fees; NPS ASMIS data-sharing route; the tDAR true-coordinate process; the meaning of p3k14c `LocAccuracy` 0.
- Legal citations (§10.3) all need checking against the current text.
- Southeast Alaska: the "176 m" source; Monteleone's factors; any peer-reviewed weir paper; Baichtal 2021 supplementary data; consultation partners for Shakan Bay.

---

## 10. Confidentiality, ethics and law: hard rules

### 10.1 Hard rules for any agent working in this repo

1. **This repository is public.** Anything committed is published, even if deleted later.
2. **Never commit:**
   - coordinates, or locality descriptions finer than island level, for any archaeological site. This includes setting details, distances or depths that, combined with public bathymetry or maps, would narrow a site's location. There are two narrow exceptions, neither to be extended:
     - published *submerged regional paleolandscapes* at channel scale, e.g. Braje 2019's "Crescent Bay" / Santa Cruz Channel;
     - precedent finds that their stewards have publicized at a named-bay level (the Shakan Bay weir, as publicized by NOAA and SHI). Cite them as published and add nothing finer;
   - survey polygons;
   - target locations or target maps finer than 5 km;
   - fitted model parameters;
   - private configs;
   - data received under any agreement.

   These go in git-ignored `private/`, or outside the repo.
3. Do not digitize site locations from published figures into the repo.
4. Public maps of model outputs (habitat classes, scores, targets) use a fixed-origin ≥ 5 km grid with ordinal classes only, and never show findability or the final combined score (§6.8). Maps of public source data only (bathymetry, data class, survey vintage), with no archaeological or model information, are exempt, pending the owner's confirmation (§9.1 item 8).
5. No fieldwork, site visits or seabed disturbance. This is a desk project.
6. Consultation comes before targets go beyond the research team (§10.4).
7. If something sensitive is committed: stop, tell the owner, purge with `git-filter-repo`, and notify the data owners. Assume it has already been copied.

### 10.2 Why these rules exist

- Site locations are protected by federal and state rules and by data-use agreements.
- Derived products (models trained on confidential locations) inherit those terms.
- Professional ethics apply: the SAA *Principles of Archaeological Ethics* and the CARE principles for Indigenous data governance.

### 10.3 Legal summary

This is not legal advice. Everything here is from memory and must be verified against current text [U].

- **ARPA, 16 U.S.C. § 470hh.** Federal agencies may not release information on the nature and location of archaeological resources needing a permit unless the land manager finds disclosure furthers ARPA's purposes and creates no risk of harm. It binds agencies, not private researchers. ARPA's "public lands" excludes the OCS. Agency-held information on sanctuary resources may still be covered because a sanctuary permit is required. Implementing rules: 43 CFR 7.18 and 36 CFR 296.18.
- **NHPA § 304, 54 U.S.C. § 307103.** Agencies withhold the location of *historic properties* (listed or eligible) when disclosure risks harm. A modeled target is not a historic property until identified.
- **California Public Records Act exemption** for archaeological site records: former Gov. Code § 6254.10, believed recodified as **§ 7927.005** from 2023. Public Resources Code § 6313: the State Lands Commission holds title to archaeological resources on state submerged lands; disturbing them requires a permit.
- **Channel Islands National Marine Sanctuary:** 15 CFR Part 922 Subpart G. It prohibits moving or injuring historical resources (which include prehistoric ones) and seabed disturbance without a permit. The boundary is about 6 nmi.
- **Channel Islands National Park:** includes waters within 1 nmi; 36 CFR 2.1; NPS research permits. Seabed title near Anacapa may be federal (*United States v. California*, 1978).
- **Beyond the sanctuary boundary (about 6 nmi), on the OCS:** ARPA is believed not to apply; federal review is believed to arise mainly through NHPA § 106 for federal undertakings [U]. BOEM treats ancient submerged landform features as potential historic properties. Tribal, agency and professional obligations still apply. This is not permission to disturb anything; this project does no fieldwork.
- **Is a modeled target legally protected?** Probably not by statute. It **is** bound by the data-use agreements covering its training data, by tribal agreements and by professional ethics. Treat it as confidential.

### 10.4 Descendant communities

- **Channel Islands: Chumash homelands.**
  - The Santa Ynez Band of Chumash Indians is the federally recognized tribe. The Maloney/Gusick group already partners with it (late-2025 cruise).
  - Other Chumash bands and organizations (not federally recognized) are active in heritage matters. Ask the California Native American Heritage Commission (NAHC) for a Sacred Lands File check and a tribal contact list.
  - CINMS and the park have Chumash advisory structures; their status in 2026 is unverified.
  - **Route:** through the collaborators' existing partnership. Agree on data governance (what the tribe receives, veto over publication).
  - **Ethnohistoric village locations** may be used only with consultation.
- **Southeast Alaska:** Tlingit and Haida. Contacts: Sealaska Heritage Institute; Central Council of the Tlingit & Haida Indian Tribes; local tribes on Prince of Wales Island (Craig, Klawock, Hydaburg, Kasaan [U]).

---

## 11. Risks

| Risk | Early signal | Fallback |
|---|---|---|
| BOEM 2025-032 already does what we planned | E0 shows a fitted, validated model | Reposition as an independent validation or extension (survival/findability, open code), or stop |
| Collaboration declined | No reply or a "no" | Public-data pipeline plus synthetic validation only; **no targets** |
| No site coordinates or survey polygons | No data agreement | Same as above. Coarse published lists cannot fit the model |
| Sea-level curve wrong or numbers unobtainable | E3 checks fail; RM15 not digitizable | ICE-6G_C scenario plus wide bands; report targets as depth bands |
| Too few independent clusters | CV results swing between folds; wide bootstrap CIs | Fewer covariates, stronger priors, expert-elicited model; qualitative targets |
| Extrapolation dominates | Most of the shelf is outside MESS/AOA | Report targets as "settings analogous to X" with explicit caveats; prioritize space-for-time tests |
| No island-shelf substrate layer | §5.6 search fails | Drop rocky-shore factors, or use backscatter proxies |
| Buried ground unmapped | No chirp over a target | Flag "needs sub-bottom survey" |
| Seam or seep artifacts produce fake lakes or channels | E4 QA | Mask, raise the probability threshold, validate against mapped paleochannels |
| Confidential data leak through the public repo | Any sensitive file in `git ls-files` | §10.1 rule 7; consider making the repo private |
| Confidential working files lost on container reset | `private/` empty after a new session | A durable private store (§9.1 item 7) |
| Sandbox cannot reach data hosts | Downloads fail | Ask the owner to update the environment's network settings, or to provide files |

---

## 12. Revised milestones

| Phase | Content | Blocking dependencies |
|---|---|---|
| **Week 0** | Network access; read BOEM 2025-032 and the sea-level papers (E0); outreach decision and pitch; repo hygiene (pre-commit hook, decision on visibility, durable private store) | Owner |
| Week 1 | E1 data audit; E2 merged surface; E3 sea-level curves and acceptance checks | Network |
| Week 2 | E4 hydrology and lakes; E5 synthetic-site test; E6 Braje baseline (visual only); E7 site list (public counts only) | E1–E3 |
| Week 3+ | E8–E14 once collaborators provide site and survey data | **Collaboration** |
| Week 4+ | Draft targets, then archaeologist and tribal review, then revision | E8–E14 |

The spec's four-week plan assumed data access from day one. Without collaboration, stop after week 2 deliverables, with no targets.

---

## 13. Environment and tooling notes for agents

### 13.1 Sandbox facts (Claude Code cloud sessions)

- The container is **ephemeral**. Only what is pushed to GitHub survives. The scratchpad is not durable.
- Development branch for agent work: `claude/eager-meitner-lmdnws`. The default branch on GitHub is `main`, which had no commits as of this writing.
- Python 3.13 is installed. **numpy only**; the geospatial stack is not installed (§6.0). `pdftotext` is available.
- **A plain virtualenv works for raster work** [V, 2026-12-19]. The rasterio 1.5.2 and pyogrio wheels bundle GDAL 3.12, so `python3 -m venv … && pip install rasterio pyogrio geopandas scipy matplotlib` is enough to run `scripts/bluetopo_audit.py`. Conda is needed only for the `osgeo` bindings.
- **No conda, mamba or micromamba binary is installed.** `noaabathymetry` needs the GDAL Python bindings (`osgeo`), which pip cannot supply without system GDAL. `conda.anaconda.org` was reachable on 2026-12-19. The miniforge installer on GitHub and `micro.mamba.pm` were refused. One route: fetch the conda-forge `micromamba` package from conda.anaconda.org and extract the binary; otherwise ask for `github.com` and `objects.githubusercontent.com` to be allowed. The first environment task is to commit `environment.yml` plus a lock file.
- WebFetch could not resolve most hosts, and curl through the proxy returned 403 for non-allowlisted hosts.

### 13.2 What worked

- WebSearch, with a shared per-turn budget of about 200 calls across all agents.
- PyPI (package metadata and wheels).
- `storage.googleapis.com`: the Braje 2019 publisher PDF.
- `noaa-ocs-nationalbathymetry-pds.s3.amazonaws.com` (BlueTopo) and `noaa-nos-coastal-lidar-pds.s3.amazonaws.com` (Digital Coast lidar and CoNED): HTTP 200 on 2026-12-19.
- `conda.anaconda.org`: reachable.

### 13.3 Hosts that were blocked and are needed

Ask the owner to allow these in the environment's network settings (Claude Code on the web: environment settings, network access):

- **USGS:** `www.usgs.gov`, `pubs.usgs.gov`, `www.sciencebase.gov`, `cmgds.marine.usgs.gov`, `walrus.wr.usgs.gov`
- **NOAA:** `www.ncei.noaa.gov`, `www.ngdc.noaa.gov`, `data.ngdc.noaa.gov`, `repository.library.noaa.gov`, `oceanexplorer.noaa.gov`, `tidesandcurrents.noaa.gov`, `vdatum.noaa.gov`, `coast.noaa.gov`, `nauticalcharts.noaa.gov`, `www.fisheries.noaa.gov`
- **BOEM and government:** `espis.boem.gov`, `www.boem.gov`, `www.govinfo.gov`, `tethys.pnnl.gov`
- **Papers:** `digitalcommons.unl.edu`, `ir.library.oregonstate.edu`, `www.frontiersin.org`, `pmc.ncbi.nlm.nih.gov`, `journals.plos.org`, `openquaternary.com`, `reference-global.com`, `doi.org`, `api.crossref.org`, `core.ac.uk`, `doaj.org`, `www.nature.com`, `www.cambridge.org`, `pubs.geoscienceworld.org`, `www.glyfac.buffalo.edu`, `journals.ub.uni-heidelberg.de`
- **Institutions and news:** `www.sdsu.edu`, `earth.sdsu.edu`, `www.uaa.alaska.edu`, `mnch.uoregon.edu`, `nhm.org`, `www.nsf.gov`, `catalog.data.gov`
- **ICE-6G_C:** `wiki.lsce.ipsl.fr` (refused on 2026-12-19) and the University of Toronto host of Peltier's data page (confirm the hostname)
- **Other data:** `www.gmrt.org`, `portal.opentopography.org`, `apps.nationalmap.gov`, `tnmaccess.nationalmap.gov`, `www.p3k14c.org`, `core.tdar.org`, `xronos.ch`
- **Law and agencies:** `www.law.cornell.edu`, `www.ecfr.gov`, `leginfo.legislature.ca.gov`, `ohp.parks.ca.gov`, `www.nps.gov`
- **Tooling:** `cloud.r-project.org` (CRAN), `github.com`, `objects.githubusercontent.com`, GitHub API

### 13.4 Practical tips

- Put downloads in their own fresh directory. Run Python on them with `python -I`.
- Use `pdftotext -layout` and grep, as listed in the 08-gap file, to extract from long reports.
- The detailed procedures with exact function signatures are in `docs/research/2026-12-19/06-methods-tooling.md` (P0–P9) and `01-…`/`02-…` (data downloads).

---

## 14. Glossary

| Term | Meaning |
|---|---|
| **cal BP** | Calibrated years before present (1950). All ages here are cal BP unless marked ¹⁴C |
| **Santarosae** | The single paleo-island formed by the northern Channel Islands at low sea level |
| **Paleocoastal** | Channel Islands term for the Terminal Pleistocene–Early Holocene coastal occupation, about 13,000–8,000 cal BP |
| **CIB point, crescent** | Channel Island Barbed point and chipped-stone crescent: diagnostic Paleocoastal artifacts, used to date sites without ¹⁴C |
| **LGM** | Last Glacial Maximum; the local lowstand here is about 20 ka |
| **RSL** | Relative sea level: sea level relative to present land at a place, including GIA and tectonics |
| **GIA** | Glacial isostatic adjustment: Earth deformation and gravity changes from ice-sheet loading and unloading; makes RSL differ by place |
| **Eustatic / ice-equivalent sea level** | The global mean change from ice volume alone |
| **MWP-1A / 1B** | Meltwater pulses: rapid sea-level rises at about 14.6 and about 11.3 ka |
| **Transgression; ravinement surface** | The sea advancing over land as it rises. The erosional surface the surf zone cuts during transgression |
| **Paleosol** | A buried ancient soil |
| **Chirp / sub-bottom profiler** | A high-frequency seismic sonar imaging the top tens of meters of sediment at decimeter resolution |
| **MCS** | Multichannel seismic. Industry airgun data that resolves deep structure, not the shallow subsurface |
| **Vibracore** | A sediment core taken by vibrating a tube into the seabed (4.5 m tubes here) |
| **CSEM** | Controlled-source electromagnetics: images seabed electrical properties |
| **BlueTopo** | NOAA's national best-available bathymetry compilation |
| **CSMP** | California Seafloor Mapping Program (state waters, 0–3 nmi) |
| **NAMSS** | National Archive of Marine Seismic Surveys (USGS/BOEM) |
| **CINMS** | Channel Islands National Marine Sanctuary |
| **OCS** | Outer Continental Shelf: federal seabed beyond 3 nmi |
| **ΔR** | Local marine radiocarbon reservoir offset, relative to the global marine calibration curve (Marine20) |
| **Presence-background / IWLR / MaxEnt** | Models comparing known-site locations with available locations. MaxEnt ≈ infinitely weighted logistic regression ≈ Poisson point process |
| **Target-group background** | Sampling background with the same survey bias as the presences |
| **Spatial CV** | Cross-validation with spatially separated folds, to avoid leakage between nearby points |
| **Kvamme gain** | 1 − (% area / % sites) in a high-probability zone. 0.8 equals 10% of area holding 50% of sites |
| **Boyce index** | A presence-only evaluation: correlation of the predicted-to-expected ratio with score |
| **MESS / AOA** | Multivariate environmental similarity surface; area of applicability. Both flag extrapolation |
| **Stochastic depression analysis** | Monte Carlo test of whether DEM depressions are real given DEM error |
| **Fetch** | The open-water distance over which wind builds waves; a proxy for exposure |
| **H, S, F** | Habitat suitability, survival (preservation), findability: the three layers of the final score |

---

## 15. References

Tags show verification status. **Full URLs for nearly every item are in `docs/research/2026-12-19/`.**

**Core: this shelf**

- Braje, T.J., Maloney, J.M., Gusick, A.E., Erlandson, J.M., Nyers, A., Davis, L., Gill, K.M., Reeder-Myers, L., Ball, D. 2019. Working from the Known to the Unknown: Linking the Subaerial Archaeology and the Submerged Landscapes of Santarosae Island, Alta California, USA. *Open Quaternary* 5:10, 1–15. DOI 10.5334/oq.66. [V]
- Braje, T.J., Maloney, J., Davis, L., Driscoll, N., Dugan, J., Erlandson, J.M., Gusick, A., Klotsko, S., Laws, A., Miller, R., Nyers, A., Page, H., Reeder-Myers, L. 2025. *Archaeological and Biological Assessment of Submerged Landforms off the Pacific Coast of California and Oregon, USA.* OCS Study BOEM 2025-032 (PC-14-04). Author order from the catalog. [P]
- Braje, T.J. et al. 2022. Re-evaluating terminal Pleistocene and Early Holocene settlement patterns with Chirp subbottom data… *World Archaeology* 54(1). DOI 10.1080/00438243.2022.2077825. [P]
- Gusick, A.E., Maloney, J., Braje, T.J., et al. 2022. Soils and terrestrial sediments on the seafloor… *Frontiers in Earth Science* 10:941911. DOI 10.3389/feart.2022.941911. [P]
- Laws, A.W., Maloney, J.M., Klotsko, S., Gusick, A.E., Braje, T.J., Ball, D. 2020. Submerged paleoshoreline mapping using high-resolution Chirp sub-bottom data, Northern Channel Islands platform… *Quaternary Research* 93:1–22. DOI 10.1017/qua.2019.34. [P]
- Reeder-Myers, L., Erlandson, J.M., Muhs, D.R., Rick, T.C. 2015. Sea level, paleogeography, and archeology on California's Northern Channel Islands. *Quaternary Research* 83(2):263–272. DOI 10.1016/j.yqres.2015.01.002. [P]
- Erlandson, J.M. et al. 2011. Paleoindian seafaring, maritime technologies, and coastal foraging on California's Channel Islands. *Science* 331:1181–1185. [P]
- Erlandson, J.M. et al. 2020. Maritime Paleoindian technology… ~11,700 year old Paleocoastal site… *PLOS ONE* 15(9):e0238866. [P]
- Gusick, A.E., Erlandson, J.M. 2019. Paleocoastal landscapes, marginality, and early human settlement of the California Islands. In *An Archaeology of Abundance*, UP Florida, 59–97. [P]
- Gusick, A. 2024. Final Report, NOAA Ocean Exploration NA20OAR0110428. NOAA IR 66950, DOI 10.25923/60g0-2224. [P]
- ICF International, SEARCH, Davis Geoarchaeological Research. 2013. *Inventory and Analysis of Coastal and Submerged Archaeological Site Occurrence on the Pacific OCS.* OCS Study BOEM 2013-0115. [P]
- Watts, J., Fulfrost, B., Erlandson, J. 2011. Searching for Santarosae… In *Trekking the Shore*, Springer. [P]

**Sea level and tectonics**

- Clark, J., Mitrovica, J.X., Alder, J. 2014. *J. Archaeol. Sci.* 52:12–23. DOI 10.1016/j.jas.2014.07.030. [P citation]
- Muhs, D.R. et al. 2014. Coastal tectonics on the eastern margin of the Pacific Rim… Channel Islands National Park. *Quaternary Science Reviews*. [P]; vol. 105, pp. 209–238 [U]
- Muhs, D.R. 2024. A tale of two islands… *J. Quaternary Science*. DOI 10.1002/jqs.3581. [P]
- Chaytor, J.D., Goldfinger, C., Meiner, M.A., Huftile, G.J., Romsos, C.G., Legg, M.R. 2008. *GSA Bulletin* 120(7–8):1053–1071. DOI 10.1130/B26316.1. [P]
- Pinter, N., Sorlien, C.C., Scott, A.T. 2003. Fault-related fold growth and isostatic subsidence, California Channel Islands. *American Journal of Science*. [P]
- Yousefi, M., Milne, G.A., Love, R., Tarasov, L. 2018. *QSR* 193:288–311. [P]
- Reynolds, L.C., Simms, A.R. 2015. *QSR* 126:57–66. [P]
- Clark, J. et al. 2022. Coastal paleogeography of the Pacific Northwest… 3-D Earth structure. *Quaternary International*. [P]
- Lambeck, K. et al. 2014. *PNAS* 111(43):15296–15303. [P citation; numbers U]

**Preservation and submerged-landscape method**

- Belknap, D.F., Kraft, J.C. 1981. *Marine Geology* (vol. 42 vs 41 unsettled). [P]
- Bailey, G.N., Flemming, N.C. 2008. *QSR* 27:2153–2165. [P]
- Cattaneo, A., Steel, R.J. 2003. *Earth-Science Reviews* 62:187–228. [P]
- Zecchin, M., Caffau, M. 2019. *Earth-Science Reviews* 188:210–239. [P]
- Cook Hale, J., Benjamin, J., et al. 2021. *QSR* 258:106867. [P]
- Flocks, J., Forde, A., Bosse, S. 2023. USGS Techniques and Methods 2-E4. DOI 10.3133/tm2E4. [P]
- Kluesner, J. et al. 2024. NAMSS web portal… *Perspectives of Earth and Space Scientists*. DOI 10.1029/2023CN000229. [P]
- Wong, F.L., Phillips, E.L., Johnson, S.Y., Sliter, R.W. 2012. USGS OFR 2012-1161. [P]

**Statistics and modelling** (citations mostly [U] this session; DOIs in 06-methods-tooling.md)

- Fithian & Hastie 2013; Warton & Shepherd 2010; Renner et al. 2015; Phillips et al. 2009 and 2017; Valavi et al. 2019 and 2022; Elith et al. 2010 (MESS); Meyer & Pebesma 2021 (AOA); Hirzel et al. 2006 (Boyce); Kvamme 1988; Roberts et al. 2017; Lindsay & Creed 2005; Barnes, Callaghan & Wickert 2021 (Fill–Spill–Merge, *ESurf* 9:105–121 [P]); Burrows et al. 2008 (*MEPS* 353:1–12 [P]).

**Southeast Alaska and Haida Gwaii**

- Baichtal, J.F. et al. 2021. *Geosphere*. DOI 10.1130/GES02359.1. [P]
- Lesnek, A.J. et al. 2018. *Science Advances* 4:eaar5040. [P]
- Monteleone, K.R.B. 2013. *Lost Worlds…* PhD, UNM. 2019. *Uncovering Submerged Landscapes*, BAR S2917. [P]
- Dixon, E.J., Monteleone, K. 2014. DOI 10.1007/978-1-4614-9635-9_6. [V]
- Fedje, D.W., Josenhans, H. 2000. *Geology* 28:99–102. [P]
- Josenhans, H. et al. 1997. *Science* 277:71–74. [V citation]
- Shugar, D.H. et al. 2014. *QSR* 97:170–192. [P]

**Data**

- p3k14c: Bird, D. et al. 2022. *Scientific Data* 9:27 [U]; obfuscation [P].
- BlueTopo / `noaabathymetry` [V package].
- NCCOS NCEI 0304093 [P].
- CoNED, DOI 10.5066/P9UZIYI8 [P].
- USGS DOIs 10.5066/F7S46Q1J and 10.5066/F78G8HVC [P].
- USGS DS 781 [P].

---

## 16. File map and changelog

### 16.1 Files

| Path | What |
|---|---|
| `HANDOFF.md` | This document: the source of truth for status and plans |
| `scripts/bluetopo_audit.py` | E1: BlueTopo coverage, data-class and vintage audit (public data) |
| `docs/data-audit/bluetopo-coverage.md`, `docs/data-audit/bluetopo/` | E1 results: report, `summary.json`, maps |
| `README.md` | Short pointer |
| `CLAUDE.md` | Rules for coding agents (auto-loaded by Claude Code) |
| `.gitignore` | Keeps private data, raw data and outputs out of git |
| `docs/original-spec.md` | The owner's original spec, verbatim (Oct 15, 2026) |
| `docs/research/session-1-review-notes.md` | Notes behind the session-1 review |
| `docs/research/2026-12-19/README.md` | Index of the research notes and known errata |
| `docs/research/2026-12-19/01…10-*.md` | Raw research findings, per dimension, with sources and procedures (audited for sub-island site detail, 2026-12-19) |

### 16.2 Changelog

- **2026-10-15:** session 1. Spec reviewed (in chat).
- **2026-12-19:** session 2.
  - Spec archived.
  - Research pass: seven dimensions, a critique and two gap follow-ups.
  - This handoff written, then adversarially reviewed (cold-start, fact-check, confidentiality) and corrected.
  - `README.md`, `CLAUDE.md` and `.gitignore` added.
  - First commit pushed to `claude/eager-meitner-lmdnws`.
- **2026-12-19 (session 3):**
  - E1 BlueTopo audit run: script, report, summary and maps.
  - An independent native-resolution recomputation caught a 16 m resampling bias in the class split. The script was changed to count natively; the final numbers agree with the independent check to within ~1 km² per class.
  - A second review fixed the uplift sign in the area check, the `bathy_coverage` semantics and several smaller items.
  - HANDOFF §0, §2, §3.2, §5.1, §6.1, §6.4, §6.8, §8, §9.1, §9.3, §10.1, §13 and §16.1 updated.
  - Map rule: the 5 km limit now applies to model-output maps. Public-source-data maps are exempt, **pending owner confirmation** (§9.1 item 8). This is mirrored in CLAUDE.md.

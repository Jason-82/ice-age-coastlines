# Research pass, 2026-12-19: raw findings

These are the raw outputs of a multi-agent research pass run to prepare [`HANDOFF.md`](../../../HANDOFF.md). Each file lists findings with a verdict (confirmed / partially_confirmed / corrected / unverified / new_information), a confidence level and source URLs. Each also has step-by-step procedures, the pages that could not be reached, and open questions.

**`HANDOFF.md` is authoritative.** Where these notes disagree with it, follow `HANDOFF.md`. The notes were written by separate agents that could not see each other's work, so they contradict each other in places. Those contradictions are listed in `10-completeness-critique.md` and handled in `HANDOFF.md`.

Before committing to this public repo, the notes were audited for archaeological-site detail finer than island level, and that detail was removed. Keep it that way (`HANDOFF.md` §10.1).

| File | Dimension |
|---|---|
| `01-bathymetry-elevation-data.md` | Bathymetry, onshore elevation, datums, download procedures |
| `02-subsurface-seismic-preservation.md` | NAMSS, high-resolution seismic, sediment thickness, ravinement, preservation literature, seeps, BOEM studies |
| `03-sea-level-tectonics-paleogeography.md` | Reeder-Myers 2015, Clark 2014, uplift rates, ICE-6G_C, paleogeography, ΔR |
| `04-archaeology-sites-data-access.md` | Braje 2019 (read in full), site counts, named sites (island level), p3k14c, CHRIS/NPS access, evaluation statistics |
| `05-research-landscape-ethics-law.md` | Collaborators, NOAA OE expeditions, BOEM studies, law (all from memory, unverified), descendant communities |
| `06-methods-tooling.md` | Python and R tooling verified from PyPI and package source; procedures P0–P9 |
| `07-southeast-alaska.md` | Shakan Bay, Monteleone model, Southeast Alaska sea level, Haida Gwaii |
| `08-gap-boem-2025-032.md` | Follow-up: what is known about BOEM OCS Study 2025-032 (not read in full) |
| `09-gap-sea-level-curve.md` | Follow-up: which sea-level curve and uplift combinations are consistent |
| `10-completeness-critique.md` | Contradictions, gaps and weakly sourced claims across 01–09 |

## Known errata (superseded by HANDOFF.md)

- **Site count.** `06-methods-tooling.md` P5 assumes "~20 sites". Published counts are about 100 (Braje 2019) or 102 (BOEM 2025-032). See HANDOFF §4.3.
- **Model setup.** In `06` P5, "3–5 covariates" becomes 4–6, and "priors centred on the Braje expert weights" is not possible per factor; use sign/rank or elicited priors (HANDOFF §3.3, §6.5). The P9 `coast-sites/` layout is replaced by HANDOFF §6.0.
- **CSMP coverage.** `06` P1 and P4 assume CSMP data around the islands (merge priority, 3-nmi seam, CSMP rock substrate). None exists for the islands (HANDOFF §5.1, §6.1).
- **Braje 2019 buffer.** `04` (re-implementation step 2) omits the extra 200 m inland coastline buffer that Braje 2019 adds in place of headlands. HANDOFF §4.4 follows the full text.
- **Fault orientation.** `03` calls the Santa Cruz Island fault E–W. Braje 2019 says it strikes NW–SE (the Santa Rosa Island fault is E–W).
- **Chaytor rate.** `03` cites Chaytor et al. 2008 as 1.44 ± 0.46 mm/yr. The published abstract snippet gives 1.50 ± 0.59 mm/yr (`09`).
- **Uplift sources.** `03` credits the 0.12–0.20 m/ka uplift range to Muhs 2014. Braje 2019 cites it to Pinter et al. 2003 and Laws et al. 2019.
- **BlueTopo download.** Commands here that pass a bounding box with `-g -120.65,...` fail in argparse. Use `--geom=-120.65,33.75,-119.25,34.25`.
- **"Laws et al. 2019" and "Laws et al. 2020"** are the same paper (Quaternary Research 93, online 18 Oct 2019).

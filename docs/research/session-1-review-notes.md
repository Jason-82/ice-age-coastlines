# Review notes from session 1 (Oct 15, 2026) — the critique given to the owner

Context: the owner (Jason Abrams) shared the spec at docs/original-spec.md and asked for a review. The repo
was empty. The following review was delivered. Facts marked [VERIFIED] were checked by web search in
session 1; others are reasoning/recollection and need verification.

## Verdict
Design strengths: background points only from surveyed ground, spatial CV, ±5 m sea-level sensitivity,
with/without sediment correction, coarse public maps, ethics section. But three things could sink it before
modeling starts.

## Three potential project-killers
1. An active research group already works this exact shelf and holds the data. Frontiers 2022 paper =
   Gusick et al. 2022, "Soils and terrestrial sediments on the seafloor: Refining archaeological
   paleoshoreline estimates and paleoenvironmental reconstruction off the California coast", Front. Earth
   Sci., DOI 10.3389/feart.2022.941911 [VERIFIED]. Same group as Braje et al. 2019 and the SDSU theses
   (Maloney lab: Ken Hill BS thesis; Luke Johnson MS thesis 2020 "Paleolandform Reconstruction Offshore of
   the Channel Islands Using Sediment Cores and High-Resolution Seismic Data") [VERIFIED titles via search].
   NOAA Ocean Exploration 2021–22 expedition "Paleolandscapes, Paleoecology, and Cultural Heritage on the
   Southern California Continental Shelf" surveyed paleochannels, possible paleoestuaries, tar seeps
   [VERIFIED via search snippet; page itself unreachable]. They hold site records, sub-bottom data, and are
   the reviewers in success criterion 3 → contacting them is the go/no-go.
2. Public site data can't train the model. p3k14c public release: US & Canada coordinates obfuscated to the
   centroid of the county/admin subdivision; LocAccuracy field 0–3 (1 = county for US, 2 = within 500 m,
   3 = exact); true-coordinates version via tDAR for archaeological professionals only [VERIFIED,
   p3k14c.org/download and /codebook]. Factors operate at tens–hundreds of m. So the spec's risk-table
   fallback "use published site lists at coarser resolution" doesn't work. Data access is the critical path
   and is not in milestones.
3. Calibration on land doesn't validate offshore targets. Sites on modern islands mostly sat back from the
   shoreline of their day (shore several km out when sea level was −50 to −80 m). Training set lacks
   examples at distance-to-shore ≈ 0, river mouths, estuaries — the settings to rank. Extrapolation /
   covariate shift. Fixes: MESS/extrapolation map; space-for-time analogs (later sites that sat on their
   contemporary shoreline); state plainly what the land test covers.

## Method fixes
- Survival is decided at drowning, not by modern waves: transgressive ravinement (surf zone erodes upper
  meters as it sweeps across); preservation depends on rate of SLR at time of drowning (fast = better),
  paleo-shelter/fetch, slope, rapid burial (channels, estuaries, lagoons). Compute time-of-drowning per cell
  by inverting the sea-level curve.
- 500-year slices too coarse for shoreline features: late-glacial rise ~10 mm/yr average, much faster during
  meltwater pulses (MWP-1A ~14.6–14.3 ka) → meters to tens of meters per slice, often >1 km horizontally on
  gentle shelf → banded shoreline features. Compute per-cell "near shore" window continuously from curve;
  keep slices for flow routing/fetch. Background points need ages sampled from site-age distribution. Spec
  doesn't say how a cell's scores combine across slices.
- Flow routing: standard depression filling erases paleolakes (a target feature). Detect closed depressions
  first; filter artifacts (survey seams, scour, gas-seep pockmarks — Santa Barbara Channel has many seeps).
  CSMP/BlueTopo seam at 3 nm will create fake channels. Use SDSU-mapped paleochannels to check routing.
- Seismic: Doggerland used 3D seismic; NAMSS holds mostly 2D airgun profiles processed to 1970s–80s
  standards, principally USGS data 1975–1990 plus public industry data; PDF images and SEG-Y with nav
  [VERIFIED via search]. USGS TM 2-E4 tested such data for near-surface (<50 m) use (offshore Alabama
  pilot) [VERIFIED existence]. For upper meters use CSMP high-res seismic lines (behind sediment-thickness
  layer) and Maloney/Gusick chirp data.
- Sea level: check whether Reeder-Myers curve includes tectonic vertical motion (active Transverse Ranges
  fault zone; fraction of mm/yr × 13 kyr = meters ≈ ±5 m test). Clark, Mitrovica & Alder 2014, J. Archaeol.
  Sci. 52:12–23, DOI 10.1016/j.jas.2014.07.030 — GIA-based coastal paleogeography of California–Oregon–
  Washington and Bering Sea shelves [VERIFIED] — better fallback than ICE-6G_C. Put all elevations on one
  vertical datum (VDatum).
- Small samples: ~20 sites → "half in top 10%" ±~20 pts. Pool held-out predictions across folds; report CI;
  compare with 10% chance null. 9 factors too many for 20 sites; use Braje expert weights as a prior
  (Bayesian logistic) not only fallback. Check site count matches 8–14 ka window (younger end may add sites).
- Dates: calibrated years; marine shell dates need local reservoir correction (ΔR), large & variable in
  Santa Barbara Channel.
- Combining 3 scores: survival/findability scales are judgment calls → ranking sensitive; test weightings;
  show three components per target.

## Confidentiality gap
Publishing fitted model + configs lets anyone regenerate the precise target map from public bathymetry. Keep
fitted parameters/configs in private/; publish code with a demo on synthetic data or another area.

## Answers to open questions (recommendations)
1. Contact Braje et al. first — yes, as a collaboration; go/no-go.
2. State records vs published — published alone won't work; records need professional standing → via
   collaborators.
3. SE Alaska — second phase (harder sea-level history; blind test is n=1, passes by luck 10% of time;
   location must be shared in confidence anyway).
4. Publish method — yes, but separate code from fitted model.

## Schedule
4-week plan works only once site data secured; make "week 0" outreach + data access.

## Suggested next step offered to owner (not yet done)
Data check needing no site data: pull CSMP layers for the islands, check BlueTopo coverage/resolution beyond
3 nm, build first merged elevation surface. Or scaffold coast-sites/ with private/ git-ignored.

## Environment notes from session 1
- WebFetch could not resolve frontiersin.org, oceanexplorer.noaa.gov, public-pages-files-2025.frontiersin.org
  (getaddrinfo ENOTFOUND via proxy). WebSearch worked.
- Repo Jason-82/ice-age-coastlines was empty; designated dev branch claude/eager-meitner-lmdnws.
- Original upload was lost on container reset; spec restored verbatim at docs/original-spec.md.

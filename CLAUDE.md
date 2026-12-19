# Notes for coding agents

Read `HANDOFF.md` before doing anything. It is the source of truth for project status, decisions and plans.

- `docs/original-spec.md` is an archived original: do not edit its body.
- `docs/research/2026-12-19/` holds raw research notes.
- Where either of these conflicts with `HANDOFF.md`, follow `HANDOFF.md`. Known errata in the notes are listed in `docs/research/2026-12-19/README.md`.

## Hard rules (see HANDOFF.md §10)

- **This repository is public.** Never commit any of the following:
  - coordinates, or locality descriptions finer than island level, for any archaeological site;
  - setting details, distances or depths that would narrow a site's location;
  - survey polygons;
  - target locations, or target or model-score maps finer than a 5 km grid. Maps of public source data only (bathymetry, data class, survey vintage), such as `docs/data-audit/`, are exempt because they hold no archaeological or model information. This exemption is pending the owner's confirmation (HANDOFF §9.1 item 8);
  - fitted model parameters;
  - private configs;
  - data received under any agreement.

  The only exceptions are published regional submerged paleolandscapes at channel scale, and precedent finds that their stewards have publicized at bay level (HANDOFF §10.1). Confidential material goes in the durable private store (HANDOFF §9.1 item 7), never in this repo. Git-ignored `private/` does not survive a container reset.
- Do not digitize site locations from published figures into the repo.
- Public maps never show findability or the final combined score (HANDOFF §6.8).
- Desk work only. No fieldwork, site visits or seabed disturbance.
- Mark how certain each fact you add to the docs is: [V] verified, [P] partly verified, [U] unverified.
- When you learn something new or make a decision, update `HANDOFF.md`: status, findings, the open-questions list and the changelog.

# Changelog

## 2.0.0 — 2026-12-03

Restructured to the public layout.

- `SKILL.md` slimmed to the core workflow and hard rules, with YAML frontmatter (`name` + `description`).
- Detailed rules split into `references/` (sheet inventory and cutting, annotation and layers, floor modelling, openings and railings, splice and facades, verification checklist).
- Added tested utility scripts in `scripts/`: DXF inventory, box model to 3DFACE DXF, opening probe, GLB info.
- Added `assets/project_record_template.md`, `examples/` and `evals/`.
- Project-specific details from the originating project removed; the method is now general.
- Added MIT license.

## 1.0.0 — 2026-12-03

- Initial skill: a single `SKILL.md` with the full rule list, plus `skill.yaml`, distilled from a real two-unit house project (unit extraction, floor-by-floor 3D modelling, splicing with stairs).

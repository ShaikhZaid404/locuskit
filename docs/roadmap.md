# LocusKit Roadmap & Known `v0.1` Limitations

LocusKit `v0.1` intentionally ships **AI Skill + 25-country clue database + documentation** cleanly first, leaving two clear scope limitations tracked for `v0.2` rather than bloating the initial release.

---

## Known `v0.1` Limitations (Tracked for `v0.2`)

1. **No standalone local CLI runner (`locus`) yet**
   - `v0.1` runs strictly through AI agent skill hosts (`Antigravity`, `Claude Code`, `Codex`, `Cursor`) plus `tests/validate_clues.py`.
   - Scheduled for `v0.2`: Python CLI (`locus exif`, `locus clues`, `locus lookup`, `locus annotate`) with Pillow bounding-box image annotation.

2. **Country-level clue files only (partial regional & country coverage)**
   - Several countries — notably India (`IN`), United States (`US`), Brazil (`BR`), Australia (`AU`), and Turkey (`TR`) — have rich state/province plate prefixes, scripts, or pole types referenced only qualitatively inside `regional_coverage_note`, and high-traffic countries outside the initial 25 (e.g., Philippines `PH`) are queued for expansion.
   - Scheduled for `v0.2` / `v0.3`: dedicated sub-division JSON schema (`clues/subdivisions/IN-MH.json`, `US-CA.json`, `BR-DDD.json`, etc.) plus broader Southeast Asia, LATAM, and Africa country files.

---

## Release Milestones

| Version | Focus | Status |
|---|---|---|
| **`v0.1`** | `SKILL.md` 6-stage workflow, 3 reference manuals, strict JSON schema, 25 starter countries, validator test suite, MIT docs | Released (Jan 2027) |
| **`v0.2`** | Python CLI (`locus`), automated EXIF + clue scoring engine, annotated overlay PNG export, initial state sub-divisions | Planned |
| **`v0.3`** | Community PR expansion to 60+ countries, deeper South Asia / LATAM / Africa coverage, Street View calibration notes | Planned |
| **`v1.0`** | Optional `locus mcp` server for seamless plug-and-play MCP tool calls + benchmark evaluation suite | Planned |

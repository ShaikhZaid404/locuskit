# LocusKit Architecture (`v0.1`)

LocusKit is a deterministic, evidence-first geolocation **AI Skill** built by Rhodex Labs. Rather than shipping opaque black-box guessing or calling proprietary vision-geocoding APIs, `v0.1` gives any skill-compatible coding or research agent (`Antigravity`, `Claude Code`, `Codex`, `Cursor`) a strict six-stage pipeline backed by a structured 25-country clue database.

## Pipeline Overview

```text
Input (Street Photo / File Path / Scene Description)
  │
  ├─► Stage 1: Local Metadata Fast-Path (EXIF/XMP GPS check)
  │     └─ Valid GPS found? Reverse-geocode via OSM Nominatim -> EXACT pin.
  │     └─ Missing / stripped? Continue.
  │
  ├─► Stage 2: Hard Text & Identifiers (OCR First)
  │     └─ TLDs (.se, .in, .jp), phone codes (+46, +91), scripts/diacritics,
  │        route shields (E4, NH-44), street suffixes, storefront names.
  │
  ├─► Stage 3: Structured Street-Clue Extraction
  │     └─ Cross-check clues/countries/<ISO2>.json across driving side,
  │        road markings, bollards, utility poles, signage, plate style, flora.
  │
  ├─► Stage 4: Weighted Scoring & Falsification
  │     └─ Tier 1 (3-5 pts) · Tier 2 (2 pts) · Tier 3 (1 pt)
  │     └─ Outputs Top 3 Hypotheses + conflicts + falsification check.
  │
  ├─► Stage 5: Verification & Anti-Hallucination Gate
  │     └─ Optional OSM Nominatim lookup (<= 1 req/sec, no bulk scraping).
  │     └─ lat/lng MUST be null unless EXIF GPS or verified intersection.
  │
  └─► Stage 6: Structured Output
        └─ Quick Verdict + Clue Inventory + Top 3 + Maps URL + Next Best Clue.
```

## Repository Layout

| Path | Responsibility |
|---|---|
| `assets/banner.png` | Official `1280x640` repository and web banner |
| `skills/locuskit/SKILL.md` | Agent entrypoint, mode rules, ethics guardrail, and 6-stage workflow |
| `skills/locuskit/references/` | Deep references: `clue-taxonomy.md`, `output-schema.md`, `verification.md` |
| `clues/schema.json` | JSON Schema Draft 2020-12 contract for country clue files |
| `clues/countries/*.json` | 25 starter country records (Europe, Asia, North/South America, Oceania) |
| `docs/` | Architecture, visual clue guide, installation, contribution, ethics, roadmap |
| `examples/` | Worked dossier walkthroughs (Sweden & India) |
| `tests/validate_clues.py` | Zero-dependency validator + 3-scenario deterministic smoke test |

## Operating Modes

- **`osint` (Default):** Strictly physical-world evidence (signs, markings, plates, flora, architecture, scripts, sun angle). Street View camera/car artifacts are excluded.
- **`geoguessr`:** Opt-in mode allowing Street View generation/car meta when explicitly requested by the user. Meta clues are labeled separately from physical evidence.

## Anti-Hallucination Design Contract

Language models often fabricate plausible-sounding decimal coordinates (for example, inventing downtown Stockholm lat/lng from a generic Swedish road). LocusKit prevents this at both instruction and schema level:

- `verification.status` must be one of `exact`, `city_or_area`, `country_only`, or `insufficient`.
- `lat` and `lng` must stay `null` unless sourced directly from EXIF GPS metadata or verified public geocoding.
- Google Maps links downgrade automatically to `search/?api=1&query=...` when coordinates are not verified.

## Known `v0.1` Limitations

1. **Country-level records only:** Regional sub-divisions (Indian states, US states, Brazilian DDD zones) are noted qualitatively in `regional_coverage_note` rather than split into `IN-<STATE>.json` records.
2. **Skill-only distribution:** There is no local `locus` CLI binary yet in `v0.1`; automated EXIF extraction, bounding-box overlays, and local scoring runners are planned for `v0.2`.

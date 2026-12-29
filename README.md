![LocusKit — Street-Level Geolocation AI Skill by Rhodex Labs](assets/banner.png)

# LocusKit (`v0.1`)

**Structured street-level geolocation AI skill by [Rhodex Labs](https://rhodex.uptify.site/tools/locuskit).**

Give any skill-compatible AI agent a street photo or visual description and run a deterministic **6-stage reasoning workflow** — EXIF check, OCR/TLD scanning, infrastructure clue matching across **25 starter countries**, weighted falsification scoring, OpenStreetMap verification, and **anti-hallucination Google Maps links** (`lat/lng = null` unless genuinely verified).

> **Release Scope (`v0.1`):** **AI Skill only** (`skills/locuskit/` + `clues/` + docs). No API keys required. Local Python CLI runner (`locus`) is intentionally scheduled for `v0.2` — see [Known Limitations & Roadmap](docs/roadmap.md).

---

## Quick Start

```bash
git clone https://github.com/ShaikhZaid404/locuskit.git
cd locuskit
python3 tests/validate_clues.py
```

### Install Into Your Agent

```bash
# Antigravity (agy)
mkdir -p ~/.gemini/config/skills
cp -r skills/locuskit ~/.gemini/config/skills/locuskit

# Claude Code
mkdir -p ~/.claude/skills
cp -r skills/locuskit ~/.claude/skills/locuskit

# Codex CLI
mkdir -p ~/.codex/skills
cp -r skills/locuskit ~/.codex/skills/locuskit
```

See [docs/installing.md](docs/installing.md) for Cursor setup and optional EXIF/OSM helpers.

---

## How It Works (6 Stages)

1. **Metadata Fast-Path:** Checks local EXIF/XMP GPS first (never uploads photos automatically).
2. **Hard Text & Identifiers (OCR):** TLDs (`.se`, `.in`, `.jp`), calling codes (`+46`, `+91`), diacritics/scripts (`å/ä/ö`, `æ/ø`, `ł/ś`, Devanagari, Hangul, Kana, Thai), route shields, and storefront clues.
3. **Street-Clue Extraction:** Cross-checks driving side, road markings, bollards, utility poles, crossing stripe counts, plate *visual styles*, and flora against `clues/countries/<ISO2>.json`.
4. **Weighted Scoring & Falsification:** Tier 1 (3–5 pts) · Tier 2 (2 pts) · Tier 3 (1 pt) → outputs **Top 3 Hypotheses** plus *"What single detail would disprove #1?"*.
5. **Map Verification & Anti-Hallucination Gate:** Single-query OSM Nominatim verification where tools permit. Forces `lat: null, lng: null` unless backed by verified GPS or a confirmed intersection/landmark.
6. **Structured Dossier Output:** Quick Verdict Banner + Clue Inventory Table + Top 3 Matrix + verified Google Maps URL (`Exact Pin` / `Area Search` / `Country Reference`) + Next Best Clue.

Supports **`osint` mode** (default — physical-world clues only) and **`geoguessr` mode** (opt-in — permits Street View camera/car meta, explicitly labeled).

---

## Starter Clue Coverage (25 Countries)

| Region | Included Records (`clues/countries/<ISO2>.json`) |
|---|---|
| **Europe (13)** | `SE` Sweden · `NO` Norway · `FI` Finland · `DK` Denmark · `DE` Germany · `FR` France · `GB` United Kingdom · `NL` Netherlands · `ES` Spain · `IT` Italy · `PL` Poland · `CZ` Czechia · `GR` Greece |
| **Asia (7)** | `TR` Turkey · `IN` India · `JP` Japan · `KR` South Korea · `TH` Thailand · `ID` Indonesia · `MY` Malaysia |
| **Oceania (2)** | `AU` Australia · `NZ` New Zealand |
| **North America (2)** | `US` United States · `CA` Canada |
| **South America (1)** | `BR` Brazil |

Browse the comparison tables in [docs/clue-guide.md](docs/clue-guide.md) or read worked examples:
- [Sweden Sample Dossier](examples/sample-dossier-sweden.md)
- [India Sample Dossier](examples/sample-dossier-india.md)

---

## Known `v0.1` Limitations

1. **Skill-only release:** No standalone local CLI binary (`locus`) yet — scheduled for `v0.2`.
2. **Country-level records only:** State/province sub-divisions (Indian RTO prefixes, US DOT states, Brazilian DDD zones) are summarized in `regional_coverage_note` rather than separate JSON files in `v0.1`.

Track planned updates in [docs/roadmap.md](docs/roadmap.md).

---

## Responsible Use

Strictly for **GeoGuessr practice, travel photo discovery, CTF/OSINT learning, and public-interest verification**.  
- No stalking, doxxing, or private residential identification.  
- License plates are inspected for **visual format/style only** — never plate-number owner lookups.  
- Never invent GPS coordinates.

Read the full policy in [docs/responsible-use.md](docs/responsible-use.md).

---

## Documentation Index

- [Skill Entrypoint (`SKILL.md`)](skills/locuskit/SKILL.md)
- [Architecture](docs/architecture.md)
- [Visual Clue Guide](docs/clue-guide.md)
- [Installing LocusKit](docs/installing.md)
- [Contributing Clues](docs/contributing-clues.md)
- [Responsible Use](docs/responsible-use.md)
- [Roadmap & Known Limitations](docs/roadmap.md)
- [JSON Schema (`clues/schema.json`)](clues/schema.json)

---

## Credits & License

- Built by **[Rhodex Labs](https://rhodex.uptify.site)** · *Engineered to Explore. Built to Innovate.*
- Clue taxonomy references public community knowledge compiled independently alongside [Plonk It](https://www.plonkit.net/), [GeoHints](https://geohints.com/), and [GeoTips](https://geotips.net/).
- Released under the [MIT License](LICENSE) (`© 2027 Rhodex Labs`).

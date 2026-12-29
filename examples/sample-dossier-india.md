# Sample Dossier — Urban Arterial (India)

*Illustrative walkthrough demonstrating LocusKit `v0.1` output format on an Indian street-clue set (plate format/state code only — never plate-number owner lookups).*

---

## Input Observation
- **Mode:** `osint`
- **EXIF GPS:** Absent / stripped
- **Observed clues:** Left-hand traffic, Devanagari + English bilingual shopfronts, `.in` website with `+91` contact number, black-and-white striped curbs, yellow-and-white concrete kilometer stone marked `NH`, white private and yellow commercial vehicles displaying `MH` state code strip (style/prefix only), green EV plate on a two-wheeler, dense bundled overhead wires on square concrete poles.

---

## LocusKit Verdict — India (Maharashtra — state hint from public plate prefix)
- **Mode:** `osint`
- **Confidence Tier:** `COUNTRY_ONLY` *(regional prefix hints Maharashtra; city/street not verified)*
- **Primary Source:** `Clue Synthesis`

### Clue Inventory
| Category | Observed Detail | Points To | Tier |
|---|---|---|---|
| Script / TLD | `.in` + `+91` + Devanagari/English bilingual signage | `IN` | Tier 1 |
| Plate Style | White/yellow/green EV plates with `MH` state prefix (format only) | `IN` (Maharashtra hint) | Tier 1–2 |
| Traffic Side | Left-hand traffic | `IN` / `GB` / `JP` / `TH` / `AU` | Tier 2 |
| Markings & Stones | Black-white striped curbs + yellow-white `NH` milestone | `IN` | Tier 2 |
| Poles & Wires | Square raw concrete poles with dense bundled cables | `IN` | Tier 2–3 |

### Top 3 Ranked Hypotheses
1. **India (`IN`)** — `[95%]` *(High)*
   - Supporting: Decisive `.in` + `+91` + Devanagari script, left-hand traffic, NH yellow-white milestone, and white/yellow/green EV plate system with `MH` prefix.
   - Conflicts / unknowns: Specific city/district cannot be verified from state prefix alone; `v0.1` does not bundle per-RTO lookup JSONs.
   - Falsification check: Presence of Nepali/Tibetan script with right-side red embossed plates would point outside India (Nepal).
2. **Malaysia (`MY`)** — `[12%]` *(Low)*
   - Supporting: Left-hand traffic and humid urban flora.
   - Conflicts: Malaysia uses black plates with white text, Latin/Malay signs (`BERHENTI`), and `.my`.
3. **Thailand (`TH`)** — `[8%]` *(Low)*
   - Supporting: Left-hand traffic and dense overhead cabling.
   - Conflicts: Thailand uses rounded looped Thai script, `.th`, and Garuda highway shields.

### Verification & Maps Link
- **Link Type:** `Area Search` *(Anti-hallucination gate: `lat: null`, `lng: null`)*
- **Google Maps:** <https://www.google.com/maps/search/?api=1&query=Maharashtra%2C%20India>
- **Street View:** `null` *(omitted — exact road/intersection not verified)*

### Next Best Clue to Confirm
Inspect the kilometer stone's exact `NH-XX` number, the next named town/distance painted on the green overhead gantry, and any readable local street/colony name (`Marg` / `Nagar` / `Chowk`) to verify an exact highway corridor via OpenStreetMap.

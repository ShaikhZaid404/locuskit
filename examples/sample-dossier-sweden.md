# Sample Dossier — Nordic Street (Sweden)

*Illustrative walkthrough demonstrating LocusKit `v0.1` output format on a hypothetical street-clue set (no real individual or private residence depicted).*

---

## Input Observation
- **Mode:** `osint`
- **EXIF GPS:** Absent / stripped
- **Observed clues:** Right-hand traffic, short dashed white outer edge lines, white center line, blue square pedestrian crossing sign with 4 stripes, white delineator posts with black top band and rectangular orange-yellow reflector, yellow warning sign with red border, blue left strip `S` on white plates, storefront footer ending in `.se` with letters `å` and `ö` (`Storgatan`).

---

## LocusKit Verdict — Sweden
- **Mode:** `osint`
- **Confidence Tier:** `COUNTRY_ONLY`
- **Primary Source:** `Clue Synthesis`

### Clue Inventory
| Category | Observed Detail | Points To | Tier |
|---|---|---|---|
| Script / TLD | `.se` domain + `å`, `ö` (`Storgatan`) | `SE` | Tier 1 |
| Road Markings | Short dashed white outer lines + white center line | `SE` | Tier 2 |
| Signage | Blue crossing sign (4 stripes) + yellow warning interior w/ red border | `SE` (vs `FI`/`DK`) | Tier 2 |
| Bollards | White post, black top band, orange-yellow reflector | `SE` | Tier 2 |
| Plate Style | White EU plate with blue left strip (`S`) | `SE` | Tier 2 |
| Traffic Side | Right-hand traffic | Continental Europe | Tier 2 |

### Top 3 Ranked Hypotheses
1. **Sweden (`SE`)** — `[92%]` *(High)*
   - Supporting: Decisive `.se` + `å/ö` + `-gatan` suffix reinforced by short dashed outer lines, white center line, 4-stripe crossing sign, yellow warning sign, and `S` EU plate strip.
   - Conflicts / unknowns: None observed; municipality-level city unknown without storefront name or route shield.
   - Falsification check: A yellow center line paired with `æ`/`ø` would immediately switch the lead candidate to Norway (`NO`).
2. **Finland (`FI`)** — `[34%]` *(Low)*
   - Supporting: Shares `å/ä/ö` in coastal Swedish-speaking regions, RHT, and yellow-interior warning signs.
   - Conflicts: Finland typically uses solid outer edge lines and 5-stripe crossing signs.
3. **Norway (`NO`)** — `[22%]` *(Low)*
   - Supporting: Shared Nordic 4-stripe crossing sign and dashed outer lines (longer dashes).
   - Conflicts: No `æ`/`ø`, no yellow center line, and blue `S` strip contradicts `NO`.

### Verification & Maps Link
- **Link Type:** `Country Reference` *(Anti-hallucination gate: `lat: null`, `lng: null`)*
- **Google Maps:** <https://www.google.com/maps/search/?api=1&query=Sweden>
- **Street View:** `null` *(omitted — exact intersection not verified)*

### Next Best Clue to Confirm
Zoom into the full storefront sign or municipal street blade next to `Storgatan` (plus any visible bus stop number or E-route shield) to run a targeted OpenStreetMap Nominatim lookup and narrow down to `CITY_OR_AREA` or `EXACT`.

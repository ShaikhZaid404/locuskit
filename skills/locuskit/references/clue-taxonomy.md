# LocusKit Clue Taxonomy

Structured reference for reading street-level photographs systematically. Combine multiple independent tiers before narrowing to a country.

> Original taxonomy compiled for LocusKit (`v0.1`). For visual image libraries, pair with public community references such as [Plonk It](https://www.plonkit.net/), [GeoHints](https://geohints.com/), and [GeoTips](https://geotips.net/).

---

## 1. Driving Side (Instant Filter)
- **Left-hand traffic (LHT):** UK, Ireland, Japan, India, Sri Lanka, Thailand, Indonesia, Malaysia, Singapore, Australia, New Zealand, South Africa, Kenya.
- **Right-hand traffic (RHT):** Continental Europe, USA, Canada, Brazil, Argentina, South Korea, Taiwan, Turkey, Russia.
- **How to verify from a still frame:** Orientation of parked cars facing oncoming lane, side of road with STOP/yield signs, bus door side, painted road arrows, steering wheel side if visible.

---

## 2. Scripts & Diacritics (Tier 1 Decisive)
| Visual Clue | Primary Countries |
|---|---|
| `å`, `ä`, `ö` + **NO** `æ`/`ø` | **Sweden** (also Finland in Swedish regions) |
| `æ`, `ø`, `å` | **Norway** or **Denmark** (distinguish via road markings, bollards, plates) |
| Heavy double vowels (`aa`, `ee`, `ii`, `oo`, `uu`, `ää`, `öö`, `kk`, `tt`) | **Finland** |
| `ł`, `ś`, `ć`, `ź`, `ż`, `ą`, `ę`, `ń` | **Poland** |
| `ř`, `ě`, `ů`, `č`, `š`, `ž` | **Czechia** (Slovakia lacks `ř`, `ě`, `ů`) |
| `ğ`, `ş`, `ı` (dotless i), `İ` | **Turkey** |
| `ñ`, `¿`, `¡` | Spain / Latin America |
| Greek (`α, β, γ, δ, θ, λ, π, σ, ω`) | **Greece** / Cyprus |
| Devanagari (`क, ख, ग` horizontal top bar) | **India** (North/West/Central) / Nepal |
| Dravidian curved scripts (Tamil/Telugu/Kannada/Malayalam) | **South India** |
| Bengali/Assamese script | East India / Bangladesh |
| Hangul (angular circles/lines `한글`) | **South Korea** |
| Hiragana / Katakana mixed with Kanji | **Japan** |
| Thai (rounded loops, no spaces between words) | **Thailand** |

---

## 3. Road Markings & Crosswalks
- **Dashed white outer edge lines (short dashes):** Iconic in **Sweden** (short dashes) and **Norway** (longer dashes, often yellow center line).
- **Yellow center line + white outer:** North America, Norway (single/double yellow), Brazil, South Korea, Thailand, Indonesia, Japan (passing restriction yellow center).
- **Red-and-white / black-and-white striped curbs:** Common across **India**, Turkey (often red/white or yellow/white), Poland, parts of Eastern Europe.
- **Pedestrian crossing sign stripe counts:**
  - **Sweden:** Blue square, white triangle, figure on **4 stripes**.
  - **Norway:** Blue square, white triangle, figure on **4 stripes** (slightly different legs/hat; check yellow center line!).
  - **Finland:** Blue square, white triangle, **5 stripes**.
  - **Germany / Poland / France:** Different figure styles and pole colors; Poland often blue with 5–6 stripes.

---

## 4. Bollards & Delineators (Tier 1–2 High Reliability)
- **Sweden:** White post with dark top band and **yellow-orange / white rectangular reflector** (front/back varies).
- **Norway:** Sleek black-capped or slanted white strip post with crisp **white rectangular reflector** facing traffic (often paired with yellow center line).
- **Finland:** White post with black horizontal top band and **flat vertical white/yellow strip**.
- **Denmark:** Roundish or beveled white post with **yellow band/reflector** on the right side (white on left).
- **Germany:** White flat-sided post with **angled black top band**, long white front reflector, double round dots on back.
- **France:** White cylindrical post with **red slanted wrap band** (grey cap).
- **Poland:** White flat post with **red wrap band** and rectangular red/white reflectors.
- **Australia / New Zealand:** White plastic/flexible paddle with red/white reflectors (NZ often red band wrap!).
- **Japan / South Korea:** Low amber/white flexible delineators or guard-wall reflectors.

---

## 5. Utility Poles & Street Lights
- **France:** Concrete poles with vertical ladder cutouts (`echelle`) or blue numbered plaques.
- **Poland:** Concrete poles with **holes running cleanly up the shaft** (ladder style), often thicker base.
- **Romania / Hungary / Czechia:** Distinctive double/A-frame or slotted concrete poles.
- **India:** Slanted/raw concrete, steel lattice, or blue/black painted urban light poles with dense overhead wiring.
- **Japan:** Tall concrete cylindrical poles with **vertical yellow-and-black striped hazard wraps** at the base + small metal plates + white vertical address strips.
- **South Korea:** Concrete poles with **diagonal yellow-and-black striped lower sleeves** (thinner/steeper diagonal than Japan!).
- **Thailand:** **Square-section concrete poles** with rows of small holes on the lower half.
- **Brazil:** Ladder-style rectangular **concrete poles** with distinct notches/slots + dark red/terracotta soil nearby.

*(Street-light note: Pole colors and mounting brackets vary heavily by **municipality**, not just country! Always cross-check pole color with road lines, signs, and text before scoring.)*

---

## 6. License Plate Visual Styles (Style ONLY — No Owner Lookup)
- **EU Standard (White w/ left blue EU strip):** Most EU countries (DE, FR, ES, PL, CZ, SE, FI, GR).
  - **Sweden:** Older/modern white plate, 3 letters + 3 digits (or 2 digits + 1 letter), **blue left strip**, narrow European rectangle.
  - **Netherlands:** Bright **yellow front & rear** with blue EU strip.
  - **United Kingdom:** **White front, yellow rear**, wide flat font, no red border.
  - **France:** Blue strip on **both left (F) and right (region)** sides!
  - **Italy:** Blue strip on **both left (I) and right** sides, **smaller front plate**.
  - **Denmark:** Red thin border around white plate (+ optional EU blue strip).
  - **Norway:** Green strip (commercial) or crisp white EU-like `NO` strip.
- **India:** **White private**, **yellow commercial**, **green EV**; two-letter state prefix (`MH`, `DL`, `KA`, `TN`, `GJ`, `UP`, etc. — high-value **state-level** region clue!).
- **Japan:** White private (`普通`), **yellow kei-car (`軽`)**, green commercial; square-ish short ratio.
- **Brazil:** Mercosur white plate with **thick blue top horizontal bar** (legacy gray plates still seen).
- **Thailand / Malaysia / Indonesia:** Thailand white/light (black text), Malaysia/Indonesia often **black plates with white text**.
- **Australia / New Zealand:** Short white/yellow/custom plates, state-specific fonts.

---

## 7. Sun Angle & Hemisphere Heuristic (Use Cautiously)
- Clear midday shadows pointing **North** → generally **Northern Hemisphere** (north of Tropic of Cancer).
- Clear midday shadows pointing **South** → generally **Southern Hemisphere** (south of Tropic of Capricorn).
- Near the equator or on cloudy days/mornings/evenings, **do NOT** rely on shadows!

---

## 8. Optional GeoGuessr Mode Meta (`--mode geoguessr` ONLY)
- Mention Street View camera generation, blur shape, roof racks (e.g., Ghana black tape, Kenya snorkel, Guatemala rack, Mongolia camp gear), or Google car color **only** when the user explicitly requests `geoguessr` mode. Never pollute `osint` reports with Street View artifacts.

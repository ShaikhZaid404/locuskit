# Visual Street-Clue Guide

A concise, human-readable field guide summarizing the highest-signal clues used by LocusKit across the 25 starter countries.

> For photographic reference galleries maintained by the geolocation community, combine this guide with [Plonk It](https://www.plonkit.net/), [GeoHints](https://geohints.com/), and [GeoTips](https://geotips.net/).

---

## Quick Decision Tree

1. **Check traffic side first (LHT vs RHT)** — immediately removes roughly half of all candidates.
2. **Scan readable text before scenery** — TLDs (`.se`, `.no`, `.dk`, `.in`, `.jp`), calling codes (`+46`, `+91`), and unique diacritics (`å/ä/ö`, `æ/ø`, `ł/ś`, `ř/ě`, `ğ/ş/ı`).
3. **Inspect road lines + bollards together** — pairing two independent infrastructure clues cuts false positives sharply.
4. **Verify license plate style (format only)** — EU dual-blue bands (FR/IT), bright yellow front+rear (NL), white front/yellow rear (GB), red frame border (DK), Mercosur blue top bar (BR), black plates with expiry line (ID) vs without (MY).
5. **Cross-check utility poles and stop signs** — e.g., Japan vertical vs South Korea diagonal yellow-black wraps; Thailand square holey poles; Brazil ladder concrete poles; Turkey `DUR`, Malaysia `BERHENTI`, Brazil `PARE`, Japan `止まれ`.

---

## High-Yield Regional Lookalikes

### Nordic Split (`SE` vs `NO` vs `FI` vs `DK`)

| Clue | Sweden (`SE`) | Norway (`NO`) | Finland (`FI`) | Denmark (`DK`) |
|---|---|---|---|---|
| Diacritics | `å ä ö` | `æ ø å` | `ä ö` + double vowels | `æ ø å` |
| Outer edge line | Short dashed white | Longer dashed white | Solid white | Solid / thick dashed white |
| Center line | White | **Yellow** | White | White |
| Warning sign interior | Yellow w/ red border | Yellow w/ red border | Yellow w/ red border | **White** w/ red border |
| Crossing stripes | 4 stripes | 4 stripes | **5 stripes** | Blue square |
| Plate accent | Blue `S` left | Optional `N` (green commercial) | Blue `FIN` left | **Red border** around plate |

### East & Southeast Asia Split (`IN` vs `JP` vs `KR` vs `TH` vs `ID` vs `MY`)

| Clue | India (`IN`) | Japan (`JP`) | South Korea (`KR`) | Thailand (`TH`) | Indonesia (`ID`) | Malaysia (`MY`) |
|---|---|---|---|---|---|---|
| Driving side | Left | Left | **Right** | Left | Left | Left |
| Script | Devanagari / Indic / Latin | Kanji + Kana | Hangul | Thai | Latin | Latin |
| Pole wrap / shape | Concrete/steel, dense wires | **Vertical** yellow-black wrap | **Diagonal** yellow-black wrap | **Square** holey concrete | Thin round metal/concrete | Round concrete + black sticker |
| Plate color | White / Yellow / Green EV | White / **Yellow kei** | White long / older green | White w/ Thai text | **Black** w/ expiry `MM·YY` | **Black** (no expiry stamp) |
| STOP sign | STOP | `止まれ` inverted blue | `정지` red hexagon | `หยุด` red octagon | STOP | `BERHENTI` |

### Oceania Split (`AU` vs `NZ`)

- **Australia:** Plain white guideposts with small rectangular red/white reflectors, Stobie poles in South Australia, yellow/white/maroon state plates, eucalyptus bark, ochre inland soil.
- **New Zealand:** White flexible posts with a **thick red horizontal wrap band**, Māori macrons (`ā ē ī ō ū`), white plates, red-edged State Highway shields.

### North America Split (`US` vs `CA`)

- **United States:** `SPEED LIMIT XX` (mph), red-blue Interstate shields, front plate absent in many southern/eastern states.
- **Canada:** `MAXIMUM XX` (km/h), green maple-leaf Trans-Canada shield, `.ca` domains, bilingual EN/FR signs (`ARRÊT` STOP in Quebec).

---

## Common Traps to Avoid

- **Single pole paint colors:** Streetlight arms and painted stripes vary widely by **municipality** (even within Sweden, India, or Germany). Always pair pole observations with road lines, text, or bollards.
- **Global franchises:** Avoid matching countries from McDonald's, IKEA, or Toyota alone — verify local storefront spelling, phone numbers, or route signage.
- **Stripped EXIF:** Photos shared over WhatsApp, Instagram, Discord, or X almost always have GPS metadata removed.

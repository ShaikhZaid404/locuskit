# LocusKit Output Schema

Standardize every response so humans can read it quickly and downstream scripts/agents can parse it deterministically.

---

## 1. Human-Readable Dossier (Default)

```markdown
## LocusKit Verdict — [Country / Region]
- **Mode:** `osint` | `geoguessr`
- **Confidence Tier:** `EXACT` | `CITY_OR_AREA` | `COUNTRY_ONLY` | `INSUFFICIENT`
- **Primary Source:** `EXIF GPS` | `Verified Intersection` | `Clue Synthesis`

### Clue Inventory
| Category | Observed Detail | Points To | Tier |
|---|---|---|---|
| Script / TLD | ... | ... | Tier 1 |
| Road Markings | ... | ... | Tier 2 |
| Bollards / Poles | ... | ... | Tier 2 |
| Plate Style | ... | ... | Tier 2 |
| Environment | ... | ... | Tier 3 |

### Top 3 Ranked Hypotheses
1. **[Country / Region]** — `[XX%]` *(Confidence label: High / Medium / Low)*
   - Supporting: ...
   - Conflicts / unknowns: ...
   - Falsification check: What single detail would disprove this?
2. **[Country / Region]** — `[XX%]`
   - Supporting: ...
3. **[Country / Region]** — `[XX%]`
   - Supporting: ...

### Verification & Maps Link
- **Link Type:** `Exact Pin` | `Area Search` | `Country Reference` | `None`
- **Google Maps:** `<https://www.google.com/maps/...>` *(only when verified for that tier!)*
- **Street View:** `<https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=lat,lng>` *(only if `EXACT`)*

### Next Best Clue to Confirm
One specific crop or detail the user can zoom into to raise certainty.
```

---

## 2. Machine-Readable JSON Schema (`--json` style)

```json
{
  "tool": "locuskit",
  "version": "0.1.0",
  "mode": "osint",
  "confidence_tier": "COUNTRY_ONLY",
  "primary_source": "clue_synthesis",
  "clues": [
    {
      "category": "road_markings",
      "observed": "Short dashed white outer edge line",
      "countries": ["SE"],
      "tier": 2
    }
  ],
  "hypotheses": [
    {
      "rank": 1,
      "country_code": "SE",
      "country_name": "Sweden",
      "score": 0.84,
      "supporting_clues": ["Short dashed outer line", "Blue pedestrian sign with 4 stripes"],
      "conflicts": [],
      "falsify_check": "Check if center line is yellow (points to Norway instead)"
    }
  ],
  "verification": {
    "status": "country_only",
    "lat": null,
    "lng": null,
    "google_maps_url": "https://www.google.com/maps/search/?api=1&query=Sweden",
    "street_view_url": null
  }
}
```
> **Rule:** `lat` and `lng` MUST be `null` unless obtained from real EXIF GPS metadata or verified map/landmark geocoding.

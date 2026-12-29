# Contributing Clues

LocusKit grows stronger through accurate, verifiable country and regional infrastructure records. Pull requests adding new countries or refining existing disambiguators are welcome.

---

## Adding or Updating a Country Record

1. Check [`clues/schema.json`](../clues/schema.json) — every record uses strict JSON Schema Draft 2020-12 (`additionalProperties: false`).
2. Save new records as `clues/countries/<ISO2>.json` (uppercase 2-letter ISO 3166-1 alpha-2 code, e.g., `PT.json`, `AR.json`, `ZA.json`).
3. Include **required fields**:
   - `iso2`, `name`, `region` (`Europe` | `Asia` | `North America` | `South America` | `Oceania`)
   - `driving_side` (`left` | `right`)
   - `tld` (starts with `.`), `calling_code` (e.g., `"+351"`)
   - `scripts` (non-empty array), optional `diacritics`
   - `road_markings`, `bollards`, `poles_and_lights`, `license_plates`, `signage`, `environment` (minimum 10 characters each)
   - `disambiguators` (non-empty array describing how to separate from close neighbors)
   - Optional `street_suffixes`, `regional_coverage_note`

### Evidence Standards
- Describe **generalizable physical rules**, not single street quirks.
- Avoid municipal pole-color myths unless paired with corroborating road lines or signs.
- Never include private addresses, license plate *numbers*, personal data, or unverified GPS coordinates.
- Credit real public reference sources in your PR description (e.g., official road manuals, Plonk It, GeoHints, GeoTips).

---

## Validate Before Opening a PR

```bash
python3 tests/validate_clues.py
```

Your PR should pass cleanly with:
- Zero schema or missing-field errors
- Zero duplicate `iso2` or `name` values
- Valid `SKILL.md` frontmatter and internal markdown links
- All deterministic scenario smoke tests green

Questions or clue debates? Join the Rhodex Labs community Discord (`#open-source`) via [rhodex.uptify.site](https://rhodex.uptify.site).

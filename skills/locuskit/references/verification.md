# Verification & Anti-Hallucination Rules

LocusKit prioritizes **honest precision** over confident-sounding guesses.

---

## 1. Local EXIF / GPS Check (Zero Upload)
When the user supplies a local file path and Python/shell tools exist:

```bash
# Quick check with exiftool (if installed)
exiftool -GPSLatitude -GPSLongitude -GPSPosition -DateTimeOriginal -Make -Model photo.jpg
```

If `exiftool` is absent, use Python + Pillow (`Image.getexif()` → GPS IFD `34853`) to convert DMS (`deg, min, sec`) to signed decimal degrees (`N/E` positive, `S/W` negative). Never guess missing EXIF tags; messaging apps (WhatsApp, Instagram, X) strip EXIF automatically.

---

## 2. OpenStreetMap Free Geocoding (No API Key)
When a unique shop name, street sign, or route intersection is readable:

- **Nominatim Search:**  
  `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=5&q=<URL_ENCODED_QUERY>`  
  *(Respect OSM usage policy: include a descriptive `User-Agent`, rate limit ≤ 1 req/sec, never bulk-scrape.)*
- **Reverse Geocode (EXIF GPS → Address):**  
  `https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat=<LAT>&lon=<LNG>`

Verify sightline geometry before calling a match `EXACT`:
- Does the road curve/intersect the same way?
- Are road lane counts, medians, signage positions, and neighboring building heights consistent?
- If two or more places share the same shop name, stay at `CITY_OR_AREA` or list both candidates honestly.

---

## 3. Google Maps URL Templates
Always generate clean standard URLs — never shortened/obscured links:

- **Exact verified pin (`EXACT` only):**  
  `https://www.google.com/maps?q=<LAT>,<LNG>`
- **Street View panorama (`EXACT` only):**  
  `https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=<LAT>,<LNG>`
- **Unpinned region/shop search (`CITY_OR_AREA` / `COUNTRY_ONLY`):**  
  `https://www.google.com/maps/search/?api=1&query=<URL_ENCODED_NAME_OR_REGION>`

---

## 4. Anti-Hallucination Gate Checklist
Before returning ANY coordinate pair:
- [ ] Did `lat, lng` come from **verified EXIF metadata** OR a **real geocoded/verified public landmark/intersection**?
- [ ] If NO → set `lat: null, lng: null`, downgrade `confidence_tier` to `CITY_OR_AREA` or `COUNTRY_ONLY`, and provide a Maps search URL instead.
- [ ] Never output made-up decimal degrees ("looks roughly like `59.3312, 18.0631`") as if verified!

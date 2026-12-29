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

## 1.5. Best-Effort Enhancement for Blurry / Low-Res Images
When text, storefronts, poles, or distant landmarks are blurry, pixelated, or underexposed, try fast local enhancement using already-installed tools (stop and continue with unenhanced clues if enhancement still cannot recover readable detail):

```python
# Zero-extra-model crop + upscale + sharpen with Python Pillow
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

out = Path("/tmp/locus_enhance")
out.mkdir(exist_ok=True)
img = Image.open("photo.jpg").convert("RGB")
w, h = img.size

# 1) Full-frame 4x Lanczos upscale + light contrast/unsharp pass
full = img.resize((w * 4, h * 4), Image.Resampling.LANCZOS)
full = ImageOps.autocontrast(full, cutoff=1)
full = full.filter(ImageFilter.UnsharpMask(radius=1.5, percent=140, threshold=2))
full.save(out / "full_enhanced_4x.jpg", quality=92)

# 2) Region crop example (fractional box: left, top, right, bottom)
box = (int(w * 0.0), int(h * 0.25), int(w * 0.35), int(h * 0.55))
cw, ch = box[2] - box[0], box[3] - box[1]
crop = img.crop(box).resize((cw * 6, ch * 6), Image.Resampling.LANCZOS)
crop = crop.filter(ImageFilter.UnsharpMask(radius=1.5, percent=160, threshold=2))
crop.save(out / "crop_sign.jpg", quality=92)
ImageEnhance.Contrast(ImageOps.grayscale(crop)).enhance(1.6).save(out / "crop_sign_gray.jpg", quality=92)
```

```bash
# FFmpeg alternative (denoise + upscale + unsharp + mild contrast)
ffmpeg -y -i photo.jpg \
  -vf "hqdn3d=1.5:1.5:4:4,scale=iw*4:ih*4:flags=lanczos,unsharp=5:5:1.2:5:5:0.0,eq=contrast=1.12" \
  /tmp/locus_enhance/ffmpeg_enhanced.jpg
```

*(If OpenCV `cv2`, ImageMagick `magick`, or `realesrgan-ncnn-vulkan` is already installed on the machine, you may use CLAHE / deconvolution / super-resolution too — keep it local and optional.)*

**Anti-artifact rule:**
- Always inspect **both** the raw crop and the enhanced crop side by side.
- **Never** treat sharpening ringing, bicubic halos, or AI-super-resolution guesses as verified letters/digits/plate numbers.
- If text stays unreadable, mark it unreadable honestly and rely on landmarks, poles, vehicles, umbrellas/markets, and road layout. Clean up `/tmp/locus_enhance` after finishing.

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

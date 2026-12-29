#!/usr/bin/env python3
"""Zero-dependency validator & deterministic smoke test for LocusKit v0.1."""

from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "clues" / "schema.json"
COUNTRIES_DIR = ROOT / "clues" / "countries"
SKILL_MD = ROOT / "skills" / "locuskit" / "SKILL.md"


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def validate_against_schema(record: dict, schema: dict, path: pathlib.Path) -> list[str]:
    errors: list[str] = []
    props = schema["properties"]
    required = schema.get("required", [])

    for key in required:
        if key not in record:
            errors.append(f"{path.name}: missing required field '{key}'")

    if schema.get("additionalProperties") is False:
        for key in record:
            if key not in props:
                errors.append(f"{path.name}: unexpected field '{key}'")

    for key, val in record.items():
        if key not in props:
            continue
        spec = props[key]
        expected_type = spec.get("type")
        if expected_type == "string":
            if not isinstance(val, str):
                errors.append(f"{path.name}: '{key}' must be string")
                continue
            if "minLength" in spec and len(val.strip()) < spec["minLength"]:
                errors.append(f"{path.name}: '{key}' shorter than minLength {spec['minLength']}")
            if "pattern" in spec and not re.search(spec["pattern"], val):
                errors.append(f"{path.name}: '{key}' value '{val}' failed pattern {spec['pattern']}")
            if "enum" in spec and val not in spec["enum"]:
                errors.append(f"{path.name}: '{key}' value '{val}' not in {spec['enum']}")
        elif expected_type == "array":
            if not isinstance(val, list):
                errors.append(f"{path.name}: '{key}' must be array")
                continue
            if "minItems" in spec and len(val) < spec["minItems"]:
                errors.append(f"{path.name}: '{key}' has fewer than {spec['minItems']} items")
            item_type = spec.get("items", {}).get("type")
            if item_type == "string" and not all(isinstance(x, str) and x.strip() for x in val):
                errors.append(f"{path.name}: '{key}' items must be non-empty strings")

    if record.get("iso2") != path.stem:
        errors.append(f"{path.name}: iso2 '{record.get('iso2')}' does not match filename '{path.stem}'")

    return errors


def validate_skill_frontmatter() -> None:
    if not SKILL_MD.is_file():
        fail("Missing skills/locuskit/SKILL.md")
    text = SKILL_MD.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
    if not m:
        fail("SKILL.md missing valid YAML frontmatter block")
    fm = m.group(1)
    for field in ("name: locuskit", "description:", "metadata:", "version: 0.1.0"):
        if field not in fm:
            fail(f"SKILL.md frontmatter missing '{field}'")


def validate_markdown_links() -> int:
    md_files = [
        ROOT / "README.md",
        SKILL_MD,
        *sorted((ROOT / "skills" / "locuskit" / "references").glob("*.md")),
        *sorted((ROOT / "docs").glob("*.md")),
        *sorted((ROOT / "examples").glob("*.md")),
    ]
    checked = 0
    broken: list[str] = []
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)#]+)(?:#[^)]+)?\)")
    for md in md_files:
        if not md.is_file():
            broken.append(f"Missing expected markdown file: {md.relative_to(ROOT)}")
            continue
        text = md.read_text(encoding="utf-8")
        # Ignore fenced code blocks so sample snippets aren't parsed as links
        cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in link_re.findall(cleaned):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            checked += 1
            if not resolved.exists():
                broken.append(f"{md.relative_to(ROOT)} -> broken link '{target}'")
    if broken:
        fail("Broken markdown links:\n  " + "\n  ".join(broken))
    return checked


def build_maps_url(
    tier: str,
    place: str,
    lat: float | None = None,
    lng: float | None = None,
) -> tuple[str, str | None, float | None, float | None]:
    """Enforce LocusKit anti-hallucination gate for Google Maps URLs."""
    if tier == "EXACT":
        if lat is None or lng is None:
            raise ValueError("EXACT tier requires verified lat/lng")
        return (
            f"https://www.google.com/maps?q={lat},{lng}",
            f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={lat},{lng}",
            lat,
            lng,
        )
    # Never emit coordinates outside EXACT tier
    q = urllib.parse.quote(place, safe="")
    return f"https://www.google.com/maps/search/?api=1&query={q}", None, None, None


def score_clues(records: list[dict], obs: dict) -> list[tuple[str, int]]:
    scores: list[tuple[str, int]] = []
    for r in records:
        s = 0
        if obs.get("tld") and obs["tld"] == r["tld"]:
            s += 5
        if obs.get("calling_code") and obs["calling_code"] == r["calling_code"]:
            s += 4
        if obs.get("driving_side") and obs["driving_side"] == r["driving_side"]:
            s += 2
        if obs.get("script") and obs["script"] in r["scripts"]:
            s += 3
        blob = " ".join(
            [
                r["road_markings"],
                r["bollards"],
                r["poles_and_lights"],
                r["license_plates"],
                r["signage"],
                " ".join(r.get("diacritics", [])),
                " ".join(r.get("street_suffixes", [])),
            ]
        ).lower()
        for kw in obs.get("keywords", []):
            if kw.lower() in blob:
                s += 2
        scores.append((r["iso2"], s))
    scores.sort(key=lambda x: (-x[1], x[0]))
    return scores


def run_smoke_tests(records: list[dict]) -> None:
    scenarios = [
        {
            "name": "Sweden (Nordic dashed outer lines + .se)",
            "expected": "SE",
            "obs": {
                "tld": ".se",
                "calling_code": "+46",
                "driving_side": "right",
                "keywords": ["short dashed white outer", "4 stripes", "gatan", "ä"],
            },
        },
        {
            "name": "India (Devanagari + LHT + .in + NH milestone)",
            "expected": "IN",
            "obs": {
                "tld": ".in",
                "calling_code": "+91",
                "driving_side": "left",
                "script": "Devanagari",
                "keywords": ["yellow/white", "marg", "green electric-vehicle"],
            },
        },
        {
            "name": "Japan (Hiragana + kei yellow + vertical pole wrap)",
            "expected": "JP",
            "obs": {
                "tld": ".jp",
                "calling_code": "+81",
                "driving_side": "left",
                "script": "Hiragana",
                "keywords": ["vertical yellow-and-black", "kei cars", "止まれ"],
            },
        },
    ]

    for sc in scenarios:
        ranked = score_clues(records, sc["obs"])
        top_iso, top_score = ranked[0]
        if top_iso != sc["expected"]:
            fail(f"Scenario '{sc['name']}' ranked {top_iso} ({top_score}) instead of {sc['expected']}")
        # Verify anti-hallucination gate refuses coords on COUNTRY_ONLY
        url, sv, lat, lng = build_maps_url("COUNTRY_ONLY", top_iso)
        if lat is not None or lng is not None or sv is not None or "search/?api=1&query=" not in url:
            fail(f"Anti-hallucination gate failed for COUNTRY_ONLY on {top_iso}: {(url, sv, lat, lng)}")
        print(f"  PASS scenario: {sc['name']} -> #{1} {top_iso} (score {top_score}) | Maps search OK")

    # Verify EXACT mode with explicit GPS (e.g., EXIF path)
    exact_url, sv_url, elat, elng = build_maps_url("EXACT", "Stockholm", 59.3293, 18.0686)
    assert exact_url == "https://www.google.com/maps?q=59.3293,18.0686"
    assert sv_url == "https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=59.3293,18.0686"
    assert elat == 59.3293 and elng == 18.0686

    try:
        build_maps_url("EXACT", "NoGPS", None, None)
        fail("EXACT mode must raise ValueError when lat/lng are missing")
    except ValueError:
        pass
    print("  PASS gate: EXACT tier enforces verified coordinates and blocks null coords")


def main() -> None:
    if not SCHEMA_PATH.is_file():
        fail("Missing clues/schema.json")
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))

    json_files = sorted(COUNTRIES_DIR.glob("*.json"))
    if len(json_files) < 25:
        fail(f"Expected at least 25 country clue files, found {len(json_files)}")

    all_errors: list[str] = []
    records: list[dict] = []
    seen_iso: set[str] = set()
    seen_names: set[str] = set()

    for path in json_files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            all_errors.append(f"{path.name}: invalid JSON ({exc})")
            continue
        all_errors.extend(validate_against_schema(data, schema, path))
        iso = data.get("iso2", "")
        name = data.get("name", "")
        if iso in seen_iso:
            all_errors.append(f"{path.name}: duplicate iso2 '{iso}'")
        if name.lower() in seen_names:
            all_errors.append(f"{path.name}: duplicate name '{name}'")
        seen_iso.add(iso)
        seen_names.add(name.lower())
        records.append(data)

    if all_errors:
        fail("Schema validation errors:\n  " + "\n  ".join(all_errors))

    validate_skill_frontmatter()
    links_checked = validate_markdown_links()
    print(f"PASS schema: {len(records)}/{len(json_files)} country clue records valid (0 duplicates)")
    print(f"PASS skill: SKILL.md frontmatter valid")
    print(f"PASS links: {links_checked} internal markdown links verified")
    run_smoke_tests(records)
    print("VERDICT: PASS")


if __name__ == "__main__":
    main()

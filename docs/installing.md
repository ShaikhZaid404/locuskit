# Installing LocusKit (`v0.1`)

LocusKit is distributed as a portable Agent Skill (`skills/locuskit/` + `clues/countries/*.json`). No API keys or proprietary runtimes are required.

---

## Option 1 — Clone Once, Reuse Across Tools

```bash
git clone https://github.com/ShaikhZaid404/locuskit.git
cd locuskit
python3 tests/validate_clues.py
```

The validator uses **Python 3 standard library only** (`json`, `re`, `pathlib`, `urllib.parse`) and verifies all 25 country clue files, `SKILL.md` frontmatter, markdown links, and 3 sample clue scenarios.

---

## Option 2 — Install Into Your Agent Skill Directory

Copy `skills/locuskit` (and optionally symlink or copy `clues/` adjacent to it so relative `../../clues/countries/*.json` links remain intact):

### Antigravity (`agy`)

```bash
mkdir -p ~/.gemini/config/skills
cp -r skills/locuskit ~/.gemini/config/skills/locuskit
```

Invoke naturally by asking:
> *"Use LocusKit in `osint` mode to locate this street photo."*  
> *"Analyze this screenshot with LocusKit `--mode geoguessr`."*

### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -r skills/locuskit ~/.claude/skills/locuskit
```

### Codex CLI / OpenAI Agents

```bash
mkdir -p ~/.codex/skills
cp -r skills/locuskit ~/.codex/skills/locuskit
```

### Cursor / Project-Local Rule

Copy `skills/locuskit/SKILL.md` and `skills/locuskit/references/` into `.cursor/rules/locuskit/` or reference the cloned repo path inside your project instructions.

---

## Optional Local Tools (For Stage 1 EXIF & Stage 5 Maps)

- **`exiftool`** or **`Pillow` (`pip install pillow`)**: enables local zero-upload GPS metadata checking before visual reasoning.
- **Outbound HTTP access** (optional): allows Stage 5 single-query reverse geocoding or verification via OpenStreetMap Nominatim (`<= 1 req/sec`, descriptive `User-Agent`).

> **Note:** LocusKit `v0.1` is **AI Skill only**. A standalone `locus` CLI runner (`locus scan`, `locus exif`, `locus clues`) is planned for `v0.2` — see [roadmap.md](roadmap.md).

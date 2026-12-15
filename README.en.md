<p align="center">
  <a href="./README.md">简体中文</a> · <strong>English</strong>
</p>

<h1 align="center">bela-skills · Bela Li's Agent Skills</h1>

<p align="center">
  <strong>Ten curated Agent Skills by Bela Li (AI Creator & PM) — covering talking-head video editing, B-roll direction, chapter progress bars, hand-drawn diagrams, video-frame art, WeChat Channels breakdown, app icon extraction, handwriting fonts, and batch image compression.</strong>
</p>

<p align="center">
  <a href="https://skills.sh/belalee-ai/bela-skills"><img src="https://skills.sh/b/belalee-ai/bela-skills" alt="skills.sh"></a>
</p>

<p align="center">
  <a href="#30-second-start"><strong>30-Second Start</strong></a>
  &nbsp;·&nbsp;
  <a href="#browse-by-task">Browse by Task</a>
  &nbsp;·&nbsp;
  <a href="#visual-examples">Examples</a>
  &nbsp;·&nbsp;
  <a href="#installation">Installation</a>
  &nbsp;·&nbsp;
  <a href="#prerequisites--boundaries">Prerequisites</a>
  &nbsp;·&nbsp;
  <a href="#changelog">Changelog</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/belalee-ai/belalee-ai/blob/main/README.en.md">Profile</a>
</p>

---

## 30-Second Start

### Option 1: Let Your AI Agent Pick & Install (Recommended)
Paste this prompt into Claude Code, Codex, Cursor, Antigravity, or Gemini CLI:

```text
Please read README.md and skills.json from https://github.com/belalee-ai/bela-skills.
Recommend 1-3 skills that best fit my task, explain any required external tools,
and install my chosen skill(s) into the current project.
```

### Option 2: Install via CLI
Install a single skill (for example, hand-drawn comics & diagrams) in your project folder:

```bash
npx skills add belalee-ai/bela-skills --skill bela-hand-comic
```

Then ask an image-capable agent:

> Use `bela-hand-comic` to turn this workflow into a clean white-background hand-drawn flowchart, marking decision branches and rework arrows clearly.

Or run `npx skills add belalee-ai/bela-skills` to browse and select interactively in your terminal.

---

## Browse by Task

### Overview

| Category | Count | Best For |
| --- | ---: | --- |
| [Video Production](#video-production) | 2 | Talking-head editing, timeline handoff, B-roll planning |
| [Motion & Visuals](#motion--visuals) | 6 | Chapter progress bars, hand-drawn explainers, frame-to-art, app icons, handwriting fonts |
| [Analysis & Archiving](#analysis--archiving) | 1 | Downloading WeChat Channels videos with timecoded transcripts & illustrated breakdowns |
| [Everyday Utilities](#everyday-utilities) | 1 | Batch image compression, resizing, and format conversion |
| Topic & Script / Reading & Comms / Publishing / Briefings | 0 | Retired during the 2026-12-12 slimming — see [docs/MIGRATION.md](docs/MIGRATION.md#历史版本) for archived snapshots |

### Video Production

| What you want to do | Skill | Output |
| --- | --- | --- |
| Edit a vertical talking-head video or resume an existing cut | [Personal Video Editing 2.0 · `bela-video-editing`](skills/bela-video-editing/SKILL.md) | Ready-to-post MP4, motion accents, or editable MCP timeline |
| Plan and produce B-roll cutaways for narration | [B-roll Director · `bela-broll`](skills/bela-broll/SKILL.md) | Timestamped visual plan, 5 curated styles, and staged assets |

### Motion & Visuals

| What you want to do | Skill | Output |
| --- | --- | --- |
| Add speech-synced chapter navigation to tutorials | [Chapter Progress Bar · `bela-jindutiao`](skills/bela-jindutiao/SKILL.md) | Word-timed progress overlay with optional companion character |
| Illustrate Bela's recurring character IP | [Bela Character IP · `bela-ip-pic`](skills/bela-ip-pic/SKILL.md) | Style-locked hand-drawn illustrations (author IP only) |
| Explain a concept or draw a visual story | [Hand-Drawn Comic · `bela-hand-comic`](skills/bela-hand-comic/SKILL.md) | Hand-drawn comics, knowledge cards, flowcharts, and comparison tables |
| Turn one video frame into traceable editorial art | [VideoFrame Art · `bela-videoframe-art`](skills/bela-videoframe-art/SKILL.md) | Full-res selected reference frame + style-translated artwork |
| Grab clean official app icons | [App Icon Picker · `bela-app-icon-picker`](skills/bela-app-icon-picker/SKILL.md) | 1024px transparent iOS-rounded PNGs from local `.app` or App Store |
| Turn a photo of handwriting into an installable font | [Draw Your Font · `bela-draw-your-font`](skills/bela-draw-your-font/SKILL.md) | Installable TTF plus optional WOFF, WOFF2, and CSS |

### Analysis & Archiving

| What you want to do | Skill | Output |
| --- | --- | --- |
| Download & dissect WeChat Channels videos | [WeChat Channels Analyzer · `bela-wechat-channel-video-download-and-analysis`](skills/bela-wechat-channel-video-download-and-analysis/SKILL.md) | MP4, verified transcript, and illustrated breakdown saved locally or to Feishu/Lark |

### Everyday Utilities

| What you want to do | Skill | Output |
| --- | --- | --- |
| Batch-compress a folder of photos | [TinyPNG Batch · `bela-tiny-png`](skills/bela-tiny-png/SKILL.md) | Compressed images resized across social presets or converted to WebP/AVIF |

---

## Visual Examples

<table>
<tr>
<td width="50%"><a href="skills/bela-hand-comic/references/diagram-demos.md"><img src="docs/previews/bela-hand-comic-flowchart.webp" alt="Ink-on-white hand-drawn flowchart showing character design steps"></a><br><b>Hand-Drawn Comic · Flowchart</b><br>Branches and rework arrows on a crisp white canvas.</td>
<td width="50%"><a href="skills/bela-hand-comic/references/diagram-demos.md"><img src="docs/previews/bela-hand-comic-knowledge-card.webp" alt="Minimal hand-drawn knowledge card illustrating module structure"></a><br><b>Hand-Drawn Comic · Knowledge Card</b><br>Clear visual hierarchy for technical explainers.</td>
</tr>
<tr>
<td width="50%"><a href="skills/bela-jindutiao/SKILL.md"><img src="docs/previews/bela-jindutiao-preview.png" alt="Static preview of three-chapter speech progress bar"></a><br><b>Chapter Progress Bar · Preview</b><br>Deterministic progress bar synced to real word timestamps in production.</td>
<td width="50%"><a href="skills/bela-broll/references/style-routing.md"><img src="skills/bela-broll/assets/styles/s02-apple-minimal-triptych.png" alt="B-roll S02 minimal sticker style reference sheet"></a><br><b>B-roll · Minimal Sticker Reference</b><br>One of five bundled visual style directions.</td>
</tr>
</table>

---

## Installation

Requires Node.js & npm (`skills` CLI 1.8.1 requires **Node.js ≥ 22.20.0**; see [vercel-labs/skills](https://github.com/vercel-labs/skills) for updates).

```bash
# List all available skills
npx skills add belalee-ai/bela-skills --list

# Install one skill for a specific agent (codex, claude-code, cursor, gemini-cli, etc.)
npx skills add belalee-ai/bela-skills --skill bela-video-editing -a codex

# Install multiple companion skills together
npx skills add belalee-ai/bela-skills --skill bela-video-editing --skill bela-broll
```

<details>
<summary><strong>Global install, install all, and manual copy fallback</strong></summary>

```bash
# Global install for Claude Code
npx skills add belalee-ai/bela-skills --skill bela-hand-comic -a claude-code -g

# Select all 10 skills interactively
npx skills add belalee-ai/bela-skills --skill '*'
```

Manual copy when `npx` is unavailable (preserve full subdirectories including scripts and assets):

```bash
git clone --depth 1 https://github.com/belalee-ai/bela-skills.git /tmp/bela-skills
mkdir -p .claude/skills
cp -r /tmp/bela-skills/skills/bela-hand-comic .claude/skills/
```

</details>

---

## Prerequisites & Boundaries

Installing a skill provides instructions, scripts, and bundled references; external software, API keys, and image/video generation quotas are provided by your host environment.

| Skill | Requirements |
| --- | --- |
| `bela-video-editing` | FFmpeg, motion renderer (HyperFrames/Remotion), or timeline MCP depending on route; pair with `bela-jindutiao` for chapter bars. |
| `bela-broll` | Script or timeline plus a chosen visual backend ([backend-routing.md](skills/bela-broll/references/backend-routing.md)). |
| `bela-jindutiao` | Final narration audio & word timestamps; supports transparent alpha video export (`HyperFrames`/`Remotion`) or editable timelines (`ChatCut`/`Editroom`). |
| `bela-hand-comic`, `bela-ip-pic` | Dynamically routes to host-native or configured reference-image generators with mandatory post-generation visual Self-QA (`bela-ip-pic` is specifically for Bela's personal IP). |
| `bela-videoframe-art` | Python ≥ 3.9, Pillow, FFmpeg/ffprobe; supports optional native video pre-scan and universal reference-image editor routing. |
| `bela-app-icon-picker` | Python 3 + Pillow; internet access for App Store lookups. |
| `bela-draw-your-font` | Node.js ≥ 18; builds fonts locally. Adapted from [draw-your-font](https://github.com/danilo-znamerovszkij/draw-your-font) ([MIT](skills/bela-draw-your-font/LICENSE)). |
| `bela-wechat-channel-video-download-and-analysis` | RedFox (`REDFOX_API_KEY`) or Qiaomu downloader; prefers **native multimodal audio+video analysis** (FFmpeg only) with offline Whisper + Hypit fallback; optional Lark CLI ([setup guide](skills/bela-wechat-channel-video-download-and-analysis/references/setup-and-updates.md)). |
| `bela-tiny-png` | **Local zero-key offline engine by default** (Python 3 + Pillow, no uploads, no quota limits); optional `--engine tinypng` cloud mode with a TinyPNG API key. |

---

## Protocol for AI Agents

1. Read [`skills.json`](skills.json) (`name`, `title`, `summary`, `category`, `path`) and propose 1–3 candidates if the user's goal is broad.
2. Run `npx skills add belalee-ai/bela-skills --skill <name>` inside the project directory (pass `--skill` and `-a <agent>` in non-interactive environments; add `-g` only when asked).
3. If `npx` cannot run, copy the complete `skills/<name>/` folder with all references and assets.
4. Verify installed files, report any unconfigured external tools honestly, and remind the user to start a fresh session.

---

## Changelog

- **2026-12-14 (Agent Skills Standardization & Repo Slimming)**: Aligned the repo root and all 10 skill folders to the Agent Skills spec — removed exposed maintainer tooling (`.agents/`, `.claude/`, `skills-lock.json`), stale internal notes (`MEMORY.md`, `CLAUDE.md`), non-standard `agents/openai.yaml`, and non-runtime docs/tests inside skill bundles; moved previews & migration log into `docs/`, unit tests into `tests/`, added root `LICENSE`, standardized `metadata.version` & ASCII asset filenames, and compressed oversized PNG assets.
- **2026-12-14 (Modern Model & Local Upgrades)**: Upgraded 7 skills — added default local zero-key offline engine to `bela-tiny-png`, native multimodal direct audio+video analysis to `bela-wechat-channel-video-download-and-analysis`, universal multimodal routing + visual Self-QA to `bela-hand-comic` / `bela-ip-pic` / `bela-videoframe-art`, and `HyperFrames` transparent overlay support to `bela-jindutiao` & `bela-broll`.
- **2026-12-14 (Bilingual Docs)**: Added full English `README.en.md` with top language switcher, refreshed AI-assisted install flow, and fixed legacy repository links in `MIGRATION.md` & `skills.json`.
- **2026-12-12**: Streamlined collection to 10 high-leverage skills and added task-based navigation & visual examples ([docs/MIGRATION.md](docs/MIGRATION.md)).
- **2026-12-10**: Trimmed `bela-video-editing` references and introduced pre-delivery visual Self-QA gates.
- **2026-11-15**: Standardized all skills under `skills/<name>/` and enabled `skills.sh` distribution.

---

[skills.sh Collection](https://skills.sh/belalee-ai/bela-skills) · [Machine Catalog `skills.json`](skills.json) · [Migration Log](docs/MIGRATION.md) · [Maintainer Guide](AGENTS.md) · [MIT License](LICENSE)

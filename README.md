# Viral Animated Video Generator — AI Agent Skill for 2D Comedy-Action Shorts, Reels & YouTube Shorts

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-blue?style=flat-square)](./SKILL.md)
[![Release](https://img.shields.io/github/v/release/Dibakar49/viral-animated-video-generator?style=flat-square&color=ff5478)](https://github.com/Dibakar49/viral-animated-video-generator/releases)
[![Standard](https://img.shields.io/badge/Standard-AgentSkills.io-6e56cf?style=flat-square)](https://agentskills.io)
[![Format](https://img.shields.io/badge/Output-1080×1920_@_30fps-00b894?style=flat-square)](#technical-specifications)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](./LICENSE)

**Viral Animated Video Generator** (`viral-animated-video-generator`) is a reference-driven, template-free **AI Agent Skill & Video Production Pipeline** that turns any story idea, app description, or script prompt into a broadcast-ready **30–90 second vertical (`9:16`, `1080×1920`, 30 fps) 2D anime-parody comedy-action short** optimized for **YouTube Shorts, Instagram Reels, and TikTok**.

Instead of stiff slideshows or repetitive templates, every shot follows a proven **Two-Mode Comedy-Sakuga Retention Formula** extracted from **48 analyzed animation frames** ([`references/frames/`](references/frames/)) and codified in [`references/STYLE_BIBLE.md`](references/STYLE_BIBLE.md) — combining **fluid squash-and-stretch character animation**, **2-bone articulated limbs**, **live eye pupil tracking**, **1–2 frame B&W impact cuts**, **kinetic upper-safe captions**, and **broadcast-EQ voiceover + custom DSP musical BGM & SFX**.

---

## Live Output Demo (Generated Directly With This Skill)

<p align="center">
  <img src="assets/demo-preview.gif" width="280" alt="Viral Animated Video Generator — 2D Anime Comedy-Action Demo Preview" />
</p>

> **Watch Full HD 1080×1920 @ 30fps Demo (with Expressive Voiceover, Synth BGM & SFX):**
> Download [`viral-animated-video-generator-demo.mp4`](https://github.com/Dibakar49/viral-animated-video-generator/releases/latest) from the **[Latest GitHub Release (v2.1.0)](https://github.com/Dibakar49/viral-animated-video-generator/releases)**.

---

## Why Viral Animated Video Generator?

Most automated video tools fail on social feeds because they use robotic text-to-speech, generic stock clips, static 8-second slides, and cluttered layouts. **Viral Animated Video Generator** solves every retention bottleneck out of the box:

- **0–3s Explosive Retention Hook:** Never starts with a slow sitting shot. Opens immediately on Frame 1 with high-contrast visual energy, squash-and-stretch drops, radial speed lines, and a curiosity hook.
- **1.5–2.8s Micro-Cut Cadence:** Automatically splits long beats into rapid camera push-ins, Dutch tilts, reaction close-ups, and UI prop pop-ins so viewers never swipe away.
- **Two-Mode Tonal Whiplash (~80% Comedy / ~20% Sakuga):** Bright, ultra-readable pastel ice-cyan comedy staging (`#d2eef3` → `#a8c6cc`) contrasted with sudden heavy-inked anime close-ups (`#040b25` → `#283a6a`) and **1–2 frame B&W impact cuts**.
- **100% Original, Copyright-Free Characters:** Designs bespoke cel-shaded characters with articulated 2-bone arms/legs, flowing scarves/hair, pupil tracking, lip-sync mouth bounce, and dust puffs — never copying third-party IP.
- **Broadcast Storyteller Audio Pipeline:** Expressive multi-language TTS (`edge-tts` English, Hindi, Hinglish, etc.) with per-line rate/pitch dynamics, warm FFmpeg EQ + compression, `scipy.signal`-filtered musical chord pads & melodies, and sidechain speech-ducked SFX.
- **Strict Workspace Hygiene:** All intermediate audio chunks, QA frames, and scripts live inside an isolated per-project folder, keeping your skill directory clean.

---

## Visual Style Showcase (Reference Bible)

| Pastel Comedy Stage (~80%) | Warm Cream Reveal Card | 1–2 Frame B&W Impact Cut | Heavy-Inked Sakuga Aura (~20%) |
| :---: | :---: | :---: | :---: |
| <img src="references/frames/frame_0001.png" width="175" alt="Pastel stage comedy mode" /> | <img src="references/frames/frame_0009.png" width="175" alt="Warm cream reveal card" /> | <img src="references/frames/frame_0018.png" width="175" alt="B&W diagonal impact cut" /> | <img src="references/frames/frame_0035.png" width="175" alt="Dark navy sakuga power-up" /> |
| `#d2eef3` → `#a8c6cc` airy backdrop + `#7a8c90` contact shadow | `#f5ebd6` → `#e6d7b9` radial comic rays + foreground reveal | Pure `#000000` / `#ffffff` geometric slash & starburst | `#040b25` → `#283a6a` vertical energy + ink cross-hatching |

---

## Quick Installation

### 1. Install via Agent Skills CLI (`npx skills`)

Compatible with **Google Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, and **OpenAI Codex**:

```bash
# Interactive install (pick your target AI coding agent)
npx skills add Dibakar49/viral-animated-video-generator

# Install globally for Google Antigravity
npx skills add Dibakar49/viral-animated-video-generator -a antigravity -g

# Install for Claude Code
npx skills add Dibakar49/viral-animated-video-generator -a claude-code

# Install for Cursor
npx skills add Dibakar49/viral-animated-video-generator -a cursor
```

### 2. Install From GitHub Release Package

Download the pre-packaged release archive **`viral-animated-video-generator-v2.1.0.zip`** from **[Releases](https://github.com/Dibakar49/viral-animated-video-generator/releases)** and extract it into your agent's skills directory:

| AI Agent | Project-Level Path | Global Path |
| :--- | :--- | :--- |
| **Google Antigravity** | `.agents/skills/viral-animated-video-generator/` | `~/.gemini/antigravity/skills/viral-animated-video-generator/` |
| **Claude Code** | `.claude/skills/viral-animated-video-generator/` | `~/.claude/skills/viral-animated-video-generator/` |
| **Cursor** | `.cursor/skills/viral-animated-video-generator/` | `~/.cursor/skills/viral-animated-video-generator/` |
| **GitHub Copilot** | `.github/skills/viral-animated-video-generator/` | `~/.copilot/skills/viral-animated-video-generator/` |
| **OpenAI Codex** | `.codex/skills/viral-animated-video-generator/` | `~/.codex/skills/viral-animated-video-generator/` |

### 3. Python Environment & Rendering Dependencies

```bash
# Clone & install Python audio/video dependencies
git clone https://github.com/Dibakar49/viral-animated-video-generator.git
cd viral-animated-video-generator
pip install -e .
```

**System Requirements:**
- **Python 3.10+** (`edge-tts`, `numpy`, `scipy`, `pillow`, `pycairo`, `PyGObject` / `PangoCairo`)
- **FFmpeg** (`libx264` video encoder + `aac` audio encoder)

---

## 5-Stage Production Pipeline

Every time an AI agent executes this skill, it follows a strict, deterministic workflow defined in [`SKILL.md`](SKILL.md):

1. **Mandatory Reference Inspection:** Reads [`references/FRAME_ANALYSIS.md`](references/FRAME_ANALYSIS.md), [`references/STYLE_BIBLE.md`](references/STYLE_BIBLE.md), and representative frames (`frame_0001.png`, `frame_0009.png`, `frame_0010.png`, `frame_0018.png`, `frame_0035.png`, `frame_0045.png`) before generating any shot.
2. **Curiosity Hook & Micro-Cut Beat Sheet:** Writes a conversational 12–24 beat script with a 0–3s visual cliffhanger, comedic escalation, warm reveal card, sakuga climax, and memorable CTA.
3. **Expressive Voiceover & DSP Audio Master:** Synthesizes per-line modulated voiceover (`hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-US-AndrewNeural`, etc.), applies warm EQ + compression (`85 Hz` highpass, `210 Hz` warmth, `3.2 kHz` presence), synthesizes lowpassed chord pads + arpeggio plucks via `scipy.signal`, and mixes filtered whoosh/impact/chime/riser SFX with smooth speech ducking.
4. **30 fps High-Craft Animation & Kinetic Captions:** Renders `1080×1920` frames with squash-and-stretch motion, 2-bone articulated limbs, pupil tracking, lip-sync, animated UI overlays, and auto-wrapped upper-safe outlined captions (`<= 880 px` width) piped straight into FFmpeg (`-crf 18`).
5. **Visual QA & Cleanup:** Extracts sample frames from the final `.mp4` to verify palette luma, ink crispness, caption wrapping, and audio sync, then cleans temporary files.

---

## Prompt Cookbook (Ready-to-Use Examples)

Try prompting your agent with any of these:

- **Mobile App / SaaS Promo Reel:**
  > *"Use `viral-animated-video-generator` to create a 45s vertical 9:16 animated Reel for my kids math app **Sumaway** (100 levels, 5 worlds, offline play, parent dashboard) in energetic Hinglish, ending with a 'Link in Instagram bio' CTA."*
- **YouTube Shorts Explainer / EdTech:**
  > *"Generate a 60-second 2D comedy-action animated short explaining how DNS works using original characters, a warm light-beam reveal, and a sakuga boss battle against a DDoS monster."*
- **Storytime / Creator Growth Short:**
  > *"Make a 40s viral short showing a tired developer turning one prompt into a 30fps animated short with squash-and-stretch character movement and custom synth music."*

---

## Technical Specifications

| Parameter | Target Standard |
| :--- | :--- |
| **Resolution & Aspect Ratio** | `1080 × 1920` px (`9:16` full-bleed vertical, zero letterbox bars) |
| **Frame Rate & Codec** | `30 fps`, H.264 (`libx264`, `yuv420p`, `-crf 18`, `+faststart`) |
| **Audio Master** | `48,000 Hz` stereo AAC (`192 kbps`), sidechain speech-ducked BGM + filtered SFX |
| **Pastel Stage Palette** | `#d2eef3` center → `#a8c6cc` edge vignette (median luma `0.83–0.89`) |
| **Sakuga Dark Aura Palette** | `#040b25` midnight navy → `#283a6a` aura blue + `#d49538` golden rim |
| **Action Clash Palette** | `#3a527a` steel blue sky → `#e8d08e` warm golden horizon |
| **Ink Linework** | Pure black (`#000000`), `4–6 px` outer silhouettes, `2–3 px` inner details |
| **Safe Caption Zone** | Upper-safe zone, bold sans-serif white fill + thick black outline, wrapped `<= 880 px` |

---

## Repository Structure

```text
viral-animated-video-generator/
├── SKILL.md                              # Agent skill metadata, triggers & production rules
├── README.md                             # Documentation, demo preview & installation guide
├── package.json                          # Agent Skills / Node package metadata
├── pyproject.toml                        # Python packaging & CLI entrypoints (viral-qa)
├── .gitattributes                        # Linguist config for clean Python language stats
├── LICENSE                               # MIT License
├── .gitignore                            # Excludes virtualenvs, renders & temp artifacts
├── .github/
│   └── workflows/
│       └── validate-skills.yml           # CI validation for scripts/, SKILL.md & links
├── scripts/
│   ├── __init__.py
│   ├── voice_studio.py                   # Edge-TTS per-line synthesizer & FFmpeg broadcast EQ
│   ├── audio_dsp.py                      # scipy.signal musical BGM, filtered SFX & ducking
│   ├── render_engine.py                  # Style-Bible pycairo primitives & kinetic captions
│   └── qa_verify.py                      # ffprobe, luma & ink-ratio verification CLI
├── assets/
│   └── demo-preview.gif                  # Animated showcase preview for README
└── references/
    ├── STYLE_BIBLE.md                    # Exact hex palettes, ink weights, FX & pacing rules
    ├── FRAME_ANALYSIS.md                 # Quantitative breakdown of all 48 reference frames
    └── frames/
        └── frame_0001.png .. 0048.png    # Visual style reference library
```

---

## Frequently Asked Questions (FAQ)

- **Does this skill copy copyrighted cartoon characters?**
  No. Both `SKILL.md` and `STYLE_BIBLE.md` strictly prohibit copyrighted IP. The 48 reference frames are analyzed purely for line weight, cel shading, pastel palette, pacing, and FX timing — every generated video creates 100% original characters.
- **Which languages are supported for voiceovers?**
  Any language supported by Microsoft Edge Neural TTS (`edge-tts`), including English (`en-US-AndrewNeural`, `en-IN-NeerjaExpressiveNeural`), Hindi/Hinglish (`hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`), Spanish, Japanese, and more.
- **Does it require paid video APIs?**
  No! Audio synthesis (`edge-tts` + `scipy.signal`), vector character animation (`pycairo` + `PangoCairo`), and video encoding (`ffmpeg`) run 100% locally and free, while optionally supporting AI image generators when available.

---

## Keywords & Discovery

`viral animated video generator` • `ai video generator` • `ai animated shorts` • `youtube shorts automation` • `instagram reels automation` • `tiktok video generator` • `text to video` • `2d anime animation` • `agent skills` • `skills.sh` • `claude code skill` • `antigravity skill` • `cursor skill` • `github copilot skill` • `python animation` • `ffmpeg`

---

## License

Licensed under the [MIT License](./LICENSE).

# AI Animated Shorts — Agent Skill for 2D Comedy-Action Reels & YouTube Shorts

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-blue?style=flat-square)](./SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-AgentSkills.io-6e56cf?style=flat-square)](https://agentskills.io)
[![Format](https://img.shields.io/badge/Video-1080×1920_@_30fps-ff5478?style=flat-square)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](./LICENSE)

A reference-driven **AI Agent Skill** (`ai-animated-shorts`) for producing high-retention, viral **30–90s vertical (`9:16`, `1080×1920`, 30 fps) 2D anime-parody comedy-action shorts** for YouTube Shorts, Instagram Reels, and TikTok.

Instead of rigid code templates, every visual rule — pastel comedy staging, sudden heavy-inked **sakuga** close-ups, **1–2 frame B&W impact cuts**, speed lines, original cel-shaded characters, fast micro-cut pacing (`1.5–2.8s`), and broadcast audio — is governed directly by **48 analyzed reference frames** in [`references/frames/`](references/frames/) and [`references/STYLE_BIBLE.md`](references/STYLE_BIBLE.md).

---

## Visual Style Showcase (2-Mode Tonal Whiplash)

| Pastel Comedy Stage (~80%) | Warm Cream Reveal Card | 1–2 Frame B&W Impact Cut | Heavy-Inked Sakuga Aura (~20%) |
| :---: | :---: | :---: | :---: |
| <img src="references/frames/frame_0001.png" width="170" alt="Pastel stage comedy mode" /> | <img src="references/frames/frame_0009.png" width="170" alt="Warm cream reveal card" /> | <img src="references/frames/frame_0018.png" width="170" alt="B&W diagonal impact cut" /> | <img src="references/frames/frame_0035.png" width="170" alt="Dark navy sakuga power-up" /> |
| `#d2eef3` → `#a8c6cc` stage + soft ground shadow | `#f5ebd6` → `#e6d7b9` radial rays | Pure `#000000` / `#ffffff` slash & starburst | `#040b25` → `#283a6a` hatching & rim light |

> **100% Original Characters:** Reference frames are used strictly for visual craft (palette, line weight, shading, pacing, and FX). Every generated video designs **original, copyright-free characters** and story-specific dynamic props.

---

## Quick Installation

Install directly using the open **Agent Skills CLI** (`npx skills`):

```bash
# Interactive install (choose your coding agent)
npx skills add Dibakar49/ai-animated-shorts

# Install globally for Google Antigravity
npx skills add Dibakar49/ai-animated-shorts -a antigravity -g

# Install for Claude Code
npx skills add Dibakar49/ai-animated-shorts -a claude-code

# Install for Cursor
npx skills add Dibakar49/ai-animated-shorts -a cursor
```

### Manual Installation

Clone this repository directly into your agent's skills directory:

| Agent | Project Path | Global Path |
| :--- | :--- | :--- |
| **Google Antigravity** | `.agents/skills/ai-animated-shorts/` | `~/.gemini/antigravity/skills/ai-animated-shorts/` |
| **Claude Code** | `.claude/skills/ai-animated-shorts/` | `~/.claude/skills/ai-animated-shorts/` |
| **Cursor** | `.cursor/skills/ai-animated-shorts/` | `~/.cursor/skills/ai-animated-shorts/` |
| **GitHub Copilot** | `.github/skills/ai-animated-shorts/` | `~/.copilot/skills/ai-animated-shorts/` |
| **OpenAI Codex** | `.codex/skills/ai-animated-shorts/` | `~/.codex/skills/ai-animated-shorts/` |

---

## Example Prompts

Once installed, trigger the skill naturally in your agent chat:

- *"Create a 45-second vertical 2D comedy-action animated Reel introducing my math learning app **Sumaway** in Hindi/Hinglish with a link-in-bio CTA."*
- *"Make a 60s 9:16 anime-parody short explaining why students procrastinate and how Pomodoro fixes it, with sakuga twists."*
- *"Turn this product description into a viral 30fps vertical comedy-action animated ad with kinetic captions and sound effects."*

---

## Production Pipeline

1. **Mandatory Reference Inspection:** Reads [`references/FRAME_ANALYSIS.md`](references/FRAME_ANALYSIS.md), [`references/STYLE_BIBLE.md`](references/STYLE_BIBLE.md), and key reference PNGs before designing any shot.
2. **0–3s Hook & Fast Micro-Cut Storyboard:** Opens immediately with high-contrast visual energy and cuts camera framing/action every **1.5–2.8 seconds** across 12–24 micro-beats.
3. **Broadcast Storyteller Audio:** Synthesizes expressive narration (`edge-tts` with per-line rate/pitch dynamics + warm FFmpeg EQ/compression), lush `scipy.signal`-filtered pad/melody BGM, and filtered SFX with sidechain speech ducking.
4. **High-Craft 2D Art & 30 fps Compositing (`1080×1920`):** Renders expressive cel-shaded original characters, animated props, speed lines, light beams, 1–2 frame B&W impact cuts, and auto-wrapped upper-safe kinetic captions (`<= 880 px` width).
5. **Visual QA & Workspace Hygiene:** Inspects extracted MP4 frames directly against the Style Bible, verifies H.264/AAC sync, and cleans temporary working artifacts outside the skill repo.

---

## Repository Structure

```text
ai-animated-shorts/
├── SKILL.md                          # Agent skill metadata & core production rules
├── README.md                         # Human documentation & install guide
├── LICENSE                           # MIT License
├── .gitignore                        # Excludes virtualenvs, renders & temp artifacts
├── .github/
│   └── workflows/
│       └── validate-skills.yml       # CI validation for SKILL.md & relative links
└── references/
    ├── STYLE_BIBLE.md                # Exact hex palettes, ink weights, FX & pacing rules
    ├── FRAME_ANALYSIS.md             # Quantitative & shot-by-shot analysis of 48 frames
    └── frames/
        └── frame_0001.png .. 0048.png
```

---

## Environment Requirements

For local audio synthesis and 30 fps video rendering:

- **Python 3.10+** (`edge-tts`, `numpy`, `scipy`, `Pillow`, `pycairo` / `PangoCairo`)
- **FFmpeg** (`libx264` + `aac` support)
- Optional: an AI image-generation tool for custom keyframe illustrations

---

## License

Licensed under the [MIT License](./LICENSE).

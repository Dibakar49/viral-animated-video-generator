---
name: viral-animated-video-generator
description: Viral Animated Video Generator — produce 30-90s vertical (9:16, 1080x1920, 30fps) 2D anime-parody comedy-action animated shorts, YouTube Shorts, Instagram Reels, TikToks, and app promo animations driven by 48 reference frames and a style bible. Use when the user asks to generate a viral animated video, vertical cartoon short, animated explainer, product promo reel, or AI storytelling short with original cel-shaded characters, squash-and-stretch motion, sakuga tonal shifts, B&W impact cuts, and broadcast-grade voiceover/BGM/SFX.
license: MIT
metadata:
  author: Dibakar49
  version: "2.0.0"
  aspect_ratio: "9:16 (1080x1920)"
  fps: "30"
tags:
  - viral-animated-video-generator
  - ai-animated-shorts
  - animation
  - animated-shorts
  - vertical-video
  - youtube-shorts
  - instagram-reels
  - tiktok-automation
  - 2d-animation
  - anime
  - sakuga
  - edge-tts
  - ffmpeg
  - pycairo
---

# Viral Animated Video Generator — 2D Anime Comedy-Action Short Studio

A reference-driven framework for producing high-retention, viral **30–90s vertical (9:16, `1080×1920`)** 2D animated shorts. Instead of rigid code templates, every visual decision is governed by the 48 analyzed reference frames in `references/frames/`, `references/FRAME_ANALYSIS.md`, and `references/STYLE_BIBLE.md`.

---

## Core Style & Aesthetic Rules (Must Follow)

1. **Two-Mode Tonal Whiplash (The Core Formula):**
   - **Comedy / Stage Mode (~75–80% of shots):** Clean, uncluttered pastel ice-cyan gradient (`#d2eef3` center → `#a8c6cc` edges, luma `0.83–0.89`), soft elliptical ground contact shadow (`#7a8c90`), no horizon clutter, flat cel colors, rounded chibi/cartoon proportions, exaggerated sweat drops, and crisp speech bubbles.
   - **Sakuga / Dramatic Mode (~20–25% of shots):** Sudden switch to sharp angular anime anatomy, dark shadow blocks, ink hatching lines, low/dutch camera angles, and moody painted backdrops (e.g. `#040b25`→`#283a6a` power-up aura or `#3a527a`→`#e8d08e` clash sky).
   - **Rule:** Every 2–3s epic sakuga build-up MUST pay off with an instant snap back to bright pastel comedy defeat.

2. **Bold Crisp Ink Linework:**
   - Pure black ink (`#000000` / `#0a0a0a`) with variable weight: thicker outer silhouette (~4–6 px at 1080p) and thinner inner detail lines (~2–3 px at 1080p).
   - Target ~4–6% dark ink ratio in normal scenes; up to 70–78% in dark aura / B&W impact frames.

3. **1–2 Frame B&W Impact Cuts:**
   - On major hits, reversals, or scene transitions, insert **1–2 frames** of pure `#000000` / `#ffffff` graphic slashes, starbursts, or impact silhouettes instead of slow crossfades.

4. **Minimal Stage, Maximum Expressiveness:**
   - Do NOT draw busy rooms, furniture, or extra background crowds unless a prop is directly part of the gag (e.g., racket, flashlight, portal door).
   - Add a minimal inked ground horizon (`#5a7882`) + dust/snow puffs **only** on landings, craters, or portal exits.

5. **FX & Typography:**
   - **Light beams:** Translucent warm yellow cone (`rgba(255, 240, 170, 0.35)`) tinting affected characters.
   - **Speed lines:** Horizontal lines for side-fleeing; radial edge lines for panic, zoom-ins, and impacts.
   - **Action FX:** Curved cyan/white smear arcs, 4-point impact stars, white oval shockwave rings, cracked craters, translucent wing-blur ovals.
   - **Text & Captions:** Bold rounded sans-serif, **white fill with thick black outline**, placed in the upper-safe zone (above center action, never covering faces). Gadget/item reveals use a warm cream radial card (`#f5ebd6` → `#e6d7b9`) with foreground prop + top title.

6. **Original, Copyright-Free Characters & High-Craft Art (Mandatory):**
   - **NEVER copy or include copyrighted characters** (no Doraemon, Nobita, Suneo, Gian, or any third-party anime/cartoon IP).
   - Take ONLY the **art style, linework, cel shading, expressions, and 2-mode comedy-sakuga contrast** from `references/frames/`.
   - **High-Craft Character & Scene Art:** NEVER draw crude geometric boxes/circles for characters. Generate clean, expressive, hand-inked-style 2D character illustrations / keyframe scenes (using `image-generator` or high-detail layered artwork, **without baked-in text**) featuring organic anatomy, expressive faces/brows, layered hair, clothing folds, hands/fingers, and crisp 2-tone cel shading, then animate and composite them at 30 fps.

7. **100% Dynamic Story-First Scenes (No Forced Reference Gags):**
   - **NEVER copy specific props or gags from the reference frames** (e.g., do NOT force a "Big Light / flashlight" or "portal door" into a tech/history/mystery story where it doesn't belong).
   - Every scene, prop, camera angle, and visual metaphor must be invented dynamically to fit **that specific story** while keeping the reference visual language (pastel stage, bold ink, sakuga close-ups, B&W impact cuts, speed lines).

8. **Powerful 0–3s Hook & Fast Micro-Cut Pacing (Mandatory):**
   - **0–3s Power Hook:** Start immediately on frame 1 with high visual energy and a gripping curiosity hook or shocking contrast — NEVER start with a slow static sitting shot.
   - **Never Hold Any Shot Too Long:** Cut or switch framing/angle/action every **1.5–2.8 seconds** (never 5–12s on one shot!). Keep every single frame alive with smooth camera push-ins, pans, impact shakes, speed lines, sweat drops, or animated UI overlays.
   - **Safe Wrapped Captions:** Always auto-wrap upper-safe captions within `<= 880 px` width (at 1080p) so text NEVER clips off left/right edges; highlight key punch words in accent gold/cyan.

---

## Production Pipeline (Template-Free)

1. **Mandatory Reference Inspection (Before Every Video):**
   - For **every new video**, ALWAYS read `references/FRAME_ANALYSIS.md` and `references/STYLE_BIBLE.md` first — never skip or rely on memory.
   - Visually inspect representative frames in `references/frames/` (e.g., `frame_0001.png` for pastel stage, `frame_0009.png` for title card, `frame_0010.png` for light beam, `frame_0018.png` for B&W impact cut, `frame_0035.png` for sakuga aura, `frame_0045.png` for radial panic) so every scene matches the exact line weight, palette, shading, and framing.

2. **High-Retention Story & Fast Micro-Cut Beat Sheet:**
   - Open with an **explosive 0–3s curiosity hook** (shocking question, paradox, or visual cliffhanger) before explaining the setup.
   - Structure the story into **12–16 fast micro-beats (1.5–2.8s each)** across the escalation ladder:
     1. **0–3s Power Hook** (shocking claim + dramatic/high-contrast visual)
     2. **Relatable Chaos / Problem** (fast escalation with multiple visual reactions)
     3. **Breakthrough / Title Card** (warm cream radial reveal tailored to the topic)
     4. **Core Mechanism / Conflict** (split visual, intense sakuga close-up, comedic setback)
     5. **Climax Power-Up & Payoff** (dark navy sakuga aura → B&W impact cut → clean solution reveal)
     6. **Punchy Twist / Takeaway** (memorable ending beat + radial speed-line payoff)
   - Keep every spoken line tight and conversational; never let one shot linger passively.

3. **Broadcast-Grade Storyteller Voice, BGM & SFX (In Isolated Output Folder):**
   - **Expressive Storyteller Voice (`edge-tts` + Broadcast Polish):** Use `.venv/bin/edge-tts` (`hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-IN-PrabhatNeural`, etc.) with **per-line dynamic rate & pitch modulation** so it sounds human and gripping — higher energy on hooks/climaxes (`+6%` to `+10%`), deeper/measured drop on suspense lines (`-3Hz` to `-5Hz`), and tight natural breaths (`0.10s–0.22s`, never long awkward silence).
   - Polish voice with FFmpeg warm EQ + compression (`highpass=f=85,equalizer=f=210:t=q:w=1.2:g=2.5,equalizer=f=3200:t=q:w=1.5:g=2.0,acompressor=threshold=-18dB:ratio=3:attack=10:release=110`), and resample final mix cleanly to `48000 Hz`.
   - **Lush Musical BGM & Filtered SFX (`scipy.signal`, No Harsh Beeps):**
     - Use `scipy.signal` Butterworth lowpass/bandpass filters to synthesize warm, lush chord pads, felt-piano/bell motifs, subtle rhythmic pulse, and tension shifts during sakuga/suspense beats.
     - Layer clean filtered SFX (soft air whooshes, mechanical clicks, sub-bass risers, deep impact booms, crystal chimes) with smooth sidechain speech ducking.
   - Lock beat timings before rendering animation.

4. **High-Craft Art Generation & 30 fps Compositing (`1080 × 1920`):**
   - Generate high-craft, text-free 2D illustrations (`9:16`) in the exact `references/STYLE_BIBLE.md` look (using `image-generator` saved into the isolated project work folder, NEVER inside the skill folder).
   - Composite at **full-bleed `1080×1920` (30 fps)** with continuous life: smooth camera push-ins/pans, impact shakes, animated speed lines, sweat drops, flying UI/props, 1–2 frame B&W impact cuts, and auto-wrapped upper-safe kinetic captions (`<= 880 px` width).
   - Ensure every visual cut/reaction lands **0–3 frames before** its audio cue.

5. **Visual QA & Mandatory Reference Comparison:**
   - Extract sample frames from the rendered video (into a temporary/output directory, never inside the skill folder) and **visually compare them directly against `references/frames/`, `references/FRAME_ANALYSIS.md`, and `references/STYLE_BIBLE.md`**:
     - Is the pastel stage clean (`#d2eef3`→`#aac6cc`, luma ~0.83–0.89)?
     - Are ink outlines bold, crisp, and variable-weight (`#000000`)?
     - Do sakuga close-ups have strong shadow blocks, hatching, and tonal contrast?
     - Are B&W impact cuts sharp and 1–2 frames long?
     - Are captions readable in the upper-safe zone without overlapping faces?
   - If any frame looks flat, cluttered, or off-style compared to `references/frames/`, fix and re-render before finalizing.
   - Mux final video + audio (`-c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac`) and verify no frozen/blank frames (other than intentional 1–2 frame B&W impact cuts).

---

## Workspace & Output Hygiene (Mandatory)

- **Never save generated project artifacts inside the skill directory.** Do NOT write screenshots (`*.jpg`, `*.png`), transcripts/timings (`*_script_timing.json`, `script_*.txt`, `*.vtt`), voiceover chunks (`chunks*/`), test scripts/media (`test_*`), or intermediate/final audio & video (`*.mp3`, `*.wav`, `*.aac`, `*.mp4`, `build_*.py`, `render_*.py`, `generate_*.py`) into the skill root.
- Always create a separate per-project output directory (or system temp/scratch directory) for working scripts, frames, audio stems, and renders.
- Delete temporary screenshots, chunks, and transcripts once the final `.mp4` is verified and delivered.
- Keep only the skill docs and `references/` clean inside this repository.

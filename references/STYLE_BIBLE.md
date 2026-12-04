# Style Bible: 2D Anime-Parody Comedy-Action Shorts

Derived directly from the 48 reference frames in `references/frames/`. This is the single source of truth for visual style, color, linework, animation, and storytelling rules.

---

## 1. Core Aesthetic Identity
- **Genre:** 2D hand-drawn comedy-action cartoon with **sudden anime/sakuga tonal shifts**.
- **The Secret Sauce:** Contrast between **simple, bright, readable chibi-cartoon comedy** (80% of runtime) and **hyper-intense, heavy-inked anime close-ups & B&W impact cuts** (20% of runtime).
- **Canvas:** Native `1080 × 1920` (9:16 vertical, full-bleed, no permanent letterbox bars).

---

## 2. Color & Background Rules

### A. Default Stage Mode (Comedy, Setup, Dialogue, Chase)
- **Background:** Clean, uncluttered pastel ice-cyan gradient:
  - Center: `#d2eef3` (bright airy cyan)
  - Edges/Corners: `#a8c6cc` – `#aac6cc` (soft subtle vignette)
  - Target active luma: `~0.83 – 0.89`
- **Ground:**
  - Usually **no horizon line** — characters sit/stand on empty pastel space anchored only by a **soft grey-teal elliptical contact shadow** (`#7a8c90`–`#8fa3a8`) directly beneath them.
  - Add a minimal hand-inked horizon line (`#5a7882`) + small dust/snow puffs **only** on high-speed landings, craters, or portal exits (`#0024`–`#0026`, `#0040`, `#0047`–`#0048`).

### B. Special / Dramatic Modes (Use Sparingly for Contrast)
1. **Gadget / Item Reveal Card (`#0009`):**
   - Warm cream radial burst (`#f5ebd6` → `#e6d7b9`) with subtle speed rays.
   - Foreground hand holding prop + bold outlined title text at top.
2. **Sakuga Power-Up Aura (`#0035`–`#0037`):**
   - Deep midnight navy (`#040b25`) → royal aura blue (`#283a6a`) → vertical energy glow (`#5b8ec9`).
   - Character lit with warm key rim (`#d49538`) and deep dark shadow blocks (`#26201a`).
3. **Aerial / Action Clash (`#0022`–`#0023`):**
   - Painted motion-streaked sky (`#3a527a` top → `#e8d08e` golden horizon).
4. **1–2 Frame B&W Impact Cuts (`#0018`, `#0042`, `#0043`, `#0046`):**
   - Pure `#000000` and `#ffffff` geometric slashes, starbursts, or impact silhouettes. Lasts only **1–2 frames** on major hits or scene transitions.

---

## 3. Linework, Shading & Character Rules
- **Ink Outlines:** Pure black (`#000000` / `#0a0a0a`), bold and crisp.
  - Outer silhouettes: thicker (~4–6 px at 1080p).
  - Inner details (fingers, clothes folds, facial lines): thinner (~2–3 px at 1080p).
- **Two-Mode Character Rendering:**
  1. **Cartoon / Comedy Mode:** Smooth rounded shapes, flat cel colors (1–2 tones max), expressive dot/oval eyes, exaggerated sweat drops, open-mouth panic faces.
  2. **Sakuga / Serious Mode:** Sharp angular jaw/brows, dark shadow blocks across upper face/eyes, ink hatching lines on shoulders/chin (`#0035`–`#0037`), intense low-angle or dutch-tilt framing.
- **No Unnecessary Clutter:** Never draw detailed rooms, furniture, or crowds unless a prop is directly used in the gag or story beat.
- **Dynamic Story-First Props (No Forced Reference Gags):** Never force specific gags from the reference captures (like a magnifying flashlight or portal door) into unrelated stories. Design scenes, props, and camera framing dynamically for the current story.
- **Original Characters & Organic Craft (No Copyrighted IP):** Never recreate Doraemon, Nobita, or any copyrighted character shown in the reference captures. Always design **original, copyright-free characters** with high-craft organic silhouettes, curved limbs, proper hands, layered hair, clothes folds, and 2-mode chibi-to-sakuga contrast (never stiff geometric boxes).
- **Cinematic Audio Standard:** Pair visuals with a warm, natural storytelling voice (measured pace with dramatic pauses, warm EQ/compression), musical chord-pad/piano BGM, and filtered cinematic SFX — never rushed robotic TTS or harsh raw sine beeps.

---

## 4. Visual FX & Typography Toolkit
- **Light Beams (`#0010`–`#0013`):** Semi-transparent warm yellow cone (`rgba(255, 240, 170, 0.35)`) layered over affected characters.
- **Speed Lines:**
  - *Horizontal* (`#0017`, `#0032`): running/fleeing sideways.
  - *Radial Edge Lines* (`#0027`, `#0040`, `#0044`–`#0045`): panic, zoom-in, or ground impact.
- **Action Arcs & Shockwaves:**
  - Curved cyan/white smear arcs + 4-point impact star (`#0024`–`#0026`).
  - White oval shockwave ring (`#0031`), cracked ground crater (`#0040`), translucent oval wing-blur (`#0041`).
- **Speech Bubbles & Subtitles:**
  - Speech bubbles: crisp white fill, black ink outline, simple tail (`#0006`, `#0012`).
  - Subtitles/Title Cards: bold rounded sans-serif, **white fill with thick black outline** (`#0009`, `#0012`, `#0020`), placed in upper-safe zone (above center action, never covering faces).

---

## 5. Storytelling, Hook & Pacing Rules
1. **0–3s Power Hook:** Open immediately with a high-contrast visual and a gripping curiosity question or shocking fact — never start with a slow, low-energy static shot.
2. **1.5–2.8s Micro-Cut Cadence:** NEVER hold one shot or static frame for 5–12 seconds. Cut angle, reaction, prop, or mode every **1.5–2.8 seconds**, with continuous camera push-in/pan, shakes, or animated overlays.
3. **Tonal Whiplash = Engagement:** Contrast bright pastel comedy beats with 1–2s heavy-inked sakuga close-ups (`#040b25`→`#283a6a`) and 1–2 frame B&W impact cuts (`#0018`, `#0046`) instead of slow crossfades.
4. **Safe Kinetic Captions:** Keep captions crisp, short, and wrapped within `<= 880 px` width in the upper-safe zone so text never clips at the screen edge; highlight punch words in accent cyan or gold.
5. **High-Craft Character Art:** Generate expressive, hand-inked-style original characters (never crude geometric boxes and never copyrighted IP).

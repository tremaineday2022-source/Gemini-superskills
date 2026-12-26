# Universal Photography, Videography & Editing Craft AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: photo-exposure-lighting-and-composition -->

---
name: photo-exposure-lighting-and-composition
description: Practical real-camera and smartphone photography mastery covering the exposure triangle (Aperture, Shutter Speed, ISO), natural window and golden-hour lighting, compositional depth, and clean RAW shooting. Use when improving real-world photos, portraits, product shots, or smartphone camera craft.
---

# Real-World Photography: Exposure, Lighting & Composition

Lighting and composition create **90% of a breathtaking photograph**—a thoughtfully lit smartphone shot beats an expensive DSLR pointed into harsh midday glare every single time.

## 1. The Exposure Triangle (Practical Priority Order)

1. **Aperture (`f/1.4 – f/16`)**: Controls light AND depth-of-field blur (`f/1.8–f/2.8` = creamy single-person portrait bokeh; `f/5.6–f/8` = razor-sharp group shots, architecture, and landscapes).
2. **Shutter Speed**: Freezes or blurs motion (`>= 1/250s` for walking people, `>= 1/1000s` for sports/pets, handheld minimum `>= 1 / focal_length` to prevent camera shake!).
3. **ISO**: Digital brightness gain—keep as low as practical (`ISO 100–400` outdoors), yet **never fear raising ISO to get a sharp, non-blurry photo** (modern denoise fixes grain cleanly; nothing fixes motion blur!).

## 2. Lighting & Smartphone Pro Habits

- **Big Soft Light = Flattering Light**: Place subjects `45°` to a bright window (turn off clashing yellow overhead bulbs!) or shoot during **Golden Hour** (`1 hour` after sunrise / before sunset) or open shade!
- **Watch Your Background Before Clicking**: Check for poles/trees "growing out of" the subject's head, bright distracting exit signs, and messy clutter.
- **Smartphone Upgrades**: Wipe the lens with a cloth before EVERY shot (instant clarity boost!), tap & slide exposure slightly down to protect bright skies from clipping white, enable Grid lines, and use the `2x–3x` optical lens for portraits instead of wide-angle distortion.

Consult `references/exposure-and-lighting-quick-card.md` for starting settings across portraits, night, and product shots.

### Reference: `photo-exposure-lighting-and-composition/references/exposure-and-lighting-quick-card.md`

# Photography Starting Settings Reference Card

| Scenario | Aperture | Min Shutter | Lighting / Composition Tip |
| :--- | :---: | :---: | :--- |
| **Single Portrait** | `f/1.8 – f/2.8` | `1/200s` | Focus strictly on the **near eye**; `45°` soft window or open shade |
| **Group Photo** | `f/5.6 – f/8` | `1/160s` | Keeps front & back rows equally sharp |
| **Fast Action / Pets** | `f/2.8 – f/4` | `1/1000s+` | Continuous AF-C tracking + burst mode |
| **Product / 3D Print Showcase** | `f/8 – f/11` | Tripod `1/30s` | Soft diffused side key + white foam-board bounce fill + clean sweep backdrop |

---

<!-- SKILL: video-editing-pacing-and-color-grading -->

---
name: video-editing-pacing-and-color-grading
description: Narrative video editing and color grading covering ruthless pacing, J-cuts and L-cuts, audio dialogue leveling (-14 LUFS), clean LOG-to-Rec.709 color correction, skin-tone accuracy, and export specs. Use when editing YouTube videos, reels, tutorials, or short films in DaVinci Resolve, Premiere, or CapCut.
---

# Video Editing Pacing & Color Grading Mastery

Great editing is **invisible momentum**—cutting dead air, guiding emotion with sound, and keeping color natural across every shot.

## 1. Editing Rhythm & Invisible Cuts

- **Cut on Action & Trim Dead Air**: Slice off `"ums"`, pauses, and throat-clearing; enter every clip right as motion begins and exit cleanly right after the beat lands.
- **J-Cuts & L-Cuts (Instant Pro Polish)**:
  - *J-Cut*: Let the **next** clip's audio start `0.5–1.5s` BEFORE the video cuts (pulls viewer forward seamlessly!).
  - *L-Cut*: Hold the previous speaker's voice briefly over the listener's reaction shot or B-roll!
- **Audio Mix Hierarchy**: Dialogue crisp at **`-12 to -6 dB`** (integrated export **`-14 LUFS`** for YouTube/web), background music tucked cleanly at **`-24 to -18 dB`** (dip gently with EQ at `1–3 kHz` under speech!), subtle SFX accents around `-16 dB`.

## 2. Clean 3-Step Color Pipeline (Correct First, Grade Second!)

1. **Primary Correction**: Convert camera LOG profile cleanly to Rec.709 (Color Space Transform / official LUT) → fix Exposure (waveform) → balance White Balance (neutral whites/greys) → match shots side-by-side!
2. **Protect Skin Tones**: Verify human skin sits naturally along the **Vectorscope Skin-Tone Line** before applying creative mood tints.
3. **Subtle Creative Look**: Apply gentle highlight/shadow color contrast (`20–40%` strength beats heavy over-baked orange-and-teal!).

Consult `references/export-and-grading-cheat-sheet.md` for clean web export bitrates & DaVinci/Premiere presets.

### Reference: `video-editing-pacing-and-color-grading/references/export-and-grading-cheat-sheet.md`

# Video Export & Grading Quick Sheet

- **Standard Web / YouTube Export**: MP4 (`H.264` or `H.265`), Rec.709, Match Source FPS (`24/30/60`), Audio AAC `320 kbps` @ `48 kHz` (`-14 LUFS`, `-1 dBTP`).
- **Bitrate Sweet Spots**: `1080p 30fps → 12–16 Mbps` | `4K 30fps → 35–45 Mbps` (uploading clean 4K triggers YouTube's higher-quality VP9/AV1 compression even for 1080p viewers!).
- **Editing Order (Never Reverse!)**: `1. Story / Rough Cut` → `2. B-Roll & Sound/Music` → `3. Titles & Graphics` → `4. Color Grade` → `5. Final Watch-Through`.

---

<!-- SKILL: video-shooting-audio-and-lighting -->

---
name: video-shooting-audio-and-lighting
description: Practical videography craft covering audio-first recording (mic proximity over camera price), the 180-degree shutter rule, locked white balance, 3-point lighting, and clean B-roll shot coverage. Use when filming YouTube videos, tutorials, interviews, or short films.
---

# Videography: Audio-First Shooting, Motion & B-Roll

Viewers forgive average 1080p video instantly—they click off in **3 seconds** when audio sounds echoey, distant, or clipped!

## 1. Audio-First Filming Rules

- **Proximity Beats Price**: A `$30` lavalier or shotgun mic placed `6–12 inches` from the speaker's mouth beats a `$2,000` mic mounted on top of the camera 6 feet away!
- **Tame Room Echo Free**: Film in rooms with curtains, rugs, bookshelves, or blankets (avoid bare tile/empty echoing walls!).
- **Safe Recording Levels**: Target dialogue peaks around **`-12 to -6 dBFS`** (never clip `0 dBFS`—digital clipping is unfixable!). Record `15 seconds` of quiet **Room Tone** so audio edits blend seamlessly.

## 2. Cinematic Camera Settings & Coverage

- **The 180° Shutter Rule**: Set shutter speed to **`1 / (2 × fps)`** (`24 fps → 1/50s`, `30 fps → 1/60s`, `60 fps → 1/120s`) for natural cinematic motion blur—use an ND filter outdoors in bright sun!
- **Lock Exposure & White Balance**: Never leave Auto White Balance or Auto Exposure pumping brighter/darker mid-sentence.
- **5-Shot B-Roll Coverage**: Capture Wide (establish space) + Medium (action) + Tight Close-Up (hands/object) + Over-the-Shoulder + Unique Angle — hold every shot steady for **`5–7 seconds`** so editors have clean handles!

Consult `references/filming-prep-checklist.md` for pre-roll checks that prevent ruined shoots.

### Reference: `video-shooting-audio-and-lighting/references/filming-prep-checklist.md`

# Pre-Roll Filming Checklist (Never Ruin a Shoot!)

Before hitting Record:
- [ ] **Audio Check**: Wear headphones and listen to 5 seconds of test playback (confirm mic isn't muted, rubbing clothing, or peaking!).
- [ ] **Storage & Batteries**: Spare formatted SD card + charged battery; turn phone on Airplane Mode / Do Not Disturb.
- [ ] **Focus & Framing**: Clean lens, eye-level camera height (flattering & engaging!), locked white balance & shutter (`1/2×fps`).
- [ ] **Background Audit**: Turn off noisy HVAC/fans during audio takes; check framing edges for clutter.

---


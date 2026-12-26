# Universal Visual Media & Prompting Mastery Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: media-audio-music-and-sfx-direction -->

---
name: media-audio-music-and-sfx-direction
description: Soundscape layering, game SFX design briefs, adaptive music direction, voice acting cues, and AI music/audio prompting (Suno, Udio, ElevenLabs). Use when specifying audio atmosphere, game sound effects, trailer scores, or music generation prompts.
---

# Audio Direction, Adaptive Music & SFX Layering Mastery

Audio supplies **50% of perceived visual quality and emotional aura** in games, trailers, and animation. Direct music, sound effects, and voice performance with acoustic precision.

## 1. The 3-Layer Soundscape Architecture

Every rich scene balances 3 non-competing frequency bands:
1. **Ambient Bed (Low-Mid Atmosphere)**: Continuous world texture—distant harbor foghorns, rain on canvas, low subterranean cavern rumble, gentle wind through pines.
2. **Foley & Action SFX (Punchy Mid-High Clarity)**: Footsteps calibrated to surface material (gravel, wet stone, snow), cloth rustle, blade draw, UI clicks—always design **3–5 subtle variations** per repeating action + pitch jitter (`±6%`) to kill fatigue!
3. **Musical Score / Motif (Emotional Arc)**: Leave harmonic space for dialogue (`cut 1–3 kHz` gently under speech); use distinct instrumentation per faction/aura.

## 2. Precision AI Music & SFX Prompt Structure

Specify **6 concrete acoustic levers** (never just *"epic fantasy music"*):
1. **Genre & Era Fusion**: e.g., *"Chamber orchestral dark fantasy meets ambient analog synth"*
2. **Tempo & Meter**: Exact BPM + groove (`"76 BPM, solemn 3/4 waltz"` or `"142 BPM, driving syncopated percussion"`)
3. **Lead & Supporting Instrumentation**: Specific timbres (*solo bowed cello, hammered dulcimer, muted taiko drums, distant glass harp*)
4. **Emotional Arc / Structure**: *Quiet eerie intro → swelling string ostinato → stripped sudden silence → cathartic brass climax*
5. **Production Texture**: *Intimate dry acoustic room* vs. *cathedral hall reverb* vs. *warm lo-fi vinyl crackle*
6. **Vocal Direction (or Explicit Instrumental)**: *"Pure instrumental, no vocals"* OR *"Ethereal wordless soprano choir."*

Consult `references/audio-mood-and-sfx-palette.md` for aura-to-instrumentation mappings.

### Reference: `media-audio-music-and-sfx-direction/references/audio-mood-and-sfx-palette.md`

# Audio Aura, Instrumentation & SFX Palette Reference

| Theme / Aura | Signature Instruments | Ambient Bed & SFX Texture |
| :--- | :--- | :--- |
| **Ethereal / Celestial** | Glass harp, solo violin, airy wordless choir, shimmer reverb pads | Gentle wind chimes, crystalline resonance, soft high-altitude breeze |
| **Dark Gothic / Abyssal** | Low bowed contrabass, pipe organ, distant tolling iron bell, dissonant brass | Dripping cavern echoes, heavy stone scrape, muffled subterranean sub-bass |
| **Cyberpunk Neon Noir** | Analog Prophet synth bass, rain-drenched Rhodes piano, crisp glitch percussion | Neon transformer hum, wet tire hiss on asphalt, distant siren doppler |
| **Cozy Ghibli Pastoral** | Warm upright felt piano, acoustic fingerstyle guitar, accordion, woodwinds | Kettle whistle, rustling summer leaves, wooden porch creaks, distant cicadas |
| **Shonen Anime Action** | Driving rock drums, distorted lead guitar + orchestral strings, slap bass | Crisp air whooshes, metallic parry sparks, punchy low-end impact thumps |

---

<!-- SKILL: media-character-and-style-consistency -->

---
name: media-character-and-style-consistency
description: Maintaining strict character face, outfit, proportion, and art-style consistency across multiple AI-generated shots, comic panels, game assets, and video frames using reference anchors, identity locks, expression sheets, and IP-Adapter/ControlNet/LoRA workflows. Use when generating multi-shot series with the same recurring character or brand style.
---

# Character & Style Consistency Across Multi-Shot Visuals

The hardest challenge in AI visual media is keeping the **exact same character, outfit, scars, weapon, and art style** recognizable across 10 different angles, scenes, and emotions.

## 1. The Anchor-First Pipeline (Never Freestyle Every Shot!)

1. **Step 1 — Generate the Master Identity Sheet First**:
   - Create a clean, flat-lit **Character Turnaround / Identity Anchor** (front, 3/4, profile + clear close-up face) on a neutral mid-grey background BEFORE generating any dramatic action scenes.
2. **Step 2 — Lock 5 Non-Negotiable Visual Identifiers**:
   - Write a reusable **Identity Token Block** (`2–3` concise lines) pasted verbatim into every scene prompt: exact hair silhouette/color, eye color, distinctive scar/accessory, signature silhouette garment + exact hex/color anchors, and fixed art style string.
3. **Step 3 — Pass the Anchor Image Directly (`ImagePaths` / `--cref` / IP-Adapter / Omni-Ref)**:
   - Feed the Master Identity Sheet into every downstream generation and change **only** the Pose, Camera Angle, Expression, and Environment—never re-describe the face differently!
4. **Step 4 — Inpaint / Edit Instead of Full Rerolls**:
   - When 90% of an image is perfect except a hand, emblem, or prop, perform a targeted image-to-image edit preserving composition and lighting rather than rolling from scratch.

## 2. Technical Consistency Stack (ComfyUI / Flux / SD)

- **Pose & Geometry Lock**: ControlNet (`OpenPose` for anatomy/action, `Depth` / `Canny` for 3D greybox-to-illustration paintover!).
- **Face / Identity Lock**: `PuLID` / `IP-Adapter FaceID` / `InstantID` or a dedicated `15–25`-image custom **Character LoRA** (`rank 16–32`).
- **Style Lock**: `IP-Adapter Style` / Midjourney `--sref` / consistent master style phrase across the entire board.

Consult `references/consistency-workflows-and-anchors.md` for reusable Identity Anchor templates.

### Reference: `media-character-and-style-consistency/references/consistency-workflows-and-anchors.md`

# Multi-Shot Consistency & Identity Anchor Reference

## 1. Reusable Character Identity Block Template
```text
[IDENTITY LOCK — DO NOT ALTER]:
- Character: [Name], [age range], [distinctive facial geometry & eye color], [exact hairstyle + bangs/locks], [1 unmistakable mark: scar / earring / collar].
- Outfit: [Primary silhouette garment + exact colors], [secondary trim/belt/strap], [footwear/gloves].
- Style Lock: [Exact fixed medium & lighting rendering descriptor].
[SCENE VARIABLE — CHANGE ONLY THIS]:
- Shot/Pose/Emotion: [e.g., Over-the-shoulder medium shot, rain-soaked alley at dusk, gripping brass lantern, tense narrow-eyed glance].
```

## 2. 3D Greybox → AI Concept Paintover Workflow
1. Pose simple 3D primitives or curves in Blender/Three.js to lock exact perspective & scale.
2. Export clean clay render + depth map.
3. Use image reference / Depth ControlNet to paint final anime, painterly, or photorealistic textures over 100% accurate 3D geometry!

---

<!-- SKILL: media-image-prompt-engineering -->

---
name: media-image-prompt-engineering
description: Master AI image prompt engineering across Nano Banana/Imagen, Midjourney, Flux, and Stable Diffusion/ComfyUI covering optical lens physics, lighting setups, composition framing, material craft, style fidelity from anime to photorealism, and zero-artifact phrasing. Use when writing or refining prompts for illustrations, concept art, product photography, or cinematic stills.
---

# AI Image Prompt Engineering Mastery (Anime to Photorealistic)

Replace vague keyword soup (*"masterpiece, 8k, ultra-detailed, trending"*) with **cinematic directorial precision** that gives modern image models exact control over subject, lens, lighting, surface texture, and mood.

## 1. The 6-Layer Visual Director Formula

Structure every high-precision image prompt in clean priority order (earlier tokens carry stronger weight):
1. **Framing & Camera**: Shot size + angle + lens focal length (`"Medium 3/4 shot, slight low angle, 50mm f/2.0 lens"` or `"Clean orthographic character turnaround sheet"`).
2. **Subject & Action / Silhouette**: Clear pose, expression, curved silhouette shapes, layered costume/prop details, foreground-to-background clarity.
3. **Environment & Depth**: Foreground framing, midground anchor, atmospheric background horizon.
4. **Lighting & Color Script**: Exact key light direction & color temperature + rim/fill contrast (`"Cool overcast blue ambient with warm tungsten lantern key from camera-left and crisp cyan rim light"`).
5. **Material & Rendering Medium**: Explicit medium & surface honesty (`"Studio Ghibli gouache background with crisp inked cel-shaded character"` vs. `"35mm Kodak Portra 400 film photography, subtle grain, weathered brushed brass and damp wool"`).
6. **Clean Composition Constraints**: Positive clarity anchors (`"Clean uncluttered silhouette, sharp focus on eyes, balanced negative space, no embedded text or watermarks"`).

## 2. Lens & Lighting Physics Cheat Sheet

- **Wide Angle (`24mm–28mm`)**: Dramatic architectural scale, dynamic foreshortened anime action, immersive environments.
- **Standard (`35mm–50mm`)**: Natural human eye feel, grounded storytelling, balanced portraits.
- **Telephoto (`85mm–135mm`)**: Flattering portraits, creamy compressed background bokeh, intimate emotional focus.
- **Lighting Moods**: *Rembrandt* (dramatic 45° shadow triangle on cheek), *Chiaroscuro* (deep gothic contrast), *Golden Backlit Rim* (ethereal warmth), *Neon Split* (magenta/cyan cyberpunk edge separation), *Flat Studio Diffused* (essential for 3D modeling turnarounds & seamless textures!).

Consult `references/optical-and-style-prompt-bank.md` for copy-paste prompt templates across photography, anime, painterly, and product visuals.

### Reference: `media-image-prompt-engineering/references/optical-and-style-prompt-bank.md`

# Optical, Lighting & Style Prompt Bank Reference

## 1. Style Medium Anchors (Zero Keyword-Soup Cliché)
- **High-Craft Anime Key Visual**: *"Modern Japanese anime theatrical key visual, crisp tinted lineart, clean two-tone cel shading with subtle atmospheric bloom, Makoto Shinkai luminous cloud lighting, expressive silhouette"*
- **Painterly Stylized Game Art**: *"Arcane-inspired hand-painted digital illustration, sculpted planar brushwork, warm-to-cool shadow hue shifts, rich tactile surface breakup, dramatic rim lighting"*
- **Grounded Editorial Photography**: *"Candid editorial photograph shot on 50mm f/1.8 lens, natural window light with soft shadow falloff, authentic skin texture and fabric weave, subtle 35mm film grain, unretouched realism"*
- **Clean 3D Studio Product/Asset Render**: *"Studio product visualization rendered in neutral cyclorama, soft overhead key box with crisp edge-rim specular strips, physically accurate brushed anodized aluminum and matte polymer roughness contrast"*

## 2. Fixing Common Generation Flaws
- **Plastic / AI-Slop Skin**: Specify *"natural micro-texture, subtle imperfections, unretouched candid lighting, soft bounce light"* instead of *"flawless/perfect/hyperrealistic."*
- **Busy Unreadable Silhouettes**: Explicitly ask for *"clean negative space behind the subject's head/shoulders"* and *"atmospheric haze separating midground from background."*

---

<!-- SKILL: media-video-cinematography-storyboards -->

---
name: media-video-cinematography-storyboards
description: Cinematography, storyboard shot-list planning, camera movement grammar, pacing, and AI video prompt direction (Veo, Sora, Runway, Kling, Wan) for clean temporal motion continuity without morphing chaos. Use when directing video scenes, game trailers, anime sequences, or shot-by-shot storyboards.
---

# Video Cinematography, Storyboards & AI Video Direction

Direct cohesive, breathtaking video sequences—whether for game trailers, animated shorts, or AI video generators (`Veo`, `Sora`, `Runway`, `Kling`, `Wan`)—by speaking true **cinematography grammar** and respecting temporal motion physics.

## 1. The 1-Beat-Per-Clip Rule (Defeat AI Video Morphing!)

AI video models fall apart when asked to pack 4 plot events and 3 camera moves into a single 5-second clip.
- **One Camera Move + One Clear Subject Action Per Shot (`4–8 seconds`)**:
  - *Bad*: *"He runs through the forest, leaps a river, draws his glowing sword, fights a dragon, and the camera orbits 360 degrees."*
  - *Good*: *"Slow low-angle tracking dolly pushing forward through mist as the swordsman steps into a shaft of cold moonlight, slowly drawing a curved blade whose edge catches a pale cyan glint; steady wind ripples his cloak."*
- **Image-to-Video (I2V) Beats Text-to-Video for Consistency**: Generate a razor-sharp keyframe still FIRST (using `media-character-and-style-consistency`), then animate ONLY the controlled physical motion from that verified frame!

## 2. Essential Camera Movement Vocabulary

- **Static Tripod / Locked-Off**: Maximum tension, architectural grandeur, dialogue weight.
- **Slow Push-In (Dolly In)**: Draws viewer into an emotional realization or rising dread.
- **Tracking / Trucking Shot**: Moves parallel with a walking/running subject for kinetic energy.
- **Crane / Jib Reveal**: Rises over foreground obstacle to unveil a sprawling vista.
- **Handheld Micro-Drift**: Grounded documentary grit or combat immediacy.
- **Rack Focus**: Shifts sharpness cleanly from foreground object (dagger/letter) to background character's reaction.

## 3. Clean 6-Column Storyboard Shot Sheet

Plan every sequence in a tight table: `Shot # | Duration | Shot Size & Camera Move | Subject Action | Lighting & Aura | Audio/SFX Cue`.

Consult `references/storyboard-and-video-prompt-guide.md` for shot-list templates and edit-cut rhythm rules.

### Reference: `media-video-cinematography-storyboards/references/storyboard-and-video-prompt-guide.md`

# Storyboard & AI Video Prompting Reference

## 1. Storyboard Shot-List Template

| Shot | Dur | Framing & Move | Action (1 Clear Beat) | Lighting / Aura | Audio / SFX |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | 4s | Extreme Wide, slow crane rise | Mist parts over sunken cliffside citadel | Cold dawn teal + distant amber beacons | Distant wind howl + low sub-drone |
| **02** | 3s | Close-up, locked-off + rack focus | Rain hits brass compass needle snapping north | Moody warm lantern key | Sharp metallic click + rain pattering |
| **03** | 5s | Medium 3/4, steady push-in | Hero looks up toward distant spire, hood lifting in wind | Crisp rim glow on silhouette | Swelling solo cello enters |

## 2. Seamless Visual Editing Cuts
- **J-Cut**: Bring in the *next* scene's sound 1–2 seconds BEFORE cutting the picture (silky cinematic flow!).
- **Match Cut**: Cut between two visually echoing shapes (e.g., spinning circular rune → rising full moon).
- **180-Degree Rule**: Keep the camera on one side of the dialogue/action axis so left/right screen orientation never disorients the viewer.

---


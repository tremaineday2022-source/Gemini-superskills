# Universal Music Theory, Songwriting & Audio Production AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: audio-daw-mixing-and-mastering -->

---
name: audio-daw-mixing-and-mastering
description: Practical DAW mixing and mastering fundamentals covering gain staging, subtractive EQ carving, compression settings, stereo width, reverb pre-delay, mono compatibility, and streaming loudness targets (-14 LUFS / -1 dBTP). Use when fixing muddy mixes or preparing tracks for Spotify, YouTube, or games.
---

# DAW Mixing & Mastering Fundamentals

Clean, punchy mixes come from **creating space**, not stacking 14 plugins on every channel!

## 1. The 5-Step Clean Mix Workflow

1. **Gain Staging & Static Fader Balance First**: Keep individual tracks peaking around `-12 to -6 dBFS` and master bus peaking `-6 dBFS` before touching a single EQ or compressor—80% of a great mix is just honest volume balance!
2. **Subtractive EQ Carving (Fix Mud Before Boosting!)**:
   - High-pass (low-cut) non-bass tracks (`vocals, guitars, synths, hi-hats, reverb returns`) around **`80–150 Hz`** so kick & sub-bass own the bottom end cleanly.
   - Cut boxy mud (`250–450 Hz`) gently (`-2 to -4 dB`) rather than cranking harsh highs!
3. **Purposeful Compression**:
   - *Smooth Vocals*: `3:1–4:1` ratio, fast-med attack (`5–15 ms`), medium release (`50–100 ms`), `3–6 dB` gain reduction.
   - *Punchy Drums*: Slower attack (`15–30 ms`) lets the initial snap transient poke through before clamping the body!
   - Always level-match bypassed vs. processed output so louder doesn't trick your ears!
4. **Clean Depth (Reverb & Delay)**: Route reverb/delay on **Aux Sends** (never muddy `50%` wet inserts on leads!), EQ the reverb return (`HPF 250 Hz`, `LPF 6 kHz`), and set **Pre-Delay (`20–40 ms` or BPM-synced)** so vocals stay crisp upfront!
5. **Mono Check & Mastering Targets**: Check the whole mix in **Mono** (keeps kick/bass/lead vocal centered; exposes phase-canceling stereo wideners!). Target **`-14 LUFS` integrated** (`-9 to -11 LUFS` for loud EDM/rock) and **`-1.0 dBTP` True Peak ceiling** to prevent streaming distortion.

Consult `references/eq-frequency-map-and-loudness.md` for the complete frequency carving guide.

### Reference: `audio-daw-mixing-and-mastering/references/eq-frequency-map-and-loudness.md`

# Frequency Carving Map & Mixing Cheat Sheet

| Band | Hz Range | Role / Fix |
| :--- | :---: | :--- |
| **Sub Bass** | `20 – 60 Hz` | Felt weight (keep strictly MONO!) |
| **Bass Punch** | `60 – 200 Hz` | Kick fundamental (`~55–80 Hz`) vs. Bass guitar/synth (`~90–180 Hz`) — carve space for each! |
| **Low-Mid Mud** | `200 – 500 Hz` | Warmth when balanced; muddy/boxy when overcrowded (prime cut zone!) |
| **Midrange Body** | `500 Hz – 2 kHz` | Instrument identity; honky/nasal around `800–1,200 Hz` |
| **Presence & Clarity** | `2 – 5 kHz` | Vocal intelligibility & guitar bite (carve `2–3 kHz` gently on pads/guitars so vocals shine!) |
| **Air & Shimmer** | `8 – 16 kHz` | Silky sheen; watch harsh sibilance (`5–8 kHz` → de-esser!) |

---

<!-- SKILL: music-songwriting-melody-and-lyrics -->

---
name: music-songwriting-melody-and-lyrics
description: Songwriting craft covering verse-prechorus-chorus energy contrast, memorable melodic contour, natural lyric prosody, concrete imagery over clichés, and overcoming 8-bar loop syndrome. Use when writing songs, hooks, lyrics, or melodies.
---

# Songwriting, Melodic Hooks & Lyric Prosody

Great songs feel effortless because **melody, rhythm, harmony, and lyrics reinforce the exact same emotional peaks**.

## 1. Escaping "8-Bar Loop Syndrome" Through Contrast

If a chorus doesn't hit hard, don't just crank volume—contrast **at least 3 dimensions** between Verse and Chorus:
1. **Pitch Register**: Keep the Verse lower and conversational; lift the Chorus `3–5` scale degrees higher so it blooms!
2. **Rhythmic Density**: If the Verse has busy rapid phrasing, give the Chorus long, soaring open vowel notes (or vice versa!).
3. **Harmonic & Arrangement Space**: Strip bass/drums or hold a tense Pre-Chorus on the `V` chord, then drop full sub-bass + wide stereo pads cleanly on Beat 1 of the Chorus.

## 2. Lyric Prosody & Concrete Imagery

- **Prosody Rule**: Align naturally **stressed spoken syllables** with strong musical beats (`Beats 1 & 3`)—never bend pronunciation awkwardly just to force an end-rhyme!
- **Slant Rhymes Beat Forced Rhymes**: Near-rhymes (*home / alone*, *time / mind*, *fade / rain*) sound modern and authentic; awkward forced rhymes destroy immersion.
- **Show One Vivid Snapshot**: Concrete sensory details (*"cold coffee ring on the dashboard"*) hit 10× harder than abstract clichés (*"my heart is broken in two"*).

Consult `references/song-structure-and-prosody.md` for structural maps and hook-writing drills.

### Reference: `music-songwriting-melody-and-lyrics/references/song-structure-and-prosody.md`

# Song Structure & Prosody Reference

## 1. Proven Pop / Indie / Anime Structure Map
`Intro (4–8 bars, establish motif)` → `Verse 1 (story/setup, lower register)` → `Pre-Chorus (tension climb)` → `Chorus 1 (peak hook + title line)` → `Verse 2 (new twist/detail + groove lift)` → `Chorus 2` → `Bridge (new chord/rhythm contrast)` → `Final Chorus (full arrangement + vocal ad-libs)` → `Outro`.

## 2. The Hum Test for Melodies
Turn off every track except the bare vocal/lead melody. If you can't hum the chorus hook back 5 minutes later, simplify the rhythm and strengthen the pitch contour!

---

<!-- SKILL: music-sound-design-and-arrangement -->

---
name: music-sound-design-and-arrangement
description: Clean musical arrangement, frequency-band orchestration, synth/sample layering without phase clash, dynamic tension builds, and game/media loop engineering. Use when tracks sound cluttered, thin, or repetitive during production.
---

# Arrangement, Orchestration & Clean Layering

Most "mixing problems" are actually **arrangement problems**—5 different instruments fighting over the exact same middle octave!

## 1. The Rule of 3 Simultaneous Focus Elements

Human ears comfortably track at most **3 foreground ideas** at once (e.g., *1. Groove/Drums + Bass*, *2. Main Vocal/Lead Melody*, *3. One Counter-Riff or Pad*). If you add a new synth lead, mute or simplify a competing guitar/piano part!

## 2. Vertical Octave & Stereo Architecture

- Give every layer its own **vertical pitch lane** (Sub-bass C1, Harmony/Chords C3–C4, Lead Melody C4–C5, Sparkle Arpeggio C5–C6).
- **Layering With Purpose**: When stacking 2 synths or kicks, assign each a distinct job (*Layer A = punchy low transient* + *Layer B = wide high-mid texture*, high-passed cleanly so their low ends never phase-cancel!).
- **Every 4–8 Bars Change One Thing**: Drop the kick for 2 beats, introduce a shaker, flip a hi-hat pattern, or add a subtle reverse riser so listeners stay locked in effortlessly.

Consult `references/arrangement-checklist.md` for track-density checks.

### Reference: `music-sound-design-and-arrangement/references/arrangement-checklist.md`

# Arrangement & Layering Quick Checklist

- [ ] Does every foreground layer occupy its own distinct pitch register?
- [ ] Are at most 3 main ideas competing for attention in any bar?
- [ ] Does something subtle evolve every 4–8 bars (fill, drop, percussion entry, filter sweep)?
- [ ] Are low-end elements (`<120 Hz`) strictly mono and free of competing sub layers?
- [ ] Do transition moments (verse → chorus) create clear dynamic release?

---

<!-- SKILL: music-theory-chords-and-moods -->

---
name: music-theory-chords-and-moods
description: Practical music theory for songwriters, composers, and game musicians covering scales, modes (Ionian, Dorian, Phrygian, Lydian, Mixolydian, Aeolian), chord voicings/extensions (7ths, 9ths, sus), borrowed chords, and exact mood-to-progression mapping. Use when writing chord progressions or analyzing harmony.
---

# Practical Music Theory, Modes & Emotional Harmony

Use music theory as an **emotional paintbox**—not dry math—to evoke any exact mood from joyful pop and dreamy Studio Ghibli wonder to dark gothic dread.

## 1. Modes as Emotional Colors

| Mode | Formula vs. Major | Characteristic Mood & Reference Feel |
| :--- | :--- | :--- |
| **Ionian (Major)** | `1 2 3 4 5 6 7` | Bright, resolved, nostalgic, triumphant |
| **Lydian** | `1 2 3 #4 5 6 7` | **Dreamy, floating, magical wonder** (Ghibli, sci-fi awe, anime skies!) |
| **Mixolydian** | `1 2 3 4 5 6 b7` | Heroic adventure, classic rock swagger, upbeat folk |
| **Dorian** | `1 2 b3 4 5 6 b7` | **Bittersweet, cool, mysterious, resilient** (lo-fi, funk, Celtic fantasy!) |
| **Aeolian (Natural Minor)** | `1 2 b3 4 5 b6 b7` | Melancholic, dramatic, urgent, cinematic |
| **Phrygian** | `1 b2 b3 4 5 b6 b7` | **Dark, tense, exotic, boss-battle menace** (metal, desert, gothic!) |

## 2. Instant Harmonic Upgrades (Beat Stale Triads!)

- **Voice Leading First**: Keep common tones smooth using chord inversions (`C → G/B → Am7 → Fmaj7`) so bass lines sing instead of jumping clumsily!
- **Color Extensions**: Swap plain major/minor for `maj7` (warm nostalgic), `add9` (open shimmering), `sus2/sus4` (unresolved yearning), or **Modal Interchange** (borrow the poignant minor `iv` chord inside a Major key: `I → IV → iv → I`!).

## 3. Deterministic Theory & Tempo Calculator

Run `scripts/music_theory_helper.py` (pure Python 3) to spell exact scale/mode notes, chord tones, transpose Roman-numeral progressions cleanly, and compute exact BPM-synced delay/reverb milliseconds!

Consult `references/chord-progressions-by-mood.md` for ready-to-use progressions across anime, lo-fi, dark fantasy, and pop.

### Reference: `music-theory-chords-and-moods/references/chord-progressions-by-mood.md`

# Emotional Chord Progressions by Mood Reference

| Mood / Genre | Roman Numerals | Example in C / Am |
| :--- | :--- | :--- |
| **Anime / J-Pop Nostalgic ("Royal Road")** | `IVmaj7 – V7 – iii7 – vi7` | `Fmaj7 – G7 – Em7 – Am7` |
| **Dreamy Ghibli / Lydian Wonder** | `Imaj7 – II – Imaj7 – II` | `Cmaj7 – D – Cmaj7 – D` |
| **Lo-Fi / Neo-Soul Warmth** | `ii9 – V13 – Imaj9 – VI7#5` | `Dm9 – G13 – Cmaj9 – A7#5` |
| **Epic Dark Fantasy / Boss** | `i – bVI – bIII – bVII` (or `V7`) | `Am – F – C – G` (or `E7`) |
| **Bittersweet Hope (Borrowed `iv`)** | `I – III7 – IV – iv` | `C – E7 – F – Fm` |

---


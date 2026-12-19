# GT x N-Sekai Style (free stack: HyperFrames + FFmpeg + Whisper + Edge TTS)

Style skill distilled from two reference accounts, analyzed 2026-12-19 from 6 public reels
(3 each, 720x1280, 30 fps). Take the **structure and craft** of each; do not copy their
characters, scripts or branding. Build original characters and topics.

| | @gtexplains (195K, Telugu) | @n_sekai_nken_en (42K, English) |
|---|---|---|
| Format | "How does X work" 3D engineering explainer | Story-driven game-world reel, rule-based fantasy |
| Length seen | 59 s, 108 s, 132 s | 130 s to 145 s |
| Cuts | **0** detected: one continuous camera move | 60 to 95 cuts per reel (roughly one per 1.5 to 2 s) |
| Look | Photoreal-ish CG: toy-scale diorama, cutaway sections, real materials (steel, soil, rust) | Soft low-poly/Roblox-like 3D, painterly sky gradients, big expressive faces |
| Voice | Telugu, calm teacher, short sentences, English tech nouns kept | English first-person hero ("I bought the $1 Copy power") |
| Captions | 2 to 4 words at a time, bottom third, white with **one orange highlighted keyword** | 3 to 6 words, centered mid-lower, white with yellow/cyan keyword color, thick outline |
| Loudness | about -14 LUFS | about -14 LUFS |

## What to borrow (the part that makes both work)

### From GT Explains: the continuous "build it in front of you" camera
1. **One unbroken shot.** The camera glides, orbits and pushes in; the object is assembled or
   cut open as it moves. No hard cuts, so retention comes from "what appears next".
2. **Start from the problem, not the answer.** Example opener pattern: a small obvious thing
   (pour petrol in a can) then "but the piston must go up and down, so how?" The object gains
   one part per sentence (piston, then crankshaft, then valves, then spark plug, then timing belt).
3. **Cutaway sections.** Show the inside with a red/orange cut plane so the mechanism is visible
   while the outer shell stays readable. Parts that matter are bright; the rest is muted.
4. **Labels as thin leader lines.** A small white all-caps tag (PISTON, CRANKSHAFT, SPARK PLUG)
   appears exactly when the part is first spoken, with an orange underline. Never more than one
   label at once.
5. **Progress chip for cycles.** For repeating processes add a bottom pill row
   (1 SUCK, 2 SQUEEZE, 3 BANG, 4 BLOW) with the active step highlighted.
6. **Tiny people for scale.** Workers in hi-vis vests, a rider on a bike: humans make the scale
   and purpose instantly clear.
7. **Ends on the finished, working result** in its real setting (train passing over the new
   tunnel), plus the account logo chip in the top-left only in the last 2 seconds. A faint
   watermark stays in the top-left for the entire video.

### From N-Sekai: story, stakes and a readable HUD
1. **Rule in the first sentence.** "In this world, at 18, you can buy superpowers." One line sets
   a world rule that invites the viewer to follow the consequences.
2. **Numbers as drama.** Prices ($1, $1M, $100M), ranks (E to SS), countdown timers and point
   popups (+1,000 pts) make the stakes legible without dialogue.
3. **HUD language.** Rounded dark pill panels with a colored accent edge, tiny uppercase header
   ("MONSTER HUNT: TIME LEFT"), big bold number below. Reuse one HUD component set per video.
4. **Fast character beats.** Big-eyed reaction close-up every few seconds (surprise, determination,
   smirk), motion blur on whooshes, impact bursts with +points popups.
5. **Caption = sentence fragments with color-coded words.** Money in green/yellow, ice in cyan,
   danger in red. Colors carry meaning across the video.
6. **Unknowns as hooks.** "Price unknown", "?" rank badges: leave a visible question for the end.

## Combined recipe for our videos (explained_in_60sec)

Keep GT's single-camera explainer as the backbone and borrow N-Sekai's rule/HUD/reaction layer.

- **Length: under 60 s** (account rule). GT's 59 s reel is the target shape: about 31 spoken
  captions, one every 1.5 to 2 s, ~2.8 words per second maximum.
- **Structure (50 to 55 s):**
  1. 0 to 3 s hook: a rule or a question + the finished object glimpsed or the problem shown.
  2. 3 to 40 s: build the system in 5 to 7 beats, one new part per beat, camera always moving.
  3. 40 to 50 s: the whole thing running, one HUD stat (a number that shocks).
  4. 50 to 55 s: result in its real setting + logo chip + one-line follow CTA.
- **Camera:** HyperFrames + Three.js, one path through the scene, ease-in-out, no cuts. A small
  hand-held drift (about 0.3 deg) keeps it alive. Allow a single whip or blur transition only if
  the scene truly changes location.
- **Characters:** 1 to 2 original small 3D characters (not the references' characters) acting as
  workers/guides for scale and a reaction face at the one big reveal.
- **Color:** muted shell objects (greys, soil browns), saturated parts that matter (orange, red,
  cyan). The highlighted caption keyword uses the same accent as the part on screen.
- **Captions:** bottom third (top about 1460 of 1920), 2 to 4 words, white, 56 to 64 px bold, thick
  soft outline, **one keyword in orange**. Always English and matching the frame at that moment
  (user rule, see also `three-character-explainer.md`), even when the voice is Telugu.
- **Audio:** Edge TTS narration, light music bed ducked 14 dB under voice, subtle SFX on part
  appears (soft click/whoosh) and on the finale. Master to -14 LUFS, true peak -1 dB.
- **Watermark:** `@explained_in_60sec` top-left inside the safe zone, low opacity, entire video.

## Free production flow (all local or no-key)

1. **Script** (`script` stage): English beats first, 31 to 40 caption fragments with a keyword
   marked per fragment. For Telugu days write simple modern spoken Telugu.
2. **Voice**: `edge_tts` tool.
   - English male: `en-US-AndrewNeural` (warm), `en-US-GuyNeural`, `en-GB-RyanNeural`.
   - Telugu: `te-IN-MohanNeural` (male) or `te-IN-ShrutiNeural`.
   - Use `rate` `+5%` to `+10%` to hit the GT pace. It writes `<file>.words.json` word timings.
3. **Timing / captions**: use the Edge word timings, or run `transcriber` (faster-whisper,
   `model_size: base` for English, `small` for Telugu) on the narration to verify and to build
   word-level timestamps. For Telugu voice, caption text comes from the English script, aligned by
   fragment using the Telugu audio's segment times.
4. **Compose**: `render_runtime: "hyperframes"`, `composition_mode: "atelier"`.
   `npx hyperframes check` then `npx hyperframes render --workers 2 --output <project>/renders/final.mp4`.
   Use `audio` tracks in the composition for voice, music and SFX.
5. **Post** (FFmpeg): `loudnorm=I=-14:TP=-1.0:LRA=7`, then a compressed copy
   (`-crf 26`) if the file is over 30 MB.
6. **Verify**: ffprobe duration < 60 s, 1080x1920, 30 fps, audio present; look at 6 snapshot
   frames, hook frame first.

## Anti-patterns
- Cutting between unrelated stock-like shots (GT never does).
- More than one label or more than 4 caption words at once.
- A new idea with no visible object change.
- Copying a reference character, name, logo or script.
- Running over 60 s because the reference ran long. The references are 1 to 2.5 min; ours are not.
- Telugu text burned on screen (captions are English).

## Quality checklist
- [ ] Hook states a rule or problem within 3 s
- [ ] One continuous camera move, zero hard cuts (or one justified transition)
- [ ] Every spoken noun appears on screen within 0.3 s, label tag on first mention
- [ ] One accent-colored keyword per caption, same color as its object
- [ ] One HUD stat or countdown at the climax
- [ ] Finale shows the working result in its real setting
- [ ] Under 60 s, -14 LUFS, watermark present, captions English

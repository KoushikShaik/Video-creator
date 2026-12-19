# 3D Character Explainer (HyperFrames + Three.js)

House style for explained_in_60sec videos from now on: a real 3D Three.js scene with a
continuous camera, a glowing "flow" traveling through a cutaway diorama, and small 3D
characters who react to the story. It builds on `skills/creative/flow-trace-explainer.md`
(structure) and replaces its Remotion/2D recipe. Worked example:
`projects/how-messages-cross-oceans-3d-real/hyperframes/index.html` (realistic daylight)
and `projects/how-messages-cross-oceans-3d-telugu/` (stylised night, Telugu).

## When to use
Any "how does X reach me / work" topic with a physical path of 4 to 6 stages. If no path
exists, pick another topic or use the Remotion atelier route.

## Stack and rules
- Runtime: HyperFrames (`render_runtime: "hyperframes"`, `composition_mode: "atelier"`),
  Three.js r181 vendored locally (`libs/three.module.js` + `libs/three.core.js`, importmap
  `"three": "./libs/three.module.js"`); GSAP from the CDN for the overlay timeline.
- Read first: `.agents/skills/hyperframes-core`, `hyperframes-animation/adapters/three.md`,
  `threejs-lighting`, `threejs-materials`. Determinism: all motion is a pure function of
  the `hf-seek` time; use a seeded RNG (never `Math.random`/`Date.now`), no remote assets.
- Render: `npx hyperframes lint`, `snapshot --at ...` (look at the frames), then
  `npx hyperframes render --workers 2 --output ../renders/final.mp4`. About 3 to 6 minutes
  for 50 s on this machine (low RAM: keep workers at 2). Make a compressed copy
  (`ffmpeg -crf 26`) because files over 30 MB cannot be sent to the phone.
- Format: 1080x1920, 30 fps, under 55 s (hard limit 60). Watermark `@explained_in_60sec`
  centered at the top (y about 236), captions at the bottom (top about 1460), hook text
  in frame 1 with a dark gradient behind it so it reads on bright backgrounds.

## Look: "realistic daylight" (default from 2026-11-28)
The user asked for a different background and a bit more realism than the night-indigo
low-poly look. Do all of this:
- Renderer: `ACESFilmicToneMapping`, PCFSoft shadows (sun `DirectionalLight` with a 2048
  shadow map whose position/target follows the camera each frame), hemisphere fill light,
  light-blue fog. Set `toneMapped:false` on the glowing cable, pulse and sprites.
- Sky: gradient dome, sun glow, drifting cloud puffs. Hills in 3 hazy layers behind.
- Ground: procedural canvas textures (grass, sand, soil strata with stones, rock). The
  cutaway front face shows the strata; a separate rock slab below avoids texture streaks.
  Use `ribbon()` surfaces for grass/sand tops.
- Sea: translucent physical volume, scrolling wave texture, foam lines, seabed rocks,
  swaying seaweed, silver/orange fish, a cargo ship with containers.
- Town: instanced buildings with a window-grid facade texture and per-instance tints,
  road with lane marks, palms, shrubs.
- Characters: realistic proportions (head about 1/8 of height), eyes with whites and
  brows, ears, hair, clothes, hard hat and hi-vis vest for engineers, diving helmet;
  animation modes `idle`, `tap`, `wave`, `thumb`, `cheer` through one `poseChar()`.
- Signal: the only emissive element. Amber on wireless/copper, cyan inside the fibre.
- Alternate look (night, stylised) is still allowed when a topic suits it; say so in the plan.

## Language and voice (alternate days)
- The user wants alternating days: Telugu, then English. Keep the topic log
  (`projects/_daily/topics.md`) with a `language:` field and flip it each day.
- Telugu: script in Telugu script, captions in Noto Sans Telugu (Google Fonts link in the
  HTML), 3 words per caption chunk, font about 58 px, line-height 1.4. Telugu text is the
  agent's own translation and cannot be verified by the agent: say so in the final message.
- English: same layout, Poppins, 4 words per chunk, 66 px.
- TTS (free tier only): REST `generateContent` on `gemini-3.8-flash-tts`, voice `Charon`.
  **Send ONLY the narration text. Never add a style/direction prefix; the 3.8 models read
  it aloud.** Fall back to `gemini-3.8-flash-lite-tts`, then `gemini-3.1-flash-tts-preview`
  (one model per video; restart all lines on a switch). The response is a WAV; trim only
  leading/trailing silence (`silenceremove ... areverse ... areverse`, never
  `stop_periods=1`). Verify each clip's characters per second (Telugu 12 to 16, English
  14 to 17); a much longer clip means extra speech was read.
- Music: synthesized lo-fi bed (numpy) ducked under the voice (sidechaincompress), mixed to
  about -15 LUFS. Lyria is not free.

## Scene plan template (adapt per topic)
1. Hook (0 to 6 s): the viewer's everyday end (character with a phone/tap/bulb), on-screen
   hook in the first frame, camera pulls back to reveal the whole system.
2. One narration line per stage; camera waypoints at each line start (+0.2 s), one label chip
   (3 words max) per stage, a character reaction when the flow passes them.
3. Cutaway/inset for the one surprising detail (for example the cable cross-section).
4. Close the loop on the opening character with the flow arriving and a one-line ask.

## Checks before sending
Lint passes; snapshots at 6 or more times show no overlaps, off-centre items or unreadable
text; audio levels sane; total under 55 s; file under 30 MB (or send the compressed copy);
sources written to `sources.md`.

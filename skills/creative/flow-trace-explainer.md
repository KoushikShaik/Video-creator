# Flow Trace Explainer (reference-inspired style)

Use for "how does X actually get to me" explainers: electricity to a phone, water to a tap,
money between banks, a message across the ocean, a parcel, blood, a signal. Playbook:
`styles/flow-trace.yaml`. Pipeline: `animated-explainer` (or `animation`), atelier mode.

## Where this comes from

Distilled from analysing a public Telugu reel by the account GT Explains (train electricity
charging a phone, about 110 s, 1080x1920, about 8.9K likes and 234 comments when sampled).
This is a *technique study*. Never reuse its footage, script, branding, in-scene signage,
voice or exact topic.

### What the reference does (5-aspect read)

- **Subject:** one system, a train, with the electricity as the invisible hero. Subject
  transitions are continuous: coach interior, overhead wire, substation, locomotive roof,
  underframe cables, coach socket.
- **Subject motion:** nothing "acts"; the energy travels. Glowing orange and blue lines
  show current flowing through each part in physical order.
- **Scene:** daylight 3D diorama (green fields, tracks, station). Overlays are separate
  layers: a small ALL-CAPS label at key moments ("25,000 V", "PANTOGRAPH"), a faint
  top-left account watermark, word-highlighted bottom captions (orange current word),
  an in-scene branded sign, and a closing phone mock-up showing keyword comments.
- **Spatial framing:** vertical 9:16, subject filling the frame, mostly high or tracking
  angles that follow the flow.
- **Camera:** one continuous fly-through with no hard cuts (scene detection found none),
  moving at the pace of the narration; shells turn transparent (x-ray cutaway) to show
  internals.

### Why it works

1. **Relatable start:** it opens on a person charging a phone and asks where the power
   comes from. The viewer's own habit is the hook.
2. **Follow-the-flow structure:** one question, answered by tracing the path in physical
   order. Every stage is a visible location, so the story is also the camera path.
3. **Show the invisible:** glowing flow lines and x-ray cutaways make an abstract thing
   visible. That is the "aha".
4. **Minimal text:** one short label per stage, plus word-timed captions.
5. **One ask at the end:** keyword-comment CTA.
6. **Weak points to avoid:** about 110 s is long for a Reel; the topic was India-specific
   and niche. Our version stays under 55 s.

## Our version (inspired, not copied)

| Reference | Our change | Why |
|---|---|---|
| Daylight photoreal-ish 3D | Night diorama, indigo, isometric or low-poly, amber and cyan glow | Distinct, on-brand, and buildable at zero cost |
| 110 s | 40 to 55 s | Fits the account and Reel retention |
| Single topic family (trains) | Any traceable system | General account |
| Sales-funnel keyword CTA | One genuine ask matched to the video | Our ask rules |
| Regional language | English, male Charon voice | Account decision |
| Watermark top-left | `@explained_in_60sec` centered top | Account rule |

## How to build it with the tools that exist at zero cost

Blender is not configured, and paid video generation is out. Do it in code:

**Remotion atelier (default).** Read `skills/meta/bespoke-composition.md` first.
- **World and camera:** draw the whole journey as one wide SVG world in an `<svg>`, put
  it in a group, and animate that group's `translate` and `scale` through camera
  waypoints with `interpolate` and a cubic ease. Waypoint times = the narration line
  starts (+0.2 s). The camera never stops.
- **Pseudo-3D:** isometric projection helper `iso(x,y,z) = [(x-y)*cos30, (x+y)*sin30 - z]`,
  flat shading with three tones per solid (top, left, right), three parallax layers
  (far, mid, near) moving at different speeds.
- **Flow:** an SVG path through every stage; a bright pulse travels it using
  `stroke-dasharray` and `stroke-dashoffset` (or `getPointAtLength`), with a fading
  trail and a blurred glow copy underneath. The pulse position is a function of frame.
- **X-ray cutaway:** draw the shell, then fade its opacity to about 0.15 at the moment
  the narration says the part's name, revealing internals.
- **Labels:** one chip at a time, 3 words max, ALL CAPS, spring pop, about 1.5 s.
- **Open and close:** start on the viewer's everyday object, pull back to trace, and end
  back on it with the flow arriving.
- **Layout rules from earlier videos:** wrap content in a group translated (90,100) so
  it is centered on x=540; titles within about 780 px; watermark centered at top about
  y=236; word-timed captions at the bottom, top about 1460 px, 4 words per chunk, current
  word highlighted.

**HyperFrames plus Three.js (optional, richer).** `threejs_world` can fly a camera along a
path through a procedural low-poly scene. Use it when the system is genuinely 3D (a
building, a pipe network). Read `skills/creative/3d-world-generation.md` and
`.agents/skills/threejs-world-generation/SKILL.md`. It costs more iteration; sample first.

## Workflow checklist

1. Pick a system with a physical path of 4 to 6 stages. If you cannot name the stages in
   order, pick another topic.
2. Write the question hook from the viewer's everyday end ("Where does the power in your
   phone actually come from?"), score it with `ig-reel`'s hookscore.
3. One narration line per stage; keep each 5 to 8 s.
4. Verify every fact (numbers, names of parts) with a source; write `sources.md`.
5. Build camera waypoints from line start times; build the flow path; add one label
   per stage.
6. Render, extract 6 frames, look for overlaps and off-center items; fix; re-render.
7. Caption with `ig-caption`, one ask. Nothing is posted by the agent.

## Anti-patterns

- Cutting between unrelated shots instead of one continuous move.
- More than one label at a time, or labels over 3 words.
- Realistic people, logos, in-scene brand signs, or another creator's topic and script.
- Glow on everything (the flow must be the brightest thing).
- Padding to 90 s or more.

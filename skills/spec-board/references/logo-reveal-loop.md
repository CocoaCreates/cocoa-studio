# Logo reveal loop (studio template)

Terrence's standard (2026-12-07) for every school's **welcome / board open**, and for the **ribbon / fascia** and **scorer's table** versions of the same idea. The reference build is UT Arlington's welcome open:
https://preview.cocoacreates.com/uta-game-day/graphics/2026-12-05-graphics-pack/07-board-welcome-1920x1080.mp4

## The beat sheet (full screen, 20 seconds, seamless loop)
| Time | What happens |
|---|---|
| 0–5 s | The school's logo as a large 3D emblem, almost full screen on its own, facing forward with a gentle semi-rotation (a sway left and right; it never turns away from camera). Light glints across the edges. |
| 5–8 s | The camera rushes forward into the logo, it passes the lens, and the camera comes out on the underlying graphic (the venue welcome, a sponsor moment, etc.). |
| 8–15 s | The underlying graphic holds with subtle motion only: locked camera, text perfectly still and fully in frame. |
| 15–20 s | The logo flies back in from behind the camera and lands exactly on the opening frame, so the end matches the start and the file loops seamlessly. |

## How to build it (Higgsfield first)
1. **Logo file.** Use only official logo files the school supplied (`clients/<slug>/assets/`). If we only have a copy from the web or Studio HQ, ask Terrence before using it (UTA's was approved as a spec exception) and note it in `notes.md`.
2. **Two key frames, same canvas.**
   - *Logo frame:* `gpt_image_2_6` with the logo as the reference: rebuild it exactly as a 3D emblem (same silhouette, interior lines and colors; beveled, extruded edges; no TM, no text), centered, about 85% of frame height, on the school's dark brand color with the same stripes/glow as the graphic underneath.
   - *Graphic frame:* the approved underlying graphic (for example the welcome still).
   - Check the 3D logo against the original at 100% before any video.
3. **Three anchored clips** (`seedance_2_5`, mode `omni_reference`, 1080p, `generate_audio:false`), each with `start_image` and `end_image`:
   - A, 8 s: logo → graphic (sway 0–5 s, zoom-through 5–8 s).
   - B, 7 s: graphic → graphic, locked-off camera, "returns to its starting pose".
   - C, 5 s: graphic → logo (logo flies back in and settles on the first frame).
4. **Align and join** with `tools/logo-loop/build_loop.py a.mp4 b.mp4 c.mp4 out.mp4`. It measures how each clip's graphic is framed, moves the middle clip onto the others' framing (the UTA fix: clip B came out 35 px higher), joins with 0.5 s dissolves, stretches B to hit exactly 20 s and blends the last half second into frame 1 so the loop has no jump. It prints how far the middle clip was off before the fix; then spot-check the joins (step 5).
5. **Check** frames at every join and the loop point, the logo against the original, and that no text is ever cropped or covered. Encode H.264, 1920×1080 (or the board's canvas), 24 fps, no audio.

## Ribbon / fascia (24:1) and scorer's table (8:1)
Same beats and timing, adapted to the strip:
- Generate key frames at 21:9 with the logo at about 85% of the strip's height, then place them on the real canvas (`../studio-standards/references/board-canvases.md`): extend the brand background left and right, and for the ribbon repeat the logo at even spacing so the strip reads at any length.
- The zoom-through reveals the strip's own graphic (welcome message, school name marquee or partner slot). Keep type static and on solid backing; legible from the upper deck.
- Build each strip from the same logo frame as the full-screen open so all boards match in the same moment, and keep all three in sync (same 20-second timing) for whole-venue looks.

## Never
Invent or alter a logo, use an official logo the school didn't supply without Terrence's OK, or name the tools on client pages.

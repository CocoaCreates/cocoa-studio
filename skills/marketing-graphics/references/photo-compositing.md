# Photo compositing standard

**Default (Terrence, 2026-12-05): generate the finished still in Higgsfield from the real photo, then run the accuracy check in `higgsfield-accuracy.md`.** The methods below are fallbacks.


Terrence's standing direction: cut-outs must meet the highest professional standard, and action shots keep their context (hair, the arena, and the other athletes who make the photo work).

## Technique: plate + matching cut-out ("woven type")
1. **Pick the right photo.** Prefer a sharp, well-lit action frame where the featured athlete is clearly separated. Use the largest source available. Sidearm sites serve WebP even when the URL says .jpg; convert it to a real JPEG before opening it in Photoshop.
2. **Upscale first.** Resize the image to 200% with Preserve Details before any selection.
3. **Cut the featured athlete(s).** Run Select Subject, intersect it with a hand-traced polygon that follows the athlete's silhouette (feather 3 px), then Refine Edge: smart radius about 7 px for hair, shift edge -8%, color decontamination on, output to a new layer with a mask. Never use straight-line polygon cuts through a person, and never crop a person off with a hard edge.
4. **Keep the full photo as the plate.** Rebuild the plate from the original file with the identical resample steps so it lines up pixel for pixel. The background, crowd, defenders and teammates stay.
5. **Stack** from top to bottom: info text, bottom gradient, cut-out, big display type, grade, plate. The type sits between the plate and the cut-out, so it weaves behind the athletes.
6. **Grade both layers the same.** Apply the client-color grade (for example, primary color on Multiply at about 55%) to the plate, and clip the same grade to the cut-out. If they differ, a tonal seam shows wherever the mask crosses a person.
7. **Check every letter.** Zoom to 100% wherever type meets a person. Fix any straight seam or sliver by editing the cut-out's mask with a soft edge, or let the letter sit in front.
8. **Legibility.** Put info text over a soft gradient, not a solid band that chops the athletes. Display type should still read as words.

## Photos
For spec and outreach work, photos may come from the school's public athletics site when Terrence asks for them. Use real names only from the official roster. Official logo files are still used only if the client supplied them.

## Workflow notes for Photoshop on the Mac
- Run scripts from File > Scripts > Browse.
- Write each script revision to a new file name. The file picker greys out files edited in place.
- Save the working doc as a PSD before reopening its source. `app.open` on a file that is already open returns the same document.

## Fallback route: Higgsfield layout + real athletes (hybrid)
Use this only when a Higgsfield still fails the accuracy check (`higgsfield-accuracy.md`) on an athlete and targeted fixes don't solve it. On 2026-12-05 Terrence chose straight Higgsfield output (the Alcorn "v2") as the default because it looks better.
1. Generate the layout in Higgsfield (gpt_image_2_6) with the real action photo as the reference. Write out the exact text, palette and style in the prompt. This sets the composition, background, lighting and type.
2. Ask Higgsfield for an empty version of that layout: every player removed, the background, type and text kept exactly. Upscale it to 2K.
3. Run Higgsfield remove_background on the original photo (for the real athletes) and on the generated layout (for alignment). Find the scale and position that best overlap the two mattes (IoU search).
4. Composite at the final size: the empty layout, then a soft contact shadow, then the real athletes color-matched to the layout's grade (keep the original contrast), then the layout's text and panels restored on top.
5. Check at 100%: faces, hair edges against the type, and spelling. Source sharpness is the limit, so ask the school's sports information office for full-resolution originals when you can.

## When the photo is crowded: Higgsfield route
If Photoshop cut-outs cannot get clean edges where the type meets the players (for example in busy, overlapping action), generate the finished still in Higgsfield (gpt_image_2_6) with the real action photo as the reference image. Write out the exact text, palette and layout in the prompt, and tell it to keep faces, hair and uniforms as photographed. Then upscale to 2K and export at the exact canvas size. Check each result at 100%: spelling, clipped text, and whether every athlete still looks like themselves. Tell Terrence the athletes are AI re-renders before anything is posted. (Terrence approved this route on 2026-12-02 for the Alcorn State pack.)

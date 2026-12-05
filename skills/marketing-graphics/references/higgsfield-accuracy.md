# Higgsfield accuracy check (stills and motion)

Higgsfield is the studio's primary tool (Terrence, 2026-12-05). It redraws the photo, so every piece gets this check before it ships.

## Generate
1. Use the real action photo as the reference image (`media_import_url` with the source URL; prefer full-resolution originals from the school's SID).
2. Model: `gpt_image_2_6` for stills. Write the exact text in quotes, the hex palette, the layout and the style template, and say: "Keep the featured player exactly as photographed: same face, hair, tattoos, pose, uniform, number and ball; do not redraw or beautify anyone."
3. Edit with targeted passes (the generated image as the reference, "keep everything the same except ...") rather than starting over.
4. Upscale the approved image to 2K (`upscale_image`), then export at the exact canvas size (crop to the ratio, don't stretch).

## Check every piece at 100% before delivery
- **Text:** every word spelled exactly as in the request: names, opponents, dates, times, venues and bracketed placeholders. Nothing is clipped at the edges, and there is no extra text.
- **Athletes:** face, hair, skin tone, tattoos and build match the reference photo. The jersey number, the school name on the jersey and the uniform colors are correct, and the hands, arms and ball look right.
- **Brand:** the school's palette, no invented logos or sponsor marks, and official logos only if the client supplied them.
- **Background:** no garbled signs or crowd faces in the foreground.
If anything fails, fix it with a targeted edit pass. If an athlete still isn't accurate after two passes, use the hybrid fallback in `photo-compositing.md`, which keeps the real athlete from the original photo.

## Motion
Generate from the approved still (image-to-video) so the look matches, and check the same points on the first and last frames. Keep type static or add it in the edit if the model warps letters.

## Never
Name Higgsfield or any tool on client-facing pages, captions or emails.

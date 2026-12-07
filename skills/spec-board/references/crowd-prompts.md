# Crowd prompts template (3-pointer, Make Some Noise, Let's Go, Win, ribbon pump)

Terrence's direction (Dec 7, 2026): crowd prompts follow two reference patterns. Use them as **style references only**. Never copy their layouts, characters or wording one-for-one, and never name them or their creators on client pages.

- **3D word-art board prompts** (ref: Rob Rossi, "MLB Houston Astros: Pitch", behance.net/gallery/73644211). Chunky extruded 3D lettering is the hero: bright faces, beveled highlights, deep extrusion in the team's dark color, paper grain. Radial starburst rays behind, sport balls streaking with motion trails, bold diagonal stripe bands cutting two corners, light halftone grit.
- **Pump-style prompts, especially LED ribbons** (ref: Jeff Beeson, "Celebrity Pump for in Stadium LED Ribbons", behance.net/gallery/238063055). Posterized duotone photo panels, giant extra-condensed type ("NOISE!", "GET LOUD!", "LOUDER!", "NOW!"), stacked/repeated outline echoes of the word, side-panel/center-panel splits, shattered-glass crystal textures, fast rhythmic punches and flashes.

## Build (Higgsfield)
1. Key frames in gpt_image_2_6, two per board prompt: **A** = posterized photo beat (client's own photo, duotone in team colors, kept inside a tilted panel with its background, per the no-hard-cutout rule) with a short word; **B** = 3D word-art payoff. Spell every word in the prompt and list it as "spelling exactly ...".
2. Motion in seedance_2_5 omni_reference, start_image A → end_image B, 6-8 s, 1080p, no audio: punch-ins, whip flash between beats, slam + bounce on the 3D type, glint sweep.
3. For a payoff-only piece (Win), pass the final frame as end_image only so the type can slam in.
4. Ribbon pump: make each panel as a 21:9 frame with a thin band in the same place as the scorer's table band (copy the band from an existing band frame as image 1), animate 5 s loops start=end, crop the band to 8:1 and hstack panels (side / center / side) for 24:1.
5. Accuracy check every frame: spelling, jersey numbers, the player's real pose and face (if the model invents a new pose, crop the source photo on the player and re-import), logo shape against the supplied logo.

## Standard set
| Prompt | Beat A | Beat B |
|---|---|---|
| 3-pointer | photo panel + "THREE!" | 3D "[NICKNAME] THREE" over giant 3 |
| Make Some Noise | panels: MAKE SOME / NOISE! over photo / GET LOUD! | stacked "LOUDER!" + pride meter maxed |
| Let's Go | stacked "LET'S GO" + photo panel | 3D "LET'S GO [NICKNAME]!" with logo starburst |
| Win | (build-in) | 3D "[NICKNAME] WIN!" + confetti + photo panel |
| Ribbon pump | GET LOUD! panel | NOISE! photo panel (center) |

First built for N.C. A&T (Dec 7, 2026): https://preview.cocoacreates.com/ncat-game-day/graphics/2026-12-07-spec-pack/

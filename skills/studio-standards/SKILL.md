---
name: studio-standards
description: Cocoa Creative house standards for any client creative work. Use whenever working on a Cocoa client, school, team, proposal, spec board, game day graphics, preview site or brand file, or when someone asks "what are our rules", "what do we charge", or "how should this look".
---

# Cocoa Creative studio standards

Cocoa Creative (CEO and Creative Director: Terrence Thames) builds game day video board content, broadcast graphics, partner activations and marketing graphics for college athletics (mid-majors, D2s, HBCUs) and high schools.

## Who does what

- The creative team handles client files, proposals, spec work, graphics, preview sites and client updates.
- Terrence alone handles prospecting and all client email. Never send, draft or schedule email to a client or prospect from this toolkit. When a deliverable is ready to go out, tell the team member to hand the link to Terrence.

## Writing rules (all client-facing copy)

- Plain, warm, confident and concise.
- Never use the word "sales" to describe Cocoa's work. Say "partnerships", "revenue" or "partner activations".
- Never say Cocoa is in Iowa. If location comes up, say "the Heartland".
- No free offers. Spec work is made only for a client Terrence has already met, and only when the client file says `stage` is `met` or later.
- Use real facts about the client. Never invent statistics, quotes, player names, sponsors or partner logos. Use clearly marked stand-ins: "Player Name", "Opponent", a dashed "Partner logo" panel.
- Never name the programs or tools used to make the work (Higgsfield, Photoshop, After Effects, Illustrator, AI and so on) on client-facing pages, captions, notes or emails. Describe the style and the result only (Terrence, 2026-12-05).
- Never use a client's official logo files unless the client supplied them (they live in `clients/<slug>/assets/`). Until then, use the school name set in the brand display face.

## Design rules

- High design with an "Apple website feel": big type, generous space and strong font pairings.
- Always build in the client's own palette from `clients/<slug>/client.json`. Never use generic styling.
- Light text on dark or primary colors; dark text on light accent colors such as gold or orange. Keep body text at 4.5:1 contrast or better.
- Every page must work at phone width (390px) with no sideways scroll.
- Respect `prefers-reduced-motion`.
- Client pages carry `noindex, nofollow`.
- Every page under a proposal (graphics packs, spec pages, decks, galleries) has a way back: a pinned "← Back to the [School] proposal" bar at the top and a matching button at the bottom, in the school's colors, linking to `/<slug>/`. Copy it from `references/back-to-proposal.html` (Terrence, 2026-12-05).

## Where things live

- Client data: `clients/<slug>/` in the cocoa-studio repo, containing `client.json`, `notes.md` and `assets/`.
- Client-facing pages: the `cocoa-previews` repo, served at `https://preview.cocoacreates.com/<slug>/`:
  - `/<slug>/` holds the proposal.
  - `/<slug>/spec/` holds the spec work.
  - `/<slug>/graphics/` holds the graphics sets.
- Pricing: `references/pricing.md`. Board canvas sizes: `references/board-canvases.md`.

## Connected tools the team may use

- GitHub (the cocoa-previews and cocoa-studio repos) and Netlify (the cocoa-previews site) for publishing.
- **Higgsfield is the primary tool for all content, stills and motion** (Terrence, 2026-12-05). It works the same for every team member who sends a request, and its results look best. Use it for game day posts, final scores, announcements, posters, email headers, board moments, hype opens, plates and b-roll.
- Secondary: Adobe (Photoshop, Express) for cleanup, exact resizes and print prep; After Effects (on a designer's Mac) for template-driven motion comps; Illustrator for vector marks and patterns. Use these only when a request names them or a piece truly needs them.
- **Accuracy comes first with Higgsfield stills.** Generate from the real photo as the reference and follow the accuracy check in `../marketing-graphics/references/higgsfield-accuracy.md` before anything ships.
- **Design requests use only the tools named in the request.** Each request in Studio HQ carries a tool per piece (`assetPlan[].tool`: Photoshop, Illustrator, Higgsfield, After Effects, or Higgsfield + After Effects) and a style template. Build every piece in exactly that tool and in that style.
- **Never substitute.** Do not build a requested design as hand-coded HTML/CSS rendered to an image, and do not use Claude's own Design artifact type or any other Claude-native design tool in place of the requested one. HTML/CSS is only for web pages (proposal sites, spec pages, contact sheets) or when the request itself picks it.
- **When a requested tool can't be reached** (a connector refuses, After Effects needs the designer's Mac, a file can't be fetched), stop that piece and ask instead of substituting: set the request's `status` to `needs-answer` and write the question (see "Questions on requests" below).
- "Claude decides per piece" in a request means Higgsfield first, and another connected tool only where it clearly fits better. Never HTML/CSS.
- Studio HQ's request form defaults every piece to Higgsfield. Team members can still pick a secondary tool for any piece, and that pick is followed.

## Questions on requests (Studio HQ)

Questions must be answerable on the front end, not only in Claude's notes.

- To ask: set `status` to `needs-answer` and write `questions` as a list, each `{ "q": "one clear question", "options": ["optional", "quick picks"] }`. Keep `response` as a one-line summary.
- Studio HQ shows these in a "Questions for you" panel and on the request, with an answer box.
- When someone answers, HQ writes `answer` (latest text), appends to `answers` ([{at, text, items:[{q,a}]}]) and sets `status` back to `new`. Read `answer` before continuing, then clear `questions`.
- Always set `resultUrl` to a full https:// link when a request is done (a preview page, artifact or file link), so "Open result" works. Use full https:// URLs in `response` text.

"""Cocoa proposal "Send your choices" section (the NC Central format).

Builds the section, its CSS and its script for a proposal page, so every
proposal ends the same way: the client's picks from the estimate, extra
interests, notes, their name and email, and one button that sends it all to
Cocoa through the site's form (proposal-choices). Netlify emails each
submission to Terrence and info@, and the page shows a thank-you.

Pages call renderSend(lines, total, from, board) from their estimate code:
lines = [[label, amount, fromFlag], ...].
"""

DEFAULT_EXTRAS = [
    ("Video production (features, hype videos, commercials, event recaps)", "Video production", "Features, hype videos, commercials and event recaps"),
    ("Marketing and social media support", "Marketing and social media", "Campaigns, content calendars and social support across sports"),
    ("Fundraising and campaign creative", "Fundraising and campaign creative", "Donor, facilities and capital campaign pieces"),
]

CSS = """
  /* Send your choices (Cocoa standard) */
  .ccs { color: #FFFFFF; }
  .ccs .ccs-eyebrow { font-size: 13px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: rgba(255,255,255,.82); margin: 0; }
  .ccs h2 { color: #FFFFFF; }
  .ccs-lede { font-size: 18px; color: rgba(255,255,255,.88); max-width: 760px; margin-top: 6px; }
  .ccs-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 28px; }
  .ccs-card { background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.18); border-radius: 16px; padding: 22px; }
  .ccs-card h3 { color: #FFFFFF; font-size: 22px; margin: 0 0 12px; }
  .ccs-sum .line { display: flex; justify-content: space-between; gap: 12px; padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,.14); font-size: 15px; }
  .ccs-sum .line.total { font-weight: 700; border-bottom: 0; }
  .ccs-fine { font-size: 14px; color: rgba(255,255,255,.82); margin-top: 12px; }
  .ccs-fine a, .ccs-foot a, .ccs-err a { color: #FFFFFF; }
  .ccs-opt { display: flex; gap: 12px; align-items: flex-start; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,.14); cursor: pointer; }
  .ccs-opt input { width: 20px; height: 20px; margin-top: 3px; accent-color: var(--ccs-accent); flex: none; }
  .ccs-opt span { font-weight: 700; color: #FFFFFF; }
  .ccs-opt small { display: block; font-weight: 400; color: rgba(255,255,255,.82); font-size: 14px; }
  .ccs-field { display: block; margin-top: 14px; font-weight: 700; color: #FFFFFF; font-size: 15px; }
  .ccs-field input, .ccs-field textarea { display: block; width: 100%; box-sizing: border-box; margin-top: 8px; border-radius: 10px; border: 1px solid rgba(255,255,255,.3); background: rgba(0,0,0,.2); color: #FFFFFF; padding: 11px 12px; font: inherit; font-weight: 400; }
  .ccs-field input:focus-visible, .ccs-field textarea:focus-visible { outline: 3px solid var(--ccs-accent); outline-offset: 1px; }
  .ccs-who { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; margin-top: 18px; }
  .ccs-who .ccs-field { margin-top: 0; }
  .ccs-cta { display: flex; flex-wrap: wrap; gap: 16px; align-items: center; margin: 26px 0 30px; }
  .ccs-cta span { color: rgba(255,255,255,.82); font-size: 14px; }
  .ccs-btn { display: inline-flex; align-items: center; justify-content: center; padding: 15px 26px; border-radius: 999px; border: 0; cursor: pointer; font: inherit; font-weight: 800; font-size: 16px; background: var(--ccs-accent); color: var(--ccs-ink); }
  .ccs-btn:hover { filter: brightness(1.08); }
  .ccs-btn:disabled { opacity: .6; cursor: wait; }
  .ccs-err { margin-top: 4px; color: #FFFFFF; background: rgba(0,0,0,.28); border-left: 4px solid var(--ccs-accent); padding: 12px 14px; border-radius: 8px; font-size: 15px; }
  .ccs-thanks { margin-top: 28px; background: rgba(255,255,255,.1); border: 1px solid rgba(255,255,255,.24); border-top: 4px solid var(--ccs-accent); border-radius: 16px; padding: 30px 28px; max-width: 820px; }
  .ccs-thanks h3 { color: #FFFFFF; font-size: clamp(26px, 3vw, 34px); margin: 0 0 10px; }
  .ccs-thanks p { color: rgba(255,255,255,.9); font-size: 17px; margin: 0 0 8px; }
  .ccs-thanks .ccs-sum { margin-top: 16px; }
  .ccs-foot { color: rgba(255,255,255,.88); margin-top: 8px; }
  @media (max-width: 820px) { .ccs-grid, .ccs-who { grid-template-columns: 1fr; } }
"""


def section(school, change_links_html, extras=None, accent="var(--orange)", ink="var(--navy)", cls="next"):
    extras = extras or DEFAULT_EXTRAS
    opts = "\n".join(
        f'        <label class="ccs-opt"><input type="checkbox" name="extra" value="{v}"><span>{t}<small>{s}</small></span></label>'
        for v, t, s in extras)
    return f"""<section class="{cls} ccs" id="send" style="--ccs-accent:{accent};--ccs-ink:{ink}">
  <div class="wrap">
    <p class="ccs-eyebrow">Your choices</p>
    <h2>Send us what you&rsquo;d like to explore</h2>
    <p class="ccs-lede">Your picks from this page are gathered below. Add anything else you&rsquo;d like help with, and send it to the Cocoa Creative team. We&rsquo;ll come back with a written proposal shaped around it.</p>
    <form id="ccsForm" name="proposal-choices" method="POST" action="/" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="proposal-choices">
    <input type="hidden" name="subject" data-remove-prefix value="{school} sent their game day choices">
    <input type="hidden" name="school" value="{school}">
    <input type="hidden" name="page" value="">
    <input type="hidden" name="choices" value="">
    <input type="hidden" name="interests" value="">
    <p hidden><label>Leave this empty <input name="bot-field"></label></p>
    <div class="ccs-grid" id="ccsBody">
      <div class="ccs-card">
        <h3>From this proposal</h3>
        <div id="sendSummary" class="ccs-sum"></div>
        <p class="ccs-fine">Change these in {change_links_html}.</p>
      </div>
      <div class="ccs-card">
        <h3>We&rsquo;re also interested in</h3>
{opts}
        <label class="ccs-field">Anything else?<textarea id="sendNotes" name="notes" rows="3" placeholder="Other sports, dates, partners or questions"></textarea></label>
      </div>
    </div>
    <div class="ccs-who" id="ccsWho">
      <label class="ccs-field">Your name<input name="name" autocomplete="name" required></label>
      <label class="ccs-field">Your email<input type="email" name="email" autocomplete="email" required></label>
      <label class="ccs-field">Your title (optional)<input name="title" autocomplete="organization-title"></label>
    </div>
    <div class="ccs-cta" id="ccsCta"><button class="ccs-btn" type="submit" id="sendBtn">Send our choices to Cocoa Creative</button><span>Goes straight to the Cocoa Creative team.</span></div>
    <div id="ccsErr" class="ccs-err" role="alert" hidden></div>
    </form>
    <div id="ccsThanks" class="ccs-thanks" role="status" tabindex="-1" hidden></div>
    <p class="ccs-foot">Cocoa Creative &middot; <a href="mailto:Terrence@CocoaCreates.com">Terrence@CocoaCreates.com</a> &middot; <a href="tel:+13193896266">319-389-6266</a></p>
  </div>
</section>"""


SCRIPT = """
/* Send your choices (Cocoa standard): posts to the proposal-choices form */
const ccsMoney = n => "$" + Math.round(n).toLocaleString("en-US");
let SEND = { lines: [], total: 0, from: false, board: false };
const ccsAmt = (v, f) => v < 0 ? "−" + ccsMoney(-v) : (f ? "from " : "") + ccsMoney(v);
const ccsEsc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function ccsRows() {
  const { lines, total, from, board } = SEND;
  return lines.map(([l, v, f]) => `<div class="line"><span>${ccsEsc(l)}</span><span>${ccsAmt(v, f)}</span></div>`).join("")
    + (board ? `<div class="line"><span>Video board partnership</span><span>Pricing requested</span></div>` : "")
    + (total ? `<div class="line total"><span>Estimated season investment</span><span>${from ? "from " : ""}${ccsMoney(total)}</span></div>` : "");
}
function renderSend(lines, total, from, board) {
  SEND = { lines: lines || [], total: total || 0, from: !!from, board: !!board };
  const el = document.getElementById("sendSummary");
  if (el) el.innerHTML = ccsRows() || `<div class="line"><span>No package or items chosen yet</span><span></span></div>`;
}
function ccsChoicesText() {
  const { lines, total, from, board } = SEND;
  let t = lines.length ? lines.map(([l, v, f]) => `- ${l}: ${ccsAmt(v, f).replace("−", "-")}`).join("\\n") : "- No package chosen yet";
  if (total) t += `\\nEstimated season investment: ${from ? "from " : ""}${ccsMoney(total)}`;
  if (board) t += "\\nPlease send options and pricing for a video board partnership.";
  return t;
}
(function () {
  const form = document.getElementById("ccsForm");
  if (!form) return;
  form.addEventListener("submit", async e => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    const extras = [...form.querySelectorAll("input[name=extra]:checked")].map(x => x.value);
    form.elements.page.value = location.href.split("#")[0];
    form.elements.choices.value = ccsChoicesText();
    form.elements.interests.value = extras.join("; ") || "None selected";
    const data = new URLSearchParams();
    for (const [k, v] of new FormData(form)) if (k !== "extra") data.append(k, v);
    const btn = document.getElementById("sendBtn"), err = document.getElementById("ccsErr");
    btn.disabled = true; btn.textContent = "Sending…"; err.hidden = true;
    try {
      const r = await fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: data.toString() });
      if (!r.ok) throw new Error(r.status);
      const name = (form.elements.name.value.trim().split(/\\s+/)[0]) || "";
      const notes = form.elements.notes.value.trim();
      const th = document.getElementById("ccsThanks");
      th.innerHTML = `<h3>Thank you${name ? ", " + ccsEsc(name) : ""}.</h3>
        <p>Your choices are on their way to the Cocoa Creative team. Terrence will be in touch soon to talk through next steps.</p>
        <p>Here&rsquo;s what you sent:</p>
        <div class="ccs-sum">${ccsRows() || `<div class="line"><span>No package or items chosen yet</span><span></span></div>`}
        ${extras.map(x => `<div class="line"><span>Also interested in: ${ccsEsc(x)}</span><span></span></div>`).join("")}
        ${notes ? `<div class="line"><span>Notes: ${ccsEsc(notes)}</span><span></span></div>` : ""}</div>`;
      form.hidden = true; th.hidden = false; th.focus();
    } catch (x) {
      const body = encodeURIComponent(`Hello Cocoa Creative team,\\n\\nHere is what ${form.elements.school.value} would like to explore:\\n\\n${ccsChoicesText()}${extras.length ? "\\n\\nWe're also interested in:\\n" + extras.map(e => "- " + e).join("\\n") : ""}${form.elements.notes.value.trim() ? "\\n\\nNotes:\\n" + form.elements.notes.value.trim() : ""}\\n\\n${form.elements.name.value}`);
      err.innerHTML = `We couldn&rsquo;t send that just now. Please try again, or <a href="mailto:Terrence@CocoaCreates.com?subject=${encodeURIComponent(form.elements.school.value + " game day proposal: our choices")}&body=${body}">email your choices to Terrence</a>.`;
      err.hidden = false; btn.disabled = false; btn.textContent = "Send our choices to Cocoa Creative";
    }
  });
})();
"""

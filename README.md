# neuravon-reels
Daily Instagram Reels for @neuravonlabs (NEURAVON). Videos live in `videos/`, Buffer pulls them from
`https://raw.githubusercontent.com/leutrim22/neuravon-reels/<commit-sha>/videos/<file>.mp4`.

## Engine (premium themes)
`engine/lib.py` + `engine/common.py`. 1080x1920, 30 fps, 14–18 s. Each reel script sets its theme on line 1:
`import os; os.environ["NEURAVON_THEME"] = "noir_gold"` then `from common import *`.

Themes (rotate — never the same theme two posts in a row, check POSTED.md):
- `noir_gold` – black, champagne gold, serif headlines, hairline frame (luxury)
- `ivory_editorial` – ivory paper, black serif, deep green accent (magazine)
- `midnight_aurora` – deep navy with soft violet/teal aurora (tech, AI)
- `graphite_chrome` – graphite, silver, electric blue, light sweep (product/SaaS)
- `emerald_luxe` – deep emerald, mint accent, serif (brand classic)

Use only theme tokens for colors: BG, WHITE (text), GREY (muted), EM (accent), EM_D (hairline), CARD/CARD2/CARD3,
ON_ACCENT (text on accent), RED/RED_BG. Helpers: anim_line, label_c (spaced caps label), rule_c (thin line),
card_box, cta_end(img, t, start, "button text"), main(frame, TOTAL, "neuravon_<date>_<HHMM>").
Premium rules: lots of empty space, one idea per scene, max ~7 words per headline, slow expo easing, no emoji in video.
`python3 script.py 2 6 10 15` saves preview frames to engine/out/, `python3 script.py` renders to videos/.

## Brand rules
- NEURAVON = AI engineering & digital products studio. Tagline: "Intelligence, engineered."
- Services: AI agents (support, sales, booking, WhatsApp/Instagram), 3D websites, automation, custom software.
- Projects: MailOK (website monitoring SaaS), FlyEsim (eSIM), LBauto24 (car marketplace), Orihost (hosting), GrowthX (agency site).
- All on-screen text and captions in Albanian. Caption: hook, 2–4 value lines, CTA to DM, ~10 hashtags.
- No real people's faces, no fake reviews/numbers/clients, no prices unless given.

## Real footage (REQUIRED for every reel – the user's chosen style)
`engine/overlay.py` puts the NEURAVON typography + end card on top of real footage (Canva AI video, free stock footage)
and keeps the footage's music. See engine/2026-12-04_1200.py. Footage files live in `footage/`.
Every reel = real cinematic footage (Canva AI video when the Canva AI limit allows, otherwise free Pexels stock video,
9:16 portrait, no people's faces in close-up, no logos/text in the shot) + NEURAVON overlay via overlay.compose:
4 short Albanian cues in the top third (hook / build / payoff / closing line), then the 3 s end card.
Pick the theme so its accent matches the footage's colours (warm footage → noir_gold, cool/blue → midnight_aurora or graphite_chrome,
bright daylight → ivory_editorial, green tones → emerald_luxe). Pure animated-text reels are no longer used.

Free footage workflow: search Pixabay API → python3 engine/footage.py footage/pixabay_<date>_<HHMM>.mp4 "<url>@start-end" ... --pad A|B|C
(builds 9:16 footage with crossfades + an original music pad) → overlay script → render. Example: engine/2026-12-04_1200_pixabay.py.
Check thumbnails first: skip cartoons/illustrations, visible logos, readable signs and close-up faces.

FOOTAGE MIX RULE (user's request): every reel combines TECHNOLOGY shots (AI, holograms, code, data/server rooms, digital globe, circuits, robot hands, futuristic UI) with REAL-LIFE shots (people's hands, phones, cafés, shops, offices, city). Typical order: real-life problem → technology solution → real-life result. Never all-tech, never all-real-life.

## VARIETY RULE (user's request, 7 Dec 2026) — replaces the old "reel_02 look only" rule
Every reel must look DIFFERENT from the previous ones: a different animation type, a different layout and a different
colour palette. Only the NEURAVON brand stays the same on every reel:
- the logo (white N with the emerald dot, never recoloured), the small top-left NEURAVON bug,
- the black end card: logo draw-on, "NEURAVON", "Intelligence, engineered.", CTA pill "<DM word> → @neuravonlabs".

### Default engine: Remotion (remotion/)
`remotion/src/Reel.tsx` = 11.5 s content + 3.5 s fixed end card, 1080x1920, 30 fps, 15 s.
Templates (animation types) – never the same as either of the previous 2 reels in POSTED.md:
- `kinetic` – struck-out line, then word-by-word slam headline, then stacked cards (items t/d, title)
- `chat` – phone mockup, AI agent conversation with typing dots (items b:"me"|"ai", t; footer)
- `split` – before/after with a sliding divider (items t = before, d = after; title = after label, footer = before label)
- `orbit` – 3D rotating carousel of cards (items t/d, 3–6 of them; title, footer)
- `countdown` – giant flipping numbers 3-2-1, one point each (items t/d; footer)
- `terminal` – typed command log + result line (items t, b:"ok" for green lines; title, footer)
- `stack` – exploded 3D website: the page tilts isometric, layers lift apart and light up one per point, then snap back (items t/d, 3 of them; title; footer = "closing line|small line")
- `lingo` – multilingual AI agent: greeting slot-machine hook, language pills (DE/IT/EN) on top, one conversation per language decodes letter by letter and slides to the next, then a takeaway (items b = code, t = customer, d = AI reply, tags = [greeting, language name in Albanian]; title; footer = "takeaway|small line")
- `flow` – one event triggers a chain: notification drops in (hook[0] = notification text, hook[1] = headline), then a vertical rail draws itself and a glowing pulse lights each step card (items t/d, 3–5; title = rail header; footer = "takeaway|small line")
- `poll` – Instagram-style quiz: answer pills A/B/C get ticked one by one and reveal a line (items t/d; title = "question|answer header", footer = "takeaway|small line")
- `sort` – inbox triage: messages drop in, a scan line reads each, then the card flies into one of two lanes (AI / owner) and stacks with a result tag (items t = message, b = "ai"|"me", d = tag; title = "header|left lane|right lane"; footer = "takeaway|small line")
- `calendar` – new-year odometer + tear-off wall calendar: hook[0] small label, the year digits roll old→new with a spark burst, hook[1] headline; one calendar page per item tears off and falls (items t/d, tags[0] = page label, 3–4; title = "oldYear|newYear|header"; footer = "takeaway|small line")
New templates are welcome (add to src/templates and the map in Reel.tsx) – e.g. stats bars, quiz/poll, timeline, map pins.
Palettes (in src/brand.tsx): emerald, arctic, ember, violet, crimson, gold, lime, rose, cobalt (royal blue), midnight (navy + bright gold), frost (light blue-white + royal blue), ivory (light). Never the same palette as either
of the previous 2 reels. Add new palettes freely; keep the logo/end card untouched.
Workflow: write `remotion/reels/<date>_<HHMM>.json` (template, palette, hook[2], body{title,items,footer}, cta), then
`cd remotion && npm ci` (first time) and `python3 render.py reels/<file>.json --still 1.5,5,8,10.5` → look at out/*.png,
fix overflow/overlap, then `python3 render.py reels/<file>.json --pad A|B|C` → videos/neuravon_<date>_<HHMM>.mp4 with music.
Texts: Albanian, short (≤7 words per headline), correct ë/ç, no emoji in the video, no invented clients/results/prices.


### MUSIC RULE (user, 7 Dec 2026): no more soft pads
Every reel gets an original, energetic beat from engine/beats.py (styles house, trap, phonk, afro, edm; --seed changes
key/chords/melody). Pass it with render.py --beat <style> --seed <n>; never the same style as the previous reel.
Real trending songs cannot be embedded (copyright; Instagram's music library is only available inside the app).

### REAL WEBSITES RULE (user, 7 Dec 2026)
Whenever a reel mentions a website/project NEURAVON built, show its REAL name, REAL domain and REAL screenshots
(remotion/public/sites/*.webp, template `showcase` or `orbit` with img/url). Domains: MailOK mailok-liard.vercel.app,
FlyEsim flyesim.me, LBauto24 lbauto24.com, Orihost orihost.com, GrowthX growthx.site, Karadaku karadaku.com. Put the domain in the caption too.
Only state facts visible on the real site; never invent features, numbers or clients.

### Optional: footage reels
The Pixabay/Canva footage pipeline (engine/overlay.py + footage.py) can still be used for variety (max 1 in 3 reels),
with any of the 9 themes in engine/lib.py (noir_gold, ivory_editorial, midnight_aurora, graphite_chrome, emerald_luxe,
ember_orange, crimson_noir, violet_neon, arctic_cyan) – again never the same theme/colour as the previous 2 reels.

## Pre-made reels (made in advance)
Reels can be made days ahead. Each has its video in videos/, its caption in captions/<date>_<HHMM>.txt and a line in POSTED.md.
Buffer's free plan holds only 10 scheduled posts, so some pre-made reels are not in Buffer yet: the daily task then only
schedules the existing video + caption (no new video) when its day comes.

## Cinematic films (film/) — daily 18:00 reel from 23 Dec 2026
The user asked on 22 Dec 2026 for one movie-style reel a day in ENGLISH, with better storytelling, realistic characters and the
real NEURAVON Scan dashboard on the screens. Read film/FILM.md and film/EPISODES.md. For these, the rules above about Albanian
text, the fixed end card and "no faces" do not apply (the characters are invented, computer-made people).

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

## THE NEURAVON LOOK = videos/neuravon_reel_02_projektet.mp4 (user's chosen reference, 4 Dec 2026)
Every reel must look like reel_02: dark, night-time, cinematic footage with blue/violet/cyan light (screens, city lights,
holograms, servers) mixed with real-life shots; bold modern sans headlines (Inter Display) in white with a light-blue
second line; lots of dark space; the NEURAVON end card. Use ONLY the themes `midnight_aurora` or `graphite_chrome`
(alternate them). Do not use noir_gold / ivory_editorial / emerald_luxe anymore. Prefer night / dark / blue-toned clips;
avoid bright daylight footage unless it is the short real-life middle shot.

## Pre-made reels (made in advance)
Reels can be made days ahead. Each has its video in videos/, its caption in captions/<date>_<HHMM>.txt and a line in POSTED.md.
Buffer's free plan holds only 10 scheduled posts, so some pre-made reels are not in Buffer yet: the daily task then only
schedules the existing video + caption (no new video) when its day comes.

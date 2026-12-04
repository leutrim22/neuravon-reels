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

## Real footage (optional)
`engine/overlay.py` puts the NEURAVON typography + end card on top of real footage (Canva AI video, free stock footage)
and keeps the footage's music. See engine/2026-12-04_1200.py. Footage files live in `footage/`.

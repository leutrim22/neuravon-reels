# neuravon-reels
Daily Instagram Reels for @neuravonlabs (NEURAVON). Videos live in `videos/`, Buffer pulls them from
`https://raw.githubusercontent.com/leutrim22/neuravon-reels/<commit-sha>/videos/<file>.mp4`.

## Engine
`engine/lib.py` = shared look (black + emerald #10D68C, Inter Display, grid + particles, NEURAVON wordmark, @neuravonlabs, progress bar),
1080x1920, 30 fps, 14–18 s, silent AAC track. `engine/v1_agent.py` and `engine/v2_portfolio.py` are examples of a reel script:
`python3 script.py 2.5 9 15` saves preview frames, `python3 script.py` renders the MP4.

## Brand rules
- NEURAVON = AI engineering & digital products studio. Tagline: "Intelligence, engineered."
- Services: AI agents (support, sales, booking, WhatsApp/Instagram), 3D websites, automation, custom software.
- Projects: MailOK (website monitoring SaaS), FlyEsim (eSIM), LBauto24 (car marketplace), Orihost (hosting), GrowthX (agency site).
- All on-screen text and captions in Albanian. Caption: hook, 2–4 value lines, CTA to DM, ~10 hashtags.
- No real people's faces, no fake reviews/numbers/clients, no prices unless given.

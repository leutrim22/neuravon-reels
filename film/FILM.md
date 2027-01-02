# NEURAVON short films: how to make one

One film a day for @neuravonlabs, 18:00. 28 to 38 seconds, 1080x1920, 24 fps, English voice and subtitles.
The first one is `ep01.py` ("2:47 AM"). Copy it, don't start from zero.

## Story comes first
Our reels hold people for about 3 seconds on average. So:
1. **The first second is an event, not a mood.** A phone lights up, a door opens, a message arrives. Something is already wrong. No scenery, no logo, no "imagine".
2. **One person, one want, one problem.** Tell it in first person, present tense, as the character. Name the exact thing: a time, a message, an object.
3. **Make the viewer ask a question by second 3** and hold the answer until near the end.
4. **It gets worse before it gets better.** The middle beat raises the cost (it's my fault, it's live, someone already saw it).
5. **The turn is the product at work**, 5 to 8 seconds, shown on the real dashboard. Never a feature list.
6. **Payoff returns to the opening object** (the same phone, the same door), changed.
7. **Last line is a thought worth repeating**, under 9 words, not a slogan about us. Then logo and address.
Lines are short enough to say in one breath. If a line describes what the picture already shows, cut it.
Read the script aloud in your head: would a friend keep listening? If not, rewrite before rendering anything.

## Truth rules
- Stories are fiction about ordinary builders. Never present one as a real customer, never invent reviews, user numbers, prices or statistics.
- Only show what NEURAVON Scan does today: leaked keys, open tables and buckets, exposed files, headers, 5 chatbot checks, 9 agent checks, fix prompts, automatic scan after deploys (Pro). Email alerts are not live yet.
- Sample apps are called my-saas, booking-app or shop-bot. Mail addresses end in .example. Secrets are always masked.
- Screens are the real product (`ui/`, taken from the app with sample data). Don't redraw or restyle them.
- The character is invented. Don't model him on a real person. No blood, weapons or hooded-hacker clichés.

## The kit
- `human.py`: realistic person from the MakeHuman base mesh (CC0): pose by IK, cloth-simulated hoodie (`cloth_desk.npz` is the saved result for the desk pose), strand hair, brows, stubble, headphones. `person(seat, hands, look, lean, hood=colour, hair=colour, skin=colour, targets=[(name,weight)], beard=, phones_=, cache=name)`. A new pose needs a new `cache` name; the cloth then simulates once (about 3 min). Women: replace the two `male` targets in `load()` with the `female` ones.
- `room.py`: night/dawn room, cameras in `CAM`: phone, face, side (over the shoulder), hands, back, desk. `python3 room.py <out> <cam> <screen 0|1|2> <night|dawn> <w> <h> <samples> [light] [screen light]`
- `ext.py`: apartment building at night or morning. `setb.py`: materials, lights, cameras, box/lathe/tube/quad.
- `plates/`: finished 1152x2048 frames with depth and phone corners. Reuse at most half of a film's shots; make at least 2 new ones, with a new place, prop, outfit or light, so no two films look alike.
- `dep.py <name>`: full-size depth for a new camera (needed for the camera move).
- `ep01.py` (picture), `ep01_score.py` (music and sound), `ep01_voice.py` (narrator).

## Order of work
1. Story and shot list, then voice (gives the timing), then the edit points. 2. Previews at 360x640, 20 samples: look at every shot. 3. Final frames at 1152x2048, 28 to 44 samples, in the background, about 4 to 12 min each. 4. Score. 5. `python3 epNN.py s <seconds...>` draws `sheet.jpg`: check it. 6. Render in two halves, join, add sound at -14.5 LUFS.

## Lessons
- Focus on the eye nearest the camera (room.py does this for `face`). Skin goes pale and waxy under strong front light; keep it low and from one side.
- Camera moves: small. dx up to about .02 m, dz up to .15 m at 2 m distance, less up close. Use zoom for the rest. Bigger moves bend edges.
- Glow (`finish(..., bloom)`): .05 to .10 for bright shots, .25 for night. More looks cheap.
- Subtitles sit at y 1400 to 1590. Keep faces and screens' key numbers above that.
- Sound: something physical every few seconds (buzz, keys, footsteps, breath). Silence for half a second before the turn works better than louder music.

- Lessons from film 02 (24 Dec): screens tear at their edges when the depth move is used on a phone or laptop close up. For those shots keep dx, dy, dz at 0 and use `zoom` and `pan` only; keep the depth move for faces.
- Lay moving screens onto the plate with `lay()` in ep02.py: it uses a mask (`mm_*.npz`), so hands in front stay in front. One plate then serves every screen.
- Product screens need a crop where the whole card fits (scale about .9); text cut at the side looks like a mistake. Keep subtitles off cards and check that clocks and numbers are not cut by the frame.
- Lying down: the seated pose turned on its side is a natural sleeping pose. Eyes and smile come from the MakeHuman `expression/units/caucasian` targets.
- `person(..., hooded=False)` gives a crew-neck sweater, `specs=material` gives glasses.
- Scan repo build offline: Google Fonts is blocked, so copy the repo and load Geist with next/font/local. A single critical finding scores 65.
- Buffer upload from a scheduled run (24 Dec): `upload_client_file` was refused and uploads.buffer.com is blocked. What worked: push the video to this (public) repo first, then Buffer `upload_asset` with the raw.githubusercontent.com link.

- Lessons from film 03 (25 Dec): `person(..., female=True, updo=True, lips=colour, gold=material)` gives a woman with parted hair in a bun, lashes and hoops. Cache name `shop`; the shape targets that suit her are `SHAPE` in ep03_set.py. Aim her look at eye height: looking down reads sinister in a wide shot.
- People need to blink. `ep03_set.py <plate> sface lit proud_blink` (and `_blinkhalf`) renders only the eye area in about a minute; `blink()` in ep03.py cuts between real lid positions. Never cross-fade eyelids, it looks ghostly.
- Phone chats: frame the phone tight with its top edge fixed (`phoneshot`), messages in the upper half, empty dark glass under the subtitles. No input bar.
- One camera with two light states (lights on / off) gives a strong ending for one extra plate.
- Keep the clock on the phone and the date on the scan screens in the same order of events.

- Lessons from film 04 (26 Dec): `person(..., grip=(centre, up, normal), beanie=colour, cache='bus')` puts both hands round a phone, thumbs over the glass, with a knitted hat (it hides the hair, the weakest part of a face). Keep the phone within arm's reach (about .3 m from the body) or the hand ends up in front of it.
- `shot()` / `pshot()` in ep04.py lay a double-size screen on at output size, so phone close-ups stay sharp. Text typed on the phone plus a sound per key is a strong first second. Two subtitles sit on the empty glass there (`UPS`).
- `passing()` (street lamps sliding by) and `sway()` make a still bus plate feel like it is moving. Yellow cloth clips fast: use `face_grade`.
- A lit screen or advert that will be replaced: keep `refl` at .10 or it washes out.
- Shots with a railing close to the camera tear when dz is above .05; use zoom.
- Dark skin needs a warm fill (about 7 W) and a tiny light near the camera for the eyes.
- Timing on 2 cores: cloth 2.5 min once, 6 to 8 min per full frame, the whole film renders in under 10 min.

- Lessons from film 05 (27 Dec): hard orange light through real blinds (`SUN` in ep05_set.py, a narrow sun lamp behind slats) gives a film look for free. Painted sky outside must have `visible_shadow=False` or it blocks the light. On a flat desk the bars are about 20 cm apart: move the slats to choose what gets lit.
- `ui/h_scan_*` were taken with the clock of the story (17:52 bad, 17:58 clean). Change `created_at` in the mock and shoot again, so the date on the screen always fits. Real weights: critical 35, high 18, medium 8, low 3.
- Render an object without its moving part (clock without hands) and draw the part live on it (`hands_on`): sharp, cheap, any time of day.
- `asian-male-young` with the eye height targets at .55 and glasses is the most natural face so far. For a smile, look a little above the horizon; looking down with a smile reads sinister.
- Test the edit before the big frames are ready: put the small previews in a second folder under the final names (`mtest`).
- Aim the camera so that a phone or clock sits in the top 65% of the picture; the plate leaves no room to move it later.
- A plate without a saved depth file (`zz_*`) now loads as a flat picture (`load` in ep01.py): fine for `shot()` and zoom, no depth move.

- Lessons from film 06 (28 Dec): a finger press needs no video: render the full plate with the finger down, then only the hand area at three lifts (`ep06_set.py m_tap2 tap calm 1152 2048 28 12 .40,.20,1,.76`, about 80 s each) and step through them in `lifts()`. `person(..., point=((x,y,z), lift))` puts the right index finger on that point.
- If the hands move to a new place, delete the saved cloth and simulate again, or skin shows through the sleeve.
- The mother: `female=True, updo=True`, grey hair colour, the old-face targets in `SHAPE` of ep06_set.py and glasses. The most natural woman so far. In bright rooms keep the S-curve weak (.05) and face colour at 84% (`soft`), or skin turns orange.
- `studio()` in ep06.py draws two sheets of glass in a dark room with any page on them, live and in seconds: use it to explain anything that happens "behind" a page.
- A single medium finding scores 92 and is green: "looks fine" is a good line for the turn.
- The machine may replace x264 `-crf`/`-preset` with settings that give a 150 MB file. Export with `-b:v 9M -maxrate 13M -bufsize 18M` (about 44 MB); Buffer and GitHub stop at 100 MB.

- Lessons from film 07 (29 Dec): a moving shadow is the cheapest way to show a person doing something. `ep07_seq.py` renders 35 small masks (6 min in all) and `office()` in ep07.py uses them to light or darken one full plate; `off()` lets the shadow fall across the monitor too. A strong first second.
- `person(..., stand=True)` gives a standing man; keep the ground at `GZ` -.36 and all arm numbers of the bus pose stay right. Frame him above the hem of the sweater.
- The dashboard works on phones: `ui/d_*_phone.png` are real mobile pages (380 wide, 4x). `pscr()` scrolls them, `ph7()` lays them on f_phone. Much easier to read than the desktop page. For a monitor in a wide shot use the `_big` shots (720 wide window).
- Keep screen gain times later brightening under about 1.1, or the orange score turns yellow.
- Two colours of one light (red / green signal) change the mood of the same place. Green light on skin looks ill: use a pale green plus warm light on the face, and take out a quarter of the colour.
- A brow can stick out past the far side of a turned face: paint it out on the open and shut plates alike.
- Renders with a beanie, scarf-like hood and face light take 4 to 8 min each; 15 plates took about 65 min.

- Lessons from film 08 (30 Dec): a full grey beard and round glasses make the most natural face of all: `person(..., beard=True, beardlen=.030, hair=(.27,.25,.235))` (brows get darker by themselves). Old-man shape in `SHAPE` of ep08_set.py.
- `person(..., stand=2)` puts the feet under the hips and gives loose trousers. A far figure needs a real phone in the hands; a light there makes the fingers glow red.
- To fix one part of a finished plate, render only that part (7th argument, x0,y0,x1,y1 from the bottom left) and blend it in: 1 minute instead of 5.
- `mail8()` in ep08.py: white text on white that appears when a finger selects it. A hidden thing being uncovered is a strong first second. White screens need `ph8(..., paper=True)`: a soft fade to dark under the subtitles.
- `snow()` lets snow fall behind any window (mask from depth), `leds()` draws lamps that change colour on a plate: movement for no render time.
- Agent findings: `ui/finding_inn.mts` runs the scanner's own code and writes the exact titles, texts and score. Do it this way for every new screen (`npx tsx`), then `mock_inn.py` and `shoot_inn.py`.
- When joining picture and sound leave out `-shortest`: it cuts the last frames. All 11 plates took about 50 minutes.

- Lessons from film 09 (31 Dec): a picture that comes up in a tray of developer (`dev()` and `bath()` in ep09.py) is a first second that tells itself: any 880x1200 grey picture, darkest parts first, `DLY` decides what appears last. Ripples and light lines are drawn live, so one plate gives four shots.
- Render paper sheets blank and white, then multiply pictures onto them (`hang()`): one plate serves red light and white light, and hair in front stays in front (`ix_*` holds object numbers 20, 21, ...). Do not use dx on hanging sheets, their edges tear: use `pan` and zoom.
- One light colour for a whole room (red safelight, only .04 green and .014 blue) hides what is weak in a face and looks expensive. Switching to white light at the question is a turn without a cut.
- `person(..., female=True, curly=.052)` gives short curls (`curls()` in human.py): the best hair so far. `apron()` in ep09_set.py cuts an apron out of the simulated sweater; it follows the chest too closely, so the folds were smoothed on the plate afterwards.
- `grip=` does not work with the female body (hands cross in front of the phone). A phone lying on other people's papers needs no hands and tells more.
- Two people can share one picture (`couple()`): build one, move everything new with a matrix, build the other. Good for printed photos.
- Do not start plate names with a letter that `ui/` already uses (b c d e h i k p). The 12 plates took about 40 minutes.

- Lessons from film 10 (1 Jan): an object that greets you in the dark with its own voice (second TTS voice through a loudspeaker filter and hall echo, `guide()` in ep10_score.py) is an event and a question in one. Repeat that voice from all sides for the "it gets worse" beat.
- One big hall with four cameras (`museum()` in ep10_set.py) gives a whole film one world, and the kit looks best at this size: moon from a side window, a bright window behind the big object, warm screens in a blue room.
- Lamps that switch one by one: render the plate with all on and with all off, then one 288x512 picture per lamp (19 s each). `hall10()` turns these into shares of the light. No extra big plates.
- Torch: the same camera once dark and once lit by a lamp beside the camera; a soft moving circle mixes them (`torch()`).
- Draw the outline of a laid-on screen yourself (`scrq`), the index pass alone leaves a dashed edge. Shots with readable screens: dx and dz at 0, only zoom.
- `person(..., hairlen=.17)` gives cropped hair, with a beard of .008 and dark skin the most believable face so far. Keep the mouth target at .03.
- All 14 plates and 7 small ones took about 65 minutes; the film itself renders in under 10.

- Lessons from film 11 (2 Jan): a thing that really moves beats any camera move. `ep11_seq.py` writes one position per film frame, `ep11_set.py ... seq=roll.json` renders only the small piece round the egg (about 10 s each, with motion blur) and `egg11()` lays it on the still plate. 84 frames took 16 minutes. Start the sequence so that the thing is in the picture in the first tenth of a second.
- The same camera twice, once with nobody there and once with a hand, tells the whole idea without a word.
- Many copies of one thing (`stack()`, trays share one mesh) cost almost no render time and make a picture people stop at.
- Numbers must explain themselves: "40 eggs" typed, "40 boxes" ordered. Say the mistake in the words on the screen.
- Oven or fire windows burn out to white in the render: `fire()` in ep11_fix.py gives them their orange back on the plate. In the same file: calm the folds of an apron.
- Saved cloth fits only the body it was made with (all `macrodetails` and `lean` the same), or skin shows through. A new body needs a new `cache` name (2.5 min).
- Grade: these plates need `lift()` near 1.0; 1.2 makes skin and wool look burnt.
- Findings from code: `ui/finding_eggs.mts` runs the scanner's own code review on a small sample agent, before and after the fix.
- A phone shot longer than about 4 seconds needs a cut to the face.
- All 16 plates and 84 egg pieces took about 70 minutes, the film itself renders in 2.

## Plates in the library
v_phone (night, phone on desk), v_phoned (same, dawn), v_face (three-quarter face, warm lamp behind), v_back (wide from behind, night), v_dawn (same, sunrise), v_side1 (over the shoulder, score 4, red), v_side2 (same, score 100, lime), v_hands (typing).
Film 02, grey morning: w_phone (phone on a stand, clock 7:00), w_phonew (same, warm), w_bed1 / w_bed2 / w_bed3 (man in bed: eyes closed / open / smiling asleep, warm), w_side (hands on a laptop, kitchen), w_kface (face with glasses, kitchen). Built by `ep02_set.py`.
Film 03, shoe shop at closing time, wet street outside: s_phone (phone on a brass stand, lamps on), s_phoned (same, lights off), s_wide (shopkeeper behind the counter, wall of shoes), s_face / s_cold (her face proud / worried, with ...b shut and ...h half-shut eyes), s_side (her hands on the laptop). Built by `ep03_set.py`. Chatbot scan screens: `ui/b_scan_*`, made with `ui/mock_bot.py` and `ui/shoot_bot.py`.
Film 04, night bus in the rain: n_phone (phone in two hands, any screen), n_wide (student in a yellow hoodie and beanie, empty bus), n_cold / n_grin (his face worried / smiling, with ...b shut and ...h half-shut eyes), n_stop (over his shoulder, lit advert at a bus shelter; `lay` any 1200x1800 picture on it). Built by `ep04_set.py`. Exposed-file scan screens: `ui/e_scan_*`, made with `ui/mock_env.py` and `ui/shoot_env.py`.
Film 05, small office at dusk: o_phone (phone flat on a desk, orange light), o_wide (freelancer in a cream sweater, wall clock, blinds), o_clock (wall clock without hands), o_side (his hands on the laptop), o_cold / o_smile (his face worried / smiling, with ...b shut and ...h half-shut eyes). Built by `ep05_set.py`. Hand-over scan screens (39 to 100): `ui/h_scan_*`, made with `ui/mock_six.py` and `ui/shoot_six.py`.
Film 06, sunny kitchen: m_tap (hand on a tablet, any 1120x1602 page; m_tap1 to m_tap3 with the finger higher), m_tab (same tablet, no hand), m_wide (mother in a yellow sweater at the table), m_sad / m_smile (her face, with ...b shut and ...h half-shut eyes), ph_a to ph_c (photos on her wall). Built by `ep06_set.py`. Clickjacking scan screens (92 to 100): `ui/c_scan_*`, made with `ui/mock_frame.py` and `ui/shoot_frame.py`.
Film 07: f_lit / f_dark / f_door (office desk with a monitor: lights on, off, corridor light; `f_off` is the live mix, any 1728x1080 page), shadow7_raw.npz (his moving shadow), f_red / f_grn (pedestrian signal close up), f_wide / f_stay / f_gone (bearded man in an olive hoodie and ochre beanie at a crossing: red light, green light, gone), f_cold / f_smile (his face, with ...b shut and ...h half-shut eyes), f_phone (phone in two hands on the street). Built by `ep07_set.py`. Scan-after-deploy screens (47 to 100): `ui/d_*`, made with `ui/mock_friday.py` and `ui/shoot_friday.py`.
Film 08, guesthouse in the snow: g_phone (phone in two hands over a lamp-lit counter), g_wide / g_dawn (keeper in a red jumper at the reception: before sunrise, sunrise), g_cold / g_smile (his face, with ...b shut and ...h half-shut eyes), g_hall / g_man (corridor with four number locks: empty, him at the far end). Built by `ep08_set.py`. Hidden-instruction scan screens for phones (39 to 100): `ui/i_*_phone.png`.
Film 09, darkroom: r_tray (developer tray from above, two hands, blank paper), r_line (three sheets on a line), r_wide / r_widew (photographer with curls and apron, sheets behind her: red light, white light), r_cold / r_smile (her face in red light, with ...b shut and ...h half-shut eyes), r_phone (phone lying on four sheets of paper), r_couple (bride and groom, for prints). Built by `ep09_set.py`. Open-bucket scan screens for phones (82 to 100): `ui/p_*_phone.png`, made with `ui/mock_photo.py` and `ui/shoot_photo.py`.
Film 10, museum with a T. rex: a_k0 / a_k1 / a_kd (talking guide on a stand with the skull above it: dark, lit, morning; any 1160x1360 page), a_h0 / a_h1 and a_only0 to a_only6 (hall from behind the guard, seven guides), a_t0 / a_t1 (skeleton from the side: moon, torch), a_cold / a_smile (the guard's face, with ...b shut and ...h half-shut eyes), a_phone (phone in two hands). `*.scr.json` holds the corners of every guide. Built by `ep10_set.py`. Bill-abuse scan screens for phones (84 to 100): `ui/q_*_phone.png`, made with `ui/mock_museum.py` and `ui/shoot_museum.py`.
Film 11, bakery at four in the morning: y_roll / y_hand (empty counter with egg trays, the same with her hand; ye_r, ye_s: the rolling egg, frame by frame), y_floor (broken egg on tiles), y_wide (baker between towers of eggs), y_cold / y_smile (her face, with ...b shut and ...h half-shut eyes), y_phone / y_phoned (phone leaning on egg trays: night, morning), y_man / y_gone (bread table and glass door: a customer outside, nobody). Built by `ep11_set.py`. Missing-approval scan screens for phones (65 to 100): `ui/j_*_phone.png`, made with `ui/mock_eggs.py` and `ui/shoot_eggs.py`.
`phone([(time, mine?, text)...], clock, t)` draws the live chat; `glass(plate, picture, brightness)` lays any 760x1644 picture onto the phone.
Fresh product screens: build the neuravon-scan repo with NEXT_PUBLIC_SUPABASE_URL=http://127.0.0.1:5999, run `ui/mock_supabase.py` beside it and `ui/shoot.py`.
Long renders: start them with `setsid nohup ... &` and poll in calls under 10 minutes. Never run two renders at once.

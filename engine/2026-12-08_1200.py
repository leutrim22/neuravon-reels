import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Pixabay [30870, 270323, 255761] via footage.py (pad A) – FlyEsim – eSIM for travellers
from overlay import compose
CUES = [(0.3, 4.4, [('Udhëton jashtë?', 100, 'Black', 'fg'), ('Pa internet në aeroport?', 56, 'Medium', 'accent')]), (4.8, 9.4, [('FlyEsim.', 124, 'Black', 'fg'), ('eSIM direkt në telefon.', 58, 'Medium', 'accent')]), (9.8, 12.6, [('Internet', 110, 'Black', 'fg'), ('sapo zbret.', 80, 'Black', 'accent')]), (12.9, 15.0, [('Udhëto', 116, 'Black', 'fg'), ('i lidhur.', 116, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-08_1200.mp4", CUES, "Na shkruaj në DM", "neuravon_2026-12-08_1200")

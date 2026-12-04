import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Pixabay [3188, 14900, 131161] via footage.py (pad B) – Orihost – fast, secure hosting
from overlay import compose
CUES = [(0.3, 4.4, [('Website i ngadaltë?', 92, 'Black', 'fg'), ('Klientët nuk presin.', 58, 'Medium', 'accent')]), (4.8, 9.4, [('Orihost.', 124, 'Black', 'fg'), ('Hosting i shpejtë & i sigurt.', 54, 'Medium', 'accent')]), (9.8, 12.6, [('Gjithmonë online.', 92, 'Black', 'fg'), ('Gjithmonë i shpejtë.', 62, 'Medium', 'accent')]), (12.9, 15.0, [('Website-i yt', 104, 'Black', 'fg'), ('meriton më shumë.', 80, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-10_1200.mp4", CUES, "Na shkruaj në DM", "neuravon_2026-12-10_1200")

import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Pixabay [24449, 4733, 168485] via footage.py (pad C) – From sketch to live product
from overlay import compose
CUES = [(0.3, 4.4, [('Gjithçka nis', 108, 'Black', 'fg'), ('me një skicë.', 80, 'Black', 'accent')]), (4.8, 9.4, [('Pastaj vjen kodi.', 92, 'Black', 'fg'), ('Dizajn. AI. Automatizim.', 56, 'Medium', 'accent')]), (9.8, 12.6, [('Dhe ideja jote', 96, 'Black', 'fg'), ('bëhet produkt live.', 66, 'Medium', 'accent')]), (12.9, 15.0, [('Nga ideja', 112, 'Black', 'fg'), ('te lansimi.', 112, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-10_1800.mp4", CUES, "Fillo projektin — DM", "neuravon_2026-12-10_1800")

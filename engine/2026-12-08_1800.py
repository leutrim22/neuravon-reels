import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Pixabay [21118, 311619, 106722] via footage.py (pad B) – LBauto24 – car marketplace for the Balkans
from overlay import compose
CUES = [(0.3, 4.4, [('Kërkon makinë?', 104, 'Black', 'fg'), ('Apo do ta shesësh?', 60, 'Medium', 'accent')]), (4.8, 9.4, [('LBauto24', 124, 'Black', 'fg'), ('Tregu i makinave për Ballkanin.', 50, 'Medium', 'accent')]), (9.8, 12.6, [('Kërko. Krahaso.', 96, 'Black', 'fg'), ('Gjej.', 110, 'Black', 'accent')]), (12.9, 15.0, [('Ndërtuar nga', 84, 'Black', 'fg'), ('NEURAVON.', 110, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-08_1800.mp4", CUES, "Na shkruaj në DM", "neuravon_2026-12-08_1800")

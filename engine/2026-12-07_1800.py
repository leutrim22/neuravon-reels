import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Pixabay [1046, 120525, 43559] via footage.py (pad C) – AI tip: 3 jobs AI does for your business today
from overlay import compose
CUES = [(0.3, 4.4, [('3 punë që AI', 104, 'Black', 'fg'), ('i bën për ty sot:', 62, 'Medium', 'accent')]), (4.8, 9.4, [('1. U përgjigjet klientëve.', 62, 'Black', 'fg'), ('2. Shkruan postimet.', 62, 'Black', 'accent')]), (9.8, 12.6, [('3. Analizon shitjet.', 72, 'Black', 'fg'), ('Ti vendos, AI punon.', 56, 'Medium', 'accent')]), (12.9, 15.0, [('Fillo me AI', 106, 'Black', 'fg'), ('që sot.', 106, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-07_1800.mp4", CUES, "Shkruaj «AI» në DM", "neuravon_2026-12-07_1800")

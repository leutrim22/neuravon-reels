import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Pixabay [10822, 159052, 130213] via footage.py (pad B) – 3D websites that stand out
from overlay import compose
CUES = [(0.3, 4.4, [('Website i zakonshëm?', 82, 'Black', 'fg'), ('Klientët kalojnë tutje.', 56, 'Medium', 'accent')]), (4.8, 9.4, [('Website 3D.', 118, 'Black', 'fg'), ('Që të mban sytë mbi ekran.', 52, 'Medium', 'accent')]), (9.8, 12.6, [('Përvojë', 110, 'Black', 'fg'), ('që mbahet mend.', 70, 'Medium', 'accent')]), (12.9, 15.0, [('Bëje biznesin', 90, 'Black', 'fg'), ('të paharrueshëm.', 80, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-07_1200.mp4", CUES, "Shkruaj «3D» në DM", "neuravon_2026-12-07_1200")

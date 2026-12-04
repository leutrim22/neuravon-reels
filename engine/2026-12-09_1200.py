import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Pixabay [205002, 258439, 205006] via footage.py (pad C) – AI reservations for restaurants
from overlay import compose
CUES = [(0.3, 4.4, [('Restoranti plot.', 100, 'Black', 'fg'), ('Telefoni nuk ndalon.', 58, 'Medium', 'accent')]), (4.8, 9.4, [('Agjenti AI', 112, 'Black', 'fg'), ('merr rezervimet 24/7.', 60, 'Medium', 'accent')]), (9.8, 12.6, [('Tavolina gati.', 100, 'Black', 'fg'), ('Pa asnjë telefonatë.', 58, 'Medium', 'accent')]), (12.9, 15.0, [('Ti fokusohu', 100, 'Black', 'fg'), ('te klientët.', 100, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-09_1200.mp4", CUES, "Shkruaj «AI» në DM", "neuravon_2026-12-09_1200")

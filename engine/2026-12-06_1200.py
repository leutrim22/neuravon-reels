import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Pixabay [58444, 30038, 42408] via footage.py (pad C) – AI booking agent for salons/barbers
from overlay import compose
CUES = [(0.3, 4.4, [('Gërshërët në dorë.', 90, 'Black', 'fg'), ('Telefoni bie pa pushim.', 56, 'Medium', 'accent')]), (4.8, 9.4, [('Agjenti AI përgjigjet.', 78, 'Black', 'fg'), ('Rezervon terminin vetë.', 56, 'Medium', 'accent')]), (9.8, 12.6, [('Ti vazhdon punën.', 86, 'Black', 'fg'), ('Klienti merr konfirmimin.', 54, 'Medium', 'accent')]), (12.9, 15.0, [('Asnjë klient', 100, 'Black', 'fg'), ('i humbur.', 100, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-06_1200.mp4", CUES, "Shkruaj «AI» në DM", "neuravon_2026-12-06_1200")

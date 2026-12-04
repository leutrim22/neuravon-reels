import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Pixabay 141482 (real hands typing + espresso) + 380334 (server room) + 334173 (robot + human hand) via footage.py (pad B)
from overlay import compose
CUES = [
    (0.3, 4.6, [("Ende i bën me dorë?", 84, "Black", "fg"), ("Mesazhet. Rezervimet. Faturat.", 50, "Medium", "fg")]),
    (5.0, 9.6, [("Automatizimi", 104, "Black", "accent"), ("i bën vetë, çdo ditë.", 60, "Medium", "fg")]),
    (10.0, 12.6, [("Ti fiton orë.", 104, "Black", "fg"), ("Biznesi punon edhe natën.", 54, "Medium", "accent")]),
    (12.9, 15.0, [("Puno më pak.", 96, "Black", "fg"), ("Rrit më shumë.", 96, "Black", "accent")]),
]
compose("../footage/pixabay_2026-12-04_1800.mp4", CUES, "Shkruaj «AUTO» në DM", "neuravon_2026-12-04_1800")

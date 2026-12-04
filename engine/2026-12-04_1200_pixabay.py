import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Pixabay 204326 + 387303 + 369549 via footage.py (pad A)
from overlay import compose
CUES = [
    (0.3, 4.0, [("Çdo ditë,", 110, "Black", "fg"), ("klientët kërkojnë online.", 56, "Medium", "accent")]),
    (4.4, 8.3, [("Kërkojnë biznesin tënd.", 72, "Black", "fg"), ("Në Google. Në Instagram.", 54, "Medium", "muted")]),
    (8.8, 11.9, [("A të gjejnë?", 112, "Black", "fg"), ("Apo gjejnë konkurrencën?", 56, "Medium", "accent")]),
    (12.2, 15.0, [("Website që", 100, "Black", "fg"), ("sjell klientë.", 100, "Black", "accent")]),
]
compose("../footage/pixabay_2026-12-04_1200.mp4", CUES, "Shkruaj «WEB» në DM", "neuravon_2026-12-04_1200")

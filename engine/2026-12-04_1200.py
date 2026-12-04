import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
# Footage: Canva AI night café + Pixabay 277096 (robot hand + cloud UI) spliced in 7.6–11.6 s (footage.splice)
from overlay import compose
CUES = [
    (0.3, 3.0, [("Ora 02:47.", 120, "Black", "fg"), ("Biznesi yt është mbyllur.", 52, "Medium", "muted")]),
    (3.2, 7.8, [("Një klient të shkruan.", 78, "Black", "fg"), ("Agjenti AI i përgjigjet.", 56, "Medium", "accent")]),
    (8.2, 11.8, [("Termini u rezervua.", 80, "Black", "fg"), ("Pa ty. Pa pritje.", 56, "Medium", "accent")]),
    (12.2, 15.0, [("Biznesi yt", 100, "Black", "fg"), ("nuk fle kurrë.", 100, "Black", "accent")]),
]
compose("../footage/canva+tech_2026-12-05_1200.mp4", CUES, "Shkruaj «AI» në DM", "neuravon_reel_01_agjent_ai")

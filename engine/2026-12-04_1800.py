import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Canva AI night studio + Pixabay 176794 (AI brain circuits) spliced in 7.8–11.8 s (footage.splice)
from overlay import compose
CUES = [
    (0.3, 3.0, [("Ke një ide?", 120, "Black", "fg"), ("Ne e kthejmë në produkt real.", 52, "Medium", "accent")]),
    (3.2, 7.8, [("MailOK · FlyEsim", 72, "Black", "fg"), ("LBauto24 · Orihost · GrowthX", 50, "Medium", "muted")]),
    (8.2, 11.8, [("Agjentë AI.", 84, "Black", "fg"), ("Website 3D. Automatizim.", 56, "Medium", "accent")]),
    (12.2, 15.0, [("Ideja jote", 100, "Black", "fg"), ("mund të jetë e radhës.", 64, "Medium", "accent")]),
]
compose("../footage/canva+tech_2026-12-05_1800.mp4", CUES, "Na shkruaj në DM", "neuravon_reel_02_projektet")

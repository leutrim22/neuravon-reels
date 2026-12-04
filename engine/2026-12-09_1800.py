import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Pixabay [212404, 352566, 216724] via footage.py (pad A) – NEURAVON vision – who we are
from overlay import compose
CUES = [(0.3, 4.4, [('Ne nuk bëjmë', 100, 'Black', 'fg'), ('vetëm website.', 100, 'Black', 'accent')]), (4.8, 9.4, [('Ndërtojmë', 110, 'Black', 'fg'), ('inteligjencë.', 110, 'Black', 'accent')]), (9.8, 12.6, [('AI · Web · Automatizim', 68, 'Black', 'fg'), ('Për bizneset e Ballkanit.', 56, 'Medium', 'accent')]), (12.9, 15.0, [('Intelligence,', 104, 'Black', 'fg'), ('engineered.', 104, 'Black', 'accent')])]
compose("../footage/pixabay_2026-12-09_1800.mp4", CUES, "Na shkruaj në DM", "neuravon_2026-12-09_1800")

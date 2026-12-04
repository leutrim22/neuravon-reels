import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
# Footage: Pixabay [19627, 118838, 9490] via footage.py (pad A) – MailOK – website down alert
from overlay import compose
CUES = [(0.3, 4.4, [('Ora 03:00.', 116, 'Black', 'fg'), ('Website-i yt sapo ra.', 58, 'Medium', 'accent')]), (4.8, 9.4, [('MailOK e kap', 96, 'Black', 'fg'), ('në moment.', 96, 'Black', 'accent')]), (9.8, 12.6, [('Të njofton', 96, 'Black', 'fg'), ('para klientëve.', 64, 'Medium', 'accent')]), (12.9, 15.0, [('MailOK.', 120, 'Black', 'fg'), ('Monitorim 24/7.', 64, 'Medium', 'accent')])]
compose("../footage/pixabay_2026-12-06_1800.mp4", CUES, "Na shkruaj në DM", "neuravon_2026-12-06_1800")

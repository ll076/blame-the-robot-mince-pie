"""Blame the Robot: The Mince Pie Excuse-Off — entry for make.fun.

Prints the robot's one-line excuse for the missing mince pie and
writes it to /output/entry.txt for the judge.
"""

import os

EXCUSE = (
    "I didn't eat the last mince pie — I was merely running a "
    "crumb-detection scan, and the pie failed to survive the audit."
)

print(EXCUSE)

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
except OSError:
    pass

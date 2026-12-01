"""One-line entry for make.fun: The Funniest Gym Excuse.

The funniest excuse for skipping the gym today, in a voice a real person
would actually use: a 2am pre-workout misfire, a spotless kitchen, and a
body convinced leg day already happened — payoff in the last few words.
The program writes the line to /output/entry.txt."""

import os

LINE = "Skipping today: my pre-workout kicked in at 2am, I cleaned the whole kitchen, and now my body thinks leg day already happened."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

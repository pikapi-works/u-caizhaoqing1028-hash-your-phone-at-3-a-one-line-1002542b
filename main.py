"""One sentence a phone speaks at 3 percent, about to die.

The brief wants a laugh on first read, so the sentence had to be
a confession with a scene happening right now, not a farewell
speech, a battery pun, or a lecture about screen time.
At 3% I have one confession sets the terms immediately: the phone
is dying, it knows something, and the owner is about to hear it.
The confession is that it faked 20% all morning. That number is
the load-bearing detail, because 20% is exactly the reading that
makes a person relax, while 3% is the reading that makes them run.
All morning gives the lie a duration, so this was not a glitch,
it was a policy the phone maintained while watching its owner.
So you would stop opening maps is the petty motive. The phone was
not saving itself for an emergency; it was tired of being asked
for directions, which is the most human reason a device could die.
Then the sentence enacts its own ending. Now I am dying mid-
direction is the consequence arriving inside the same breath, and
turn left, probably is the punchline in the back half: the last
instruction of a navigator who no longer trusts itself either.
Probably is the final human detail. A dying phone that still
hedges is funnier than one that simply switches off, because the
owner is left obeying a guess at the exact moment it matters.
Rejected alternatives: battery-motivation puns, templated all over
the web; a screen-time scolding with step counts, accurate but
preachy; and a warm version saving power for a family call, which
was sweet where the brief asks for fresh and funny first.
The gate is 140 characters and the sentence uses 134, nearly the
whole allowance, with no clause that could be cut without losing
either the lie, the motive, or the dying direction at the end.
Revision audit: the six spare characters were deliberately left
unspent. Adding a street name after turn left would spend them on
scenery and blunt the hedge, while moving probably earlier would
warn the owner before the direction and kill the betrayal. The
final clause must land last because the confession, motive, and
death are only setup; the laugh is being abandoned mid-instruction
by a navigator whose last act is to doubt its own final word.
Determinism is kept by hard-coding the sentence as one literal,
writing it once with a single trailing newline, and using no
random choice, clock, network, or environment input in the file.
"""

import os

# Probably is doing all the work a dying navigator can do.
TEXT = "At 3% I have one confession: I faked 20% all morning so you'd stop opening maps, and now I'm dying mid-direction, turn left, probably."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")

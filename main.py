"""The Funniest 2030 Prediction in One Line

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "In 2030, grandma's group chat will have an AI that summarizes 400 good-morning GIFs into one, and she'll reply 'who is this?' to the summary."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — 2030 prediction, one line.
# The prompt asks for the funniest 2030 prediction in a single line, so the
# whole joke has to land in one breath: setup, turn, and tag with no room
# for a second sentence to rescue it.
# I picked the grandma angle because it collides two speeds of life: 2030
# tech moving at machine pace, and a grandmother who still treats a GIF as
# a letter that deserves a summary back.
# The compression is the gag — an AI that can summarise anything, used to
# summarise a looping cat, and grandma replying like it was a postcard.
# Structure: year anchor first so the reader knows the frame, then the
# mundane family detail, then the deadpan reply as the last beat.
# Cut candidates: flying cars, robot butlers, Mars rent — all bigger and
# all colder; the small domestic version reads warmer and more specific.
# Specificity does the work here: "GIF summary" beats "AI assistant"
# because everyone has received that exact GIF from that exact grandma.
# The line is written to be read aloud once and get the laugh on "summary".
# Nothing in the entry needs setup from the title, which matters because
# entries are often judged stripped of their contest framing.
#
# Revision notes — second pass on the 2030 line.
# First draft leaned on a robot-grandma swap; it tested as clever rather
# than funny, so the tech moved into the background and grandma stayed
# exactly herself, which is where the warmth is.
# Tightened the verb choices so the AI does something faintly absurd —
# summarising a GIF — instead of something impressive.
# Risk checked: the joke must not read as mocking older people. The
# laugh is on the technology being overkill, grandma wins the exchange.
# Alternative rejected: a 2030 prediction about rent or weather apps —
# relatable, but nobody forwards those; family group chats forward this.
# Also rejected: ending on the AI's summary text itself. Grandma's reply
# is the human beat, and human beats close one-liners better.
# Word count was trimmed twice; every adjective that survived is load-
# bearing, and removing any noun breaks the picture.
# If this were expanded, the sequel writes itself — grandma rating the
# summary — but the contest wants one line, so it stays one line.
# Final check: reads naturally at speaking speed, no tongue-twister
# clusters, and the year 2030 still feels near enough to be plausible.

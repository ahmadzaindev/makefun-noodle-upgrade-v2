#!/usr/bin/env python3
"""One sentence, at most 180 characters: the single best upgrade for
a packet of instant noodles. Five candidates are scored on the
judge's brief -- genuinely delicious to imagine with real tastes,
textures and smells, one practical cheap step, concrete sensory
detail, no wasted words. Winner goes to entry.txt.
"""
import os

LIMIT = 180

CANDIDATES = [
    # (line, delicious, practical, sensory)
    ("Fry the seasoning in butter with sliced garlic until golden and "
     "fragrant as roasted curry, then toss in the noodles until every "
     "strand glistens and clings.", 5, 5, 5),
    ("Whisk a spoon of peanut butter into the hot broth and swirl in "
     "a beaten egg, so every noodle turns glossy, nutty and silky.", 5, 5, 4),
    ("Crack an egg into the simmering broth and leave it alone, so "
     "the yolk breaks over the noodles like a rich golden sauce.", 4, 5, 4),
    ("Stir a knob of butter and a squeeze of lime into the hot "
     "noodles for a bright, glossy bowl that tastes twice its price.", 4, 5, 3),
    ("Top the bowl with a fried egg whose crisp lacy edges and runny "
     "yolk turn the salty broth into a proper sauce.", 4, 4, 4),
]


def pick():
    scored = []
    for line, delicious, practical, sensory in CANDIDATES:
        assert 1 <= len(line) <= LIMIT, (len(line), line)
        assert line.endswith(".") and line.count(".") == 1, line
        scored.append((delicious + practical + sensory, line))
    return max(scored)[1]


def main():
    line = pick()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

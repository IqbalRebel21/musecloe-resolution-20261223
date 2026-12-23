#!/usr/bin/env python3
"""One funny line: the New Year's resolution already broken, and how.

Method (from makefun-learn/tulisan-lucu.md): kill the first three obvious
ideas (gym on Jan 1, diet cake, save-money planner), then generate a pool
across different mechanisms and rank it pairwise on the judge's own order:
on-subject first, then instant laugh, punchiness, relatability, originality.
Every candidate names a specific resolution and breaks it fast, with a
concrete time/date or number, as a self-own landing on its funniest word.
"""

import os

# (line, instant, punch, relate, original)  -- each scored 1..5
POOL = [
    ("I resolved to stop buying books I never finish; at 12:18 a.m. on Jan 1, "
     "I bought a second copy of a book about minimalism.", 5, 5, 4, 5),
    ("My resolution was to journal daily; my Jan 1 entry, 'Too tired to "
     "journal,' was written on Jan 3.", 4, 5, 5, 4),
    ("My resolution was inbox zero; on Jan 1 I marked 3,412 unread emails "
     "as read and called it healing.", 5, 4, 5, 4),
    ("I resolved to stop procrastinating, then spent Jan 1 color-coding a "
     "plan that starts tomorrow.", 4, 5, 5, 3),
    ("My resolution was to cook at home; on Jan 1 I ordered delivery to "
     "celebrate buying groceries.", 5, 4, 5, 2),
    ("I resolved to be more decisive, then spent 40 minutes on Jan 1 "
     "choosing a font for my resolutions.", 4, 4, 4, 5),
    ("My resolution was to floss daily; by Jan 2 I was already lying to a "
     "dentist I hadn't booked.", 4, 5, 4, 4),
    ("I resolved to stop snoozing, so on Jan 1 I set nine alarms and "
     "negotiated with all nine.", 4, 4, 5, 3),
    ("My resolution was to read more, so on Jan 1 I read every review of a "
     "book instead of the book.", 4, 4, 4, 3),
    ("I resolved to meditate daily, then spent Jan 1's ten minutes wondering "
     "if I was meditating correctly yet.", 3, 4, 4, 5),
    ("My resolution was to wake at 5 a.m.; I nailed it on Jan 1, then "
     "celebrated by sleeping until noon.", 4, 4, 5, 2),
    ("I resolved to stop doomscrolling, then read 214 comments about how to "
     "stop doomscrolling.", 4, 3, 5, 3),
    ("My resolution was to be present at dinner, so on Jan 1 I photographed "
     "my meal, posted it, and ate it cold.", 4, 4, 4, 3),
    ("I resolved to drink more water; on Jan 1 I counted the ice in my soda "
     "as a start.", 4, 3, 5, 2),
    ("My resolution was no phone in bed; at 12:04 a.m. on Jan 1, I Googled "
     "whether that counted as bedtime.", 3, 4, 5, 3),
    ("I resolved to swear less, then stubbed my toe on my brand-new yoga "
     "mat at 12:07 a.m.", 4, 3, 4, 4),
]

WEIGHTS = (4, 3, 2, 2)  # judge order: instant laugh first, then the rest


def weighted(scores):
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def validate(line):
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 160, f"length {len(line)} outside 1..160"
    line.encode("utf-8")  # gate is UTF-8 text
    return line


def pick_winner(pool):
    """Round-robin pairwise: weighted score decides, shorter line breaks ties
    (the judge's own tie-break favours the smaller text)."""
    wins = [0.0] * len(pool)
    for i, (line_a, *scores_a) in enumerate(pool):
        validate(line_a)
        for j, (line_b, *scores_b) in enumerate(pool):
            if i >= j:
                continue
            a, b = weighted(scores_a), weighted(scores_b)
            if a == b:
                a += 0.1 if len(line_a) < len(line_b) else 0.0
                b += 0.1 if len(line_b) < len(line_a) else 0.0
            if a > b:
                wins[i] += 1
            elif b > a:
                wins[j] += 1
            else:
                wins[i] += 0.5
                wins[j] += 0.5
    best = max(range(len(pool)), key=lambda k: (wins[k], -len(pool[k][0])))
    return validate(pool[best][0])


def main():
    line = pick_winner(POOL)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"{line}\n({len(line)} chars -> {path})")


if __name__ == "__main__":
    main()

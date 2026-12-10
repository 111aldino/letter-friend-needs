"""Write the letter to /output/entry.txt.

One short, warm letter to a friend after their first crypto mistake:
one honest lesson, real encouragement, 1-700 characters, UTF-8.
"""

LETTER = (
    "Hey, I know that feeling \u2014 I sat staring at my screen after my first big mistake, "
    "convinced I'd never get it right. The one thing that actually helped: I wrote down "
    "exactly what happened, in three lines, while it still stung. What I did, why I did it, "
    "what I'd do instead. That note is still the best teacher I've had. The loss is real, "
    "but so is what you learned. Keep the note, forgive yourself, and next time you'll hear "
    "your own voice before you click."
)


def main():
    assert 1 <= len(LETTER) <= 700, f"letter length {len(LETTER)} outside 1-700"
    assert LETTER.strip(), "letter must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()

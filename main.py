# One Line, One Excuse: one sentence, a game studio's excuse for delaying its biggest game again, for the make.fun competition.
# The excuse avoids the stock polish/bug reasons: the problem is that the testers actually finished the game.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "We are delaying the game again because our testers finished it, and a finished game is the one thing we never planned for."
LIMIT = 200


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()

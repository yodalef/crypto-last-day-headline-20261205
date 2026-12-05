# The Headline From Crypto's Last Day: a newspaper headline for crypto's last day, for the make.fun competition.
# All-caps headline style, with the dog refusing comment as the punchline.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "CRYPTO DIES AT 42,000: HOLDERS BLAME QUANTUM, DOG REFUSES COMMENT."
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

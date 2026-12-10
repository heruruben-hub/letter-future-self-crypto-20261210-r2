"""Write a short letter to my future self about one crypto lesson."""

import os

LIMIT = 500

PARAGRAPHS = [
    "Dear future me,",
    (
        "Remember the night I photographed my seed phrase \"just for a minute\" "
        "and watched my phone quietly sync it to the cloud. Nothing was stolen, "
        "but I lay awake feeling how thin my cleverness was, then moved the "
        "coins to a new wallet before breakfast. Crypto taught me: convenience "
        "is a door you leave open."
    ),
    (
        "Now I write it on paper, check every address twice, and let slow feel "
        "safe. Keep doing that, even when you are in a hurry."
    ),
    "Love, me",
]


def build_entry(paragraphs):
    """Join the letter's paragraphs and enforce the contest gate."""
    text = "\n\n".join(p.strip() for p in paragraphs if p.strip())
    if not text:
        raise ValueError("entry is empty")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} characters, limit is {LIMIT}")
    return text


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    return path


def main():
    text = build_entry(PARAGRAPHS)
    path = write_entry(text)
    print(f"Wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()

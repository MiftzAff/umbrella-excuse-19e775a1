import os

SENTENCE = (
    "A hundred drizzles were in my job description; a sideways gust at 8:58 "
    "while you sprinted through puddles in dress shoes to a meeting you'd "
    "already missed was not, so I resigned inside out."
)


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

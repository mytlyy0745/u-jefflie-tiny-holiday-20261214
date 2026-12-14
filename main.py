"""Name a Tiny Holiday for Today — judged-artifact entry.

Writes the holiday text to /output/entry.txt, falling back to
./entry.txt when /output is not available.
"""

TEXT = (
    "Sock Amnesty Day — Pair your loneliest sock with its brightest "
    "oddball, wed them at breakfast, wear both proudly, and pardon the washer."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    print(TEXT)
    print(f"Characters: {len(TEXT)}")


if __name__ == "__main__":
    main()

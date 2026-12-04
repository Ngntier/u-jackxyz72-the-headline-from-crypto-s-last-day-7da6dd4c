"""Entry for make.fun bounty: The Headline From Crypto's Last Day.

Writes the newspaper headline from crypto's last day to entry.txt.
One line, stdlib only, deterministic.
"""

import os


# Obituary-style headline: crypto's death notice, filed the day the
# NSA post-quantum break crashed Bitcoin to its 28-month low.
# Present-tense "DIES" is the newspaper voice; "survived by" is the
# obituary's own formula, twisted onto Bitcoin's 21-million cap.
HEADLINE = "BITCOIN, 17, DIES OF QUANTUM COMPUTING; SURVIVED BY 21 MILLION REGRETS"


def headline() -> str:
    """Return the single headline line."""
    return HEADLINE


def check(line: str) -> None:
    """Gate: one non-empty line, 1 to 200 characters, not only whitespace.

    Mirrors the sealed scorer's gate so an invalid entry never ships.
    """
    if not line.strip() or "\n" in line or len(line) > 200:
        raise ValueError("entry must be a non-empty single line of at most 200 characters")


def main() -> None:
    line = headline()
    check(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

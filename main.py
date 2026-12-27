"""One Polite Rule for the Office Microwave.

Writes one short, ultra-polite rule to tape onto a shared office
microwave: thank the colleague in advance for rescuing their lunch
at the first beep, before it tells the whole floor.

Standard library only, no network, no input.
"""

import os

RULE = (
    "Thank you for rescuing your lunch at the first beep, dear "
    "colleague \u2014 it misses you, and by the third beep it is "
    "telling the whole floor."
)


def main():
    # Gate self-check (second pass): the sealed scorer accepts only
    # UTF-8 text of 1 to 160 characters, not only white space.
    assert RULE.strip(), "rule must not be only white space"
    assert 1 <= len(RULE) <= 160, f"rule is {len(RULE)} characters"
    RULE.encode("utf-8")  # raises if not encodable as UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RULE + "\n")


if __name__ == "__main__":
    main()

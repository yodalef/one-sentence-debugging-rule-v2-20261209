"""The One-Sentence Debugging Rule.

A single debugging rule for the make.fun competition of the same name.
This program stores the rule, checks it against the 200-character
ceiling, and writes it to entry.txt in the output directory.
"""

import os

RULE_TEXT = "Reproduce the bug on a clean machine before changing any code, or you will end up fixing your machine instead of the bug."
# A rule earns its keep only when it stops you from chasing a ghost in your own setup.

CHAR_CEILING = 200


def fetch_rule():
    sentence = RULE_TEXT.strip()
    if not sentence:
        raise ValueError("the debugging rule is empty")
    if len(sentence) > CHAR_CEILING:
        raise ValueError(
            f"rule is {len(sentence)} characters, over the {CHAR_CEILING} limit"
        )
    return sentence


def main():
    sentence = fetch_rule()
    out_folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_folder, exist_ok=True)
    target = os.path.join(out_folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as writer:
        writer.write(sentence + "\n")
    print(f"Wrote {len(sentence)} characters to {target}")


if __name__ == "__main__":
    main()

"""Decode the L3m0nCTF Secret Decoder Ring challenge."""

import argparse
import re
from string import ascii_letters, ascii_lowercase


CIPHERTEXT = "S3t0u{3i56ki3h159i883k2371437952il1635}"
FLAG = re.compile(r"L3m0n\{[0-9a-f]{32}\}")


def solve(ciphertext: str) -> tuple[int, str]:
    """Return the backward shift and decoded flag."""
    ciphertext = ciphertext.strip()
    alphabet_size = len(ascii_lowercase)
    for shift in range(alphabet_size):
        split = alphabet_size - shift
        rotated = ascii_lowercase[split:] + ascii_lowercase[:split]
        translation = str.maketrans(ascii_letters, rotated + rotated.upper())
        plaintext = ciphertext.translate(translation)
        if FLAG.fullmatch(plaintext):
            return shift, plaintext
    raise ValueError("No Caesar shift produced a flag with 32 lowercase hex digits.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "ciphertext", nargs="?", default=CIPHERTEXT, help="Caesar ciphertext to decode"
    )
    args = parser.parse_args()
    try:
        shift, flag = solve(args.ciphertext)
    except ValueError as error:
        parser.error(str(error))
    print(f"Shift: {shift}")
    print(flag)


if __name__ == "__main__":
    main()

"""Decode the L3m0nCTF XOR Hero challenge."""

import argparse
import re


CIPHERTEXT = "1669376a34216b393e623c3f63696e686c6a386e6e6b6e6a3f3c69636c3b6a6e3e3c3b3e386827"
FLAG = re.compile(rb"L3m0n\{[0-9a-f]{32}\}")


def solve(ciphertext: str) -> tuple[int, str]:
    """Recover the single-byte key and decoded flag."""
    encrypted = bytes.fromhex("".join(ciphertext.split()))
    if not encrypted:
        raise ValueError("Provide at least one hexadecimal byte.")

    key = encrypted[0] ^ ord("L")
    plaintext = bytes(value ^ key for value in encrypted)
    if not FLAG.fullmatch(plaintext):
        raise ValueError("Decoded bytes must match the flag format with 32 lowercase hex digits.")
    return key, plaintext.decode("ascii")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "ciphertext", nargs="?", default=CIPHERTEXT, help="Hexadecimal ciphertext to decode"
    )
    args = parser.parse_args()
    try:
        key, flag = solve(args.ciphertext)
    except ValueError as error:
        parser.error(str(error))
    print(f"Key: 0x{key:02x}")
    print(flag)


if __name__ == "__main__":
    main()

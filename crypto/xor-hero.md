# XOR Hero

Crypto · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> Every bit of the flag was flipped with a single secret byte. Flip it back.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/xor-hero>
>
> The flag looks like `L3m0n{...}`

## What the first byte revealed

The challenge XORs every plaintext byte with the same key byte. The hint identifies `0x16` as the first ciphertext byte, and the flag starts with `L` (`0x4c` in ASCII). XORing those values cancels the known plaintext byte and leaves the key. `0x16 ^ 0x4c = 0x5a`.

![XOR Hero lesson showing the ciphertext and first-byte hint](assets/xor-hero-puzzle.png)

## Python solution

The script joins the wrapped hex text, converts it to bytes, and derives the key from the first byte. It applies that key to every byte and checks the decoded result against the full flag format. Run it from the repository root with Python 3.9 or newer. [Python solver](scripts/xor_hero.py)

```bash
python3 crypto/scripts/xor_hero.py
```

On the challenge ciphertext, the script prints the `0x5a` key and the flag. Applying the key to the decoded flag a second time reproduces all 39 encrypted bytes.

## Result

![XOR Hero contest card marked solved](assets/xor-hero-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

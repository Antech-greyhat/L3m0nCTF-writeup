# Secret Decoder Ring

Crypto · Warm-up · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> A cereal-box decoder ring scrambled our flag. Spin it back!
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/secret-decoder-ring>
>
> The flag looks like `L3m0n{...}`

## What gave away the shift

The scrambled text begins with `S3t0u{`. The lesson gives `L3m0n{` as the expected prefix. Each letter in the scrambled prefix sits seven positions ahead of the corresponding original letter in the alphabet. The digits and brace stay in place.

![Secret Decoder Ring lesson showing the scrambled flag and the expected format](assets/secret-decoder-ring-puzzle.png)

## Python solution

The solver tries all 26 backward shifts. It keeps uppercase and lowercase letters in their own alphabets and checks the entire result against the flag format. That check covers the 32 lowercase hexadecimal digits inside the braces, where the Caesar cipher also shifted letters. Run it from the repository root with Python 3.9 or newer. [Python solver](scripts/secret_decoder_ring.py)

```bash
python3 crypto/scripts/secret_decoder_ring.py
```

On the challenge ciphertext, the script reports a backward shift of `7` and prints the flag. Rotating the result forward seven places recreates the original ciphertext.

## Result

![Secret Decoder Ring contest card marked solved](assets/secret-decoder-ring-solved.png)

## Continue

[Layers of the Onion official lesson](https://beginner.l3m0nctf.xyz/c/layers-of-the-onion)

# Identity Crisis

Forensics · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> This file forgot what it is. Its first few bytes have been scribbled over.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/identity-crisis>
>
> The flag looks like `L3m0n{...}`

## Identify the file from its surviving bytes

Run `xxd -g 1 -l 16 identity_crisis.dat` in the directory containing the lesson download. The first line contains these bytes.

```text
00000000: 00 00 00 00 0d 0a 1a 0a 00 00 00 0d 49 48 44 52  ............IHDR
```

`0d 0a 1a 0a` matches the last four bytes of the PNG signature. The next four bytes give the first chunk's length as 13, and `49 48 44 52` spells `IHDR`, the required first PNG chunk. These two clues identify the file even with its first four bytes set to zero. [PNG specification](https://www.w3.org/TR/png-3/)

## Restore the signature

Replace the damaged first four bytes with `89 50 4e 47` and save the result as a new file. The code checks that the input has the observed header and uses exclusive creation to protect any existing output.

```bash
python3 - <<'PY'
from pathlib import Path

damaged = Path('identity_crisis.dat').read_bytes()
if damaged[:16] != bytes.fromhex('00 00 00 00 0d 0a 1a 0a 00 00 00 0d 49 48 44 52'):
    raise SystemExit('Input does not match the challenge header.')

with Path('identity_crisis.png').open('xb') as restored:
    restored.write(bytes.fromhex('89 50 4e 47') + damaged[4:])
PY
file identity_crisis.png
```

`file` identifies the result as a 900 × 300 RGB PNG. Open it in an image viewer to read `L3m0n{f11018bdfd3753a668238892d9fe236a}` from the pixels.

![Restored Identity Crisis image with the flag printed in yellow](assets/identity-crisis-restored.png)

## Result

![Identity Crisis contest card marked solved](assets/identity-crisis-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

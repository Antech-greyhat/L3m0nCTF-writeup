# Snake Charmer

Reverse · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> A Python script guards the flag with a few tricks. Undo them one by one.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/snake-charmer>
>
> The flag looks like `L3m0n{...}`

## Undo the transformation

`charm()` reverses the password, adds `3` to each character's code point, then XORs each result with `0x21`. It compares the resulting list with `SECRET`.

XOR with the same value undoes XOR, and subtracting `3` undoes the addition. Read `SECRET` from the end to restore the character order. For example, its last value is `110`. `110 ^ 0x21` gives `79`, and `79 - 3` gives `76`, the code point for the first flag character, `L`.

## Python solution

Run this from the directory containing the lesson's `snake_charmer.py`. `run_path()` loads the constants and function without starting the input prompt.

```bash
python3 - <<'PY'
from runpy import run_path

challenge = run_path('snake_charmer.py')
flag = ''.join(chr((value ^ 0x21) - 3) for value in reversed(challenge['SECRET']))
assert challenge['charm'](flag)
print(flag)
PY
```

The script prints `L3m0n{2242060639c0e971ff0ffe2ad1917ff5}`. Passing that string to the original `charm()` returns `True`, and changing one character returns `False`.

## Result

![Snake Charmer contest card marked solved](assets/snake-charmer-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

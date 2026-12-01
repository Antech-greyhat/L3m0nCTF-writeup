# Layers of the Onion

Crypto · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> Encoded, then encoded again, then encoded again. Peel it layer by layer.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/layers-of-the-onion>
>
> The flag looks like `L3m0n{...}`

## Recognizing the layers

The outer string has 176 hex digits. Reading every pair as a byte exposes mixed-case text ending in `==`, which fits Base64. Decoding that text exposes an uppercase string using the Base32 alphabet and padding. Each layer provides the input for the next one.

![Layers of the Onion lesson showing the original hex input](assets/layers-of-the-onion-puzzle.png)

## CyberChef solution

The captured recipe ran these operations from top to bottom.

| Operation | Output |
| --- | --- |
| From Hex | 88 bytes of Base64 text. |
| From Base64 | 64 bytes of Base32 text. |
| From Base32 | The 39-byte flag, including its prefix and braces. |

![CyberChef recipe showing the three operations with the recovered flag redacted](assets/layers-of-the-onion-recipe.png)

## Python check

This standard-library example repeats the recipe with the original challenge input.

```bash
python3 - <<'PY'
import base64

ciphertext = (
    "536c4661567a4a4e5245395154566c4552553155516b6847556b644c546b4a58"
    "5345457a5645564e516c5a48566c5245515670435630645a5756525057564a54"
    "5230565a5230744e4d304a4e525452455554644a50513d3d"
)
outer = bytes.fromhex(ciphertext)
middle = base64.b64decode(outer, validate=True)
flag = base64.b32decode(middle)
print(flag.decode("ascii"))
PY
```

Encoding the result with Base32, Base64, then hex reproduces the original string exactly.

## Result

![Layers of the Onion contest card marked solved](assets/layers-of-the-onion-solved.png)

## Continue

[XOR Hero official lesson](https://beginner.l3m0nctf.xyz/c/xor-hero)

# Gadget's Crackme

Reverse · Medium · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> No strings this time. You'll need a decompiler to see how the lock works.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/gadgets-crackme>
>
> The flag looks like `L3m0n{...}`

## Read the check function

The supplied x86-64 ELF retains the symbols `check` and `lock`. Open `check` in a decompiler or disassemble it with `objdump`. Run these commands next to the lesson's `gadgets_crackme` download.

```bash
objdump -d -M intel --disassemble=check ./gadgets_crackme
objdump -s -j .data ./gadgets_crackme
```

`check` requires an input length of `0x27` (39 bytes). At each index, it loads `lock[i]`, XORs it with `0x05`, and compares the result to the input byte. The reference to `lock` in the disassembly points to `0x404060` in the supplied build. The first byte there is `0x49`, which gives `0x4c` (`L`) after XOR.

## Python solution

Copy the 39 bytes of `lock` from the `.data` dump and apply the same XOR to each byte.

```python
lock = bytes.fromhex(
    '49366835 6b7e6467 37313631 67673c64 '
    '30336330 64323760 333c3230 60313766 '
    '66363634 316678'
)
assert len(lock) == 39
print(bytes(value ^ 0x05 for value in lock).decode('ascii'))
```

The recovered key-code is `L3m0n{ab2434bb9a56f5a72e6975e42cc3314c}`. The original executable prints “The lock opens” for that input. A one-byte substitution and a shortened input both fail.

## Result

![Gadget's Crackme contest card marked solved](assets/gadgets-crackme-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

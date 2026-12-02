# Strings Attached

Reverse · Warm-up · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> This program won't tell you the password... but it carries it around everywhere.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/strings-attached>
>
> The flag looks like `L3m0n{...}`

## Find the embedded password

The supplied `strings_attached` ELF contains a printable flag alongside its prompt and success and failure messages. Run this command in the directory containing the lesson download. `strings -a` scans the whole file, and `grep` selects the complete string that matches the contest's flag format.

```bash
strings -a ./strings_attached | grep -E '^L3m0n\{[0-9a-f]{32}\}$'
```

This prints one match, `L3m0n{a659f74d32b844aa086c18b1ecc30a71}`. On x86-64 Linux, entering it at the program's password prompt prints “The curtains open! That password is your flag.” A modified password prints the failure message.

## Result

![Strings Attached contest card marked solved](assets/strings-attached-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

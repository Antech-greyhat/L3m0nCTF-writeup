# Magic Number

Pwn · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The challenge shows how a buffer overflow can affect a check that requires an exact value. [Magic Number lesson](https://beginner.l3m0nctf.xyz/c/magic-number)

## Why it worked

In the supplied `magic.c`, `gets()` writes a spell into a fixed-size array. The spellbook structure also stores an integer that the program compares with a hard-coded value before displaying the flag. The equality check assumes that the integer still holds the value the program initialized. An out-of-bounds write invalidates that assumption. [MITRE CWE-787](https://cwe.mitre.org/data/definitions/787.html)

## Fix and verification

Replace `gets()` with a bounded read. Reserve space for the newline and the terminator when checking the maximum accepted spell length. Reject a line that did not fit before using the spell, and derive access from trusted application state such as an authenticated role.

Test a valid spell from an ordinary user, an oversized spell, and a request from an authorized account. The first two must leave access denied. The authorized account should succeed through the normal access check. Run the corrected reader under AddressSanitizer in development to check for out-of-bounds accesses during those tests.

## Result

![Magic Number contest card marked solved](assets/magic-number-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

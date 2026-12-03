# Overflowing Ooze

Pwn · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The challenge asks how writing past the end of a name field can affect the Slime Lab's badge check. [Overflowing Ooze lesson](https://beginner.l3m0nctf.xyz/c/overflowing-ooze)

## Why it worked

In the supplied `ooze.c`, `gets()` reads the name without knowing the destination's capacity. Once the input exceeds the array, the writes can reach other fields of the badge and continue beyond the object. The challenge uses `is_admin` to decide whether to show the flag, so corrupting that field can change the access decision. The same kind of out-of-bounds write can also crash a program. [MITRE CWE-787](https://cwe.mitre.org/data/definitions/787.html)

## Fix and verification

Read at most the supported name length, plus a newline and a C-string terminator. Require a complete line before using the name. This example ends the operation if the name is incomplete or too long and accepts up to 15 bytes before the newline.

```c
enum { MAX_NAME_BYTES = 15 };
char name[MAX_NAME_BYTES + 2];

if (fgets(name, sizeof name, stdin) == NULL) {
    return 1;
}

char *newline = strchr(name, '\n');
if (newline == NULL) {
    fputs("Enter a complete name of at most 15 bytes.\n", stderr);
    return 1;
}
*newline = '\0';
```

Derive privileges from a trusted session. In a regression test, an ordinary visitor stays a visitor after submitting a short name or a name at the length limit. Reject an oversized or incomplete line before the authorization check. Verify that trusted administrator state independently grants access.

## Result

![Overflowing Ooze contest card marked solved](assets/overflowing-ooze-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

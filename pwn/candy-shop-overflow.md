# Candy Shop Overflow

Pwn · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> You have 100 coins. The flag costs a million. The cash register uses 32-bit math.

[Candy Shop Overflow lesson](https://beginner.l3m0nctf.xyz/c/candy-shop)

## Why it worked

In the supplied `candy_shop.c`, the quantity and unit price are both `int`, so the product is computed as an `int` before the affordability check. The wallet's wider type only comes into play after the multiplication. A signed product outside the representable range has undefined behavior in C, so the comparison can use an invalid purchase total. The parser also narrows the result of `strtol()` to `int` without validating its range or checking where parsing stopped. [MITRE CWE-190](https://cwe.mitre.org/data/definitions/190.html)

## Fix and verification

Read a complete quantity line before parsing it, and discard the remainder of any rejected oversized line before prompting again. Use `strtoll()` with `errno` and an end pointer to validate the whole field. For a positive price, `wallet / price` gives the largest affordable quantity. Check that limit before multiplying, so the product fits within the wallet's `long long` range.

```c
char *end;
errno = 0;
long long qty = strtoll(line, &end, 10);
if (errno == ERANGE || end == line || qty <= 0 ||
    end[strspn(end, " \t\r\n")] != '\0') {
    puts("Enter a positive quantity.");
    continue;
}

long long price = menu[choice - 1].price;
if (price <= 0 || wallet < 0 || qty > wallet / price) {
    puts("Purchase rejected.");
    continue;
}

long long total = price * qty;
wallet -= total;
```

The snippet uses `<errno.h>`, `<stdlib.h>`, and `<string.h>` in addition to `<stdio.h>`. In a regression test, a purchase equal to the balance should leave a zero balance. Unaffordable purchases and invalid quantities should leave the balance untouched. Include an out-of-range quantity and a quantity followed by extra text in the parser checks.

## Result

![Candy Shop Overflow contest card marked solved](assets/candy-shop-overflow-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

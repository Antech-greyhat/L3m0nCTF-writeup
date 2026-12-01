# Villain's Login

Web · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> The evil lair has a login screen. The villain forgot one tiny detail: sanitising input.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/villains-login>
>
> The flag looks like `L3m0n{...}`

## What happened

The prompt points to how the login handles input. The first capture shows the username and password fields with the test values entered.

![Villain's Login form with both submitted values redacted](assets/villains-login-form.png)

The next capture shows the lair dashboard and a welcome message for the Supreme Villain role. That response confirms the test reached a privileged account.

![Lair dashboard after login with the account name and flag redacted](assets/villains-login-dashboard.png)

## Why it worked

The lesson shows the login handler building a SQL statement by joining submitted text to SQL. That lets the database interpret part of a submitted value as query syntax and change the conditions used to decide whether the login succeeds.

The same flaw in a production login can undermine authentication. Other effects depend on what the application's database account is allowed to read or change. [MITRE CWE-89](https://cwe.mitre.org/data/definitions/89.html)

## Fix and verification

Use a parameterized query to look up the account by username. This example uses SQLite's parameter syntax.

```sql
SELECT id, password_hash
FROM accounts
WHERE username = ?;
```

| Part | Purpose |
| --- | --- |
| Fixed SQL statement | Defines the account lookup and result columns. |
| Bound username | Supplies the username as a data value. |
| Password verification | Compares the submitted password with the stored hash using the application's password hashing library. |

Start a session only after password verification succeeds. Test a valid login, a wrong password, and a valid username containing punctuation to confirm that username text is handled literally. [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

## Result

![Contest card for Villain's Login with the “Solved by your studio” badge](assets/villains-login-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

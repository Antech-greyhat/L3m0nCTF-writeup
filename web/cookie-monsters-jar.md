# Cookie Monster's Jar

Web · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> Only the admin can open the jar. Good thing your browser holds the label...
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/cookie-monsters-jar>
>
> The flag looks like `L3m0n{...}`

## What happened

The prompt says the jar opens for an admin. The first capture shows the initial cookie being inspected. The decoded data was a JSON object with a user and a guest role, so the browser held a claim about the session's permissions.

![Cookie inspection showing Base64 decoding with the session data redacted](assets/cookie-monsters-jar-cookie-inspection.png)

The later capture shows the jar open and the server's admin-only message. An ordinary browser session had reached the privileged response.

![Cookie Monster's Jar page showing the jar open and its admin message](assets/cookie-monsters-jar-jar-open.png)

## Why it worked

The lesson describes a server that treated the role carried by the browser as proof of permission. Base64 represents bytes as text. Authorization depends on who can vouch for the role and whether it matches the account's current permissions.

In a production site, that could expose privileged data or actions to ordinary users. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Fix and verification

Send the browser an opaque session identifier and keep the account identity and permissions in server-managed storage. [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

| Decision | Trusted source |
| --- | --- |
| Identify the signed-in account. | Resolve the session identifier to a live session on the server. |
| Decide whether the account may open the jar. | Check the current role in server-managed account data on every protected request. |

Use ordinary and admin test accounts to confirm that the protected resource denies the ordinary account and allows the admin account. Verify that an expired or revoked session gets a sign-in response.

## Result

![Contest card for Cookie Monster's Jar with the “Solved by your studio” badge](assets/cookie-monsters-jar-solved.png)

## Continue

[Villain's Login official lesson](https://beginner.l3m0nctf.xyz/c/villains-login)

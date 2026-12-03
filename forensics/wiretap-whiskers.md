# Wiretap Whiskers

Forensics · Easy · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> Detective Whiskers recorded the network. Somebody logged in over plain HTTP...
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/wiretap-whiskers>
>
> The flag looks like `L3m0n{...}`

## Find the login request in the capture

Open the supplied `wiretap.pcap` in Wireshark and apply the display filter `http.request.method == "POST" && http.host == "toon-tv.lab"`. Frame 32 is `POST /login` in TCP stream 2. Expand **HTML Form URL Encoded** in the packet details and read the value of the `password` field. The lesson uses that field to carry the contest flag.

## Verify with TShark

Run this beside the capture. The display filter selects the recorded login with a `password` form key, and the final pattern selects the contest flag from its field values.

```bash
tshark -n -r wiretap.pcap \
  -Y 'http.request.method == "POST" && http.host == "toon-tv.lab" && urlencoded-form.key == "password"' \
  -T fields -e urlencoded-form.value |
  grep -oE 'L3m0n\{[0-9a-f]{32}\}'
```

The command prints `L3m0n{1708b56cb516b2c88abafc4d9b3b37e5}`. The form body is visible because the login was sent over plain HTTP. HTTPS would encrypt the HTTP payload in transit.

## Result

![Wiretap Whiskers contest card marked solved](assets/wiretap-whiskers-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

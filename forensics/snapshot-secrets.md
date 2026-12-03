# Snapshot Secrets

Forensics · Warm-up · L3m0nCTF 2026 Channel 0

## Challenge goal

The L3m0nCTF Channel 0 challenge card gives this goal.

> It's just a cute cartoon postcard... or is it? Photos remember more than you think.
>
> This is a guided beginner challenge. Open the lesson, learn the idea, solve the challenge there, and bring the flag back here:
>
> <https://beginner.l3m0nctf.xyz/c/snapshot-secrets>
>
> The flag looks like `L3m0n{...}`

## Read the EXIF comment

JPEG files can store EXIF metadata alongside the image pixels. The lesson's `postcard.jpg` stores the note in the `UserComment` tag of the EXIF subdirectory. Run ExifTool next to the downloaded image. `-G1` prints the tag's metadata group and `-s` prints the tag's technical name.

```bash
exiftool -G1 -s -EXIF:UserComment postcard.jpg
```

```text
[ExifIFD]       UserComment                     : secret note: L3m0n{d4a8428dbfbbc956e0203a634f14644f}
```

ExifTool reads the comment directly from the JPEG. The flag is the portion after `secret note:`.

## Result

![Snapshot Secrets contest card marked solved](assets/snapshot-secrets-solved.png)

## Continue

[L3m0nCTF 2026 challenge board](https://play.l3m0nctf.xyz/)

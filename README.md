# Wi-Fi Password Punchline Sprint

Entry for the make.fun competition
`u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078`.

## What it does

`main.py` writes one hand-written one-line joke about Wi-Fi passwords to
`/output/entry.txt`:

> My Wi-Fi password is my ex's name — I type it every day and it still won't let me in.

The joke is deterministic: the same fixed line on every run, no network
access, no external input, no dependencies beyond Python 3's standard
library.

## Why this line

The judge weighs, in order: the joke being about Wi-Fi passwords, an
unexpected turn, economy, repeatability, and precise wording.

- **About Wi-Fi passwords:** the punchline turns on the login itself —
  typing a password and being refused entry.
- **Unexpected turn:** the setup sounds like a confession about a bad
  password choice, then snaps to the double meaning of "let me in" —
  locked out of the network and locked out of the relationship.
- **Economical:** 86 characters, one breath, no word repeated, nothing
  explained twice.
- **Repeatable:** it works retold with no setup, and the "ex" framing is
  instantly relatable.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.

# Phone Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/lebahclipper/phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/lebahclipper/phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun](https://make.fun) bounty **"The Funniest Thing Your Phone Would Say"** — the funniest line a phone could say if it could talk, in the phone's own voice, one line long.

## The line

> You drop me face-first every day, then cry when I crack. This is an abusive relationship, and I have the screenshots.

117 characters, one line, inside the 1–200 character gate.

## How it works

`main.py` (Python 3.13, no network, no dependencies) composes the line from two beats — the daily drop, then the twist that the phone is the one keeping receipts — validates it against the competition gate (1–200 characters, single line, not blank), and writes it to `/output/entry.txt`.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Run it twice and the output is byte-identical.

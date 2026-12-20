# The Dog Needs a Lawyer

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/cafor01/sick-excuse-oneline/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/cafor01/sick-excuse-oneline/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

I can't come in. My back's out and my toddler is drawing a chalk outline around me. The dog looks like he needs a lawyer.

**121 characters**, excluding the trailing newline.

An ordinary bad back becomes a toddler's crime scene, then the dog starts
looking implicated. The final sentence saves the legal punch for the end.
Selected from 64 drafts across eight comedic angles, a scored tournament,
and seven wording variants; the development notes live outside this repository.

## Run

Requires Python 3 and only the standard library. From this repository:

```sh
python3 main.py
```

Writes `/output/entry.txt`. To choose another directory:

```sh
OUTPUT_DIR=./out python3 main.py
```

The program validates non-whitespace content, exactly one line, at most 160
Unicode characters, and UTF-8 encoding before writing exactly one trailing
newline. It creates the output directory if needed. The contest's isolated
Python invocation also works: `python3 -P -s main.py`.

## License

MIT. Copyright (c) 2026 cafor01. See [LICENSE](LICENSE).

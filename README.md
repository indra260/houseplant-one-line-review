# Houseplant One-Line Review

[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![make.fun rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/indra260/houseplant-one-line-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![make.fun reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/indra260/houseplant-one-line-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A deterministic, standard-library-only Python program that writes one line —
the review a houseplant would give its caretaker, in the plant's own voice —
to `/output/entry.txt` (or `output/entry.txt` when `/output` is absent),
with no trailing newline.

The plant does not have a caretaker; it has weather. Eleven days of drought,
one panicked flood, blinds shut at noon — and then the human calls its brown
leaf dramatic. The line judges the human the way a plant experiences one:
as climate, measured in waterings, light, and neglect, with the verdict
landing on the final word.

## About

- **Description:** One-line houseplant review of its caretaker, written in
  the plant's own voice — a deterministic Python entry for the make.fun
  bounty "Your Houseplant's One-Line Review of You".
- **Website:** the make.fun bounty page linked by the badges above.
- **Topics:** make-fun, one-liner, houseplant, python, deterministic
- **Language:** Python 3, standard library only; no dependencies, no
  randomness, no clock, no network.
- **Output:** a single UTF-8 line of 1–199 characters at
  `/output/entry.txt`, self-checked against the gate before writing.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Running it repeatedly produces byte-identical output.

## License

MIT — see `LICENSE`.

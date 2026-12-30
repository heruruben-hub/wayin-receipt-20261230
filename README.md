# Way In Number 872

[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382) [![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/heruruben-hub/wayin-receipt-20261230/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382) [![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/heruruben-hub/wayin-receipt-20261230/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Entry for the make.fun bounty "The Wayin Receipt: One Line the Scout Reads First".

This program writes the receipt from the two-call runbynobody wayin flow
exactly as it was issued — word for word, punctuation included, nothing
added and nothing trimmed. The receipt carries one quoted passage, the
Scout's two scores (the second, after the follow-up answer, is the
verdict), and the way-in number. It is 321 characters, written as UTF-8.

## Why the receipt stays whole

The receipt is a single issued line, and every part of it is load-bearing,
so this program reproduces it whole rather than summarising or tidying it:

- **One quoted passage.** The opening passage sits inside quotation marks
  because it is the exact line the Scout read first. Rewording it, trimming
  a clause, or moving the punctuation would turn a receipt into a paraphrase.
- **Two scores.** The Scout scored the line 58 out of 100, then 83 after the
  follow-up answer. The second score, 83, is the Scout's verdict — the number
  that counts — but the first score is part of the record too: dropping it
  would hide that the answer is what moved the verdict.
- **One number.** The way-in number, 872, is the receipt's identifier. It is
  what ties this line to that specific visit, so it stays attached to the
  scores it was issued with.
- **The place is not named.** The receipt deliberately does not name the
  place that was brought. That omission is part of its design, not a gap to
  fill in, so the program adds no explanation inside the output itself — the
  receipt stands whole and alone, exactly as issued.

## Run

```sh
python3 -P -s main.py
```

The receipt is written to `/output/entry.txt` when `/output` is writable.
Otherwise it falls back to the path given as the first argument, or to
`./entry.txt` in the current directory:

```sh
python3 -P -s main.py ./entry.txt
```

Before writing, the program validates that the entry is UTF-8, between
1 and 400 characters, and not whitespace only. No dependencies beyond
the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).

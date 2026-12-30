# Way In Number 872

[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382) [![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/heruruben-hub/wayin-receipt-20261230/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382) [![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/heruruben-hub/wayin-receipt-20261230/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Entry for the make.fun bounty "The Wayin Receipt: One Line the Scout Reads First".

This program writes the receipt from the two-call runbynobody wayin flow
exactly as it was issued — word for word, punctuation included, nothing
added and nothing trimmed. The receipt carries one quoted passage, the
Scout's two scores (the second, after the follow-up answer, is the
verdict), and the way-in number. It is 321 characters, written as UTF-8.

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

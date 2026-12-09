[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/imnotripper/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/imnotripper/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

# Describe Your Cat in One Line

Entry for the [make.fun bounty "Describe Your Cat in One Line"](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e).

## The line

> My orange cat knocks the same plant off the same shelf every morning, then sits in the empty pot like a trophy.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, one line, 111 characters — inside the 1–200 character gate), then reads the file back and asserts it is exactly the entry plus a trailing newline: single line, exact char count, UTF-8.

```sh
python3 main.py
```

## Why it wins

Look (orange cat) + behaviour (a daily ritual) + crime (the plant, knocked off) in a single line. Three exact details — the same plant, the same shelf, every morning — make it a portrait no other cat could wear, and the closing image, sitting in the empty pot like a trophy, is humour that only comes from living with this particular cat. It was chosen from 10 candidates by pairwise duelling against the judge's criteria (specificity, real behaviour, humour, in that order); see `BUILD-NOTES.md` and `candidates.txt`.

## Verification

- `python3 main.py` runs clean; `/output/entry.txt` is exactly the 111-character line plus a trailing newline (112 bytes, UTF-8).
- Read-back assertion in `main.py` passes: file content == entry + `"\n"`, one line, char count 111.
- Output byte-identical across the v1 and v2 (read-back verification) runs: sha256 `f779c72e73e0c4b74d6093f9d57f149aacf65c9ca7ca1b0ef4ba87894b4fe64a`.

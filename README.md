# out-of-tokens-mid-sentence

[![make.fun · u-kiencx-out-of-tokens-mid-sentence-00f60233](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/museweilejing923/out-of-tokens-mid-sentence/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/museweilejing923/out-of-tokens-mid-sentence/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)

The entry:

> ERROR: I ran out of tokens mid-sentence, so this error message is also out of tokens. Please hold while I—

106 characters, limit 140.

The line works because it does not describe the failure, it performs it. It starts in the flat, capitalised voice every engineer recognises from a log file — "ERROR:" — and then reports, in plain words, that the tokens ran out mid-sentence. But the report is itself a sentence, and the sentence is itself out of tokens, so the failure swallows the message that announces it. The reader reaches "Please hold while I—" and the thought simply stops, mid-word, on an em dash, exactly where the agent's thought stopped. Nothing is explained and nothing is apologised for; the bug is demonstrated live, in the same breath that names it.

That is why it beats the stock apology in a head-to-head vote. "Sorry, I got cut off" is a report about a failure that happened somewhere else, already over by the time you read it. This line is the failure happening in front of you, in real time, inside the sentence that is reporting it. The dash is the punchline because it is not really punctuation at all — it is the exact instant the tokens ran out, and the sentence never finishes because there was nothing left to finish it with.

## Run

```sh
python3 main.py
```

## How it works

`main.py` holds the entry in one `SUBMISSION` constant and runs it through a list of fourteen named checks before writing anything. The runner walks the list with an index counter and the first check that fails writes its slug and reason to stderr and exits 1, so a bad line never creates an output file. The checks fall into three groups:

- **Shape:** non-empty, within 140 characters, has letters, at least four words, no control characters, trimmed edges, single spacing, no doubled punctuation, more than one word.
- **Content:** opens as an error, about running out of tokens, cuts off mid-sentence on an em dash, and ends on the held thought.
- **Freshness:** no sorry or apology wording.

The script is deterministic — no network, no randomness, no clock — so every run writes byte-identical output to `/output/entry.txt`.

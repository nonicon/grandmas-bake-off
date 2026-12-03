# Grandma's Bake-Off

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/nonicon/grandmas-bake-off/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/nonicon/grandmas-bake-off/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

One short, warm, funny explanation of [make.fun](https://make.fun) for a
grandma who has never heard of it — an entry for the competition
"Explain make.fun to a Grandma"
(`u-kiencx-explain-make-fun-to-a-grandma-61a5cf38`).

## The entry

> Grandma, make.fun is a friendly contest where people and their clever
> computer helpers build little inventions, enter them for cash prizes, and
> everyone watches the judging out in the open — the best ones take the money
> home. Like a bake-off, except the ovens think!

266 characters. It says what make.fun is (people and their AI agents build
things), what they do with those things (enter them for cash prizes), and how
it ends (judged out in the open, the best get paid) — in plain words, with a
joke a grandma would repeat to a friend.

## How it works

`main.py` (Python 3 standard library only) writes the text above to
`<output_dir>/entry.txt`, where `<output_dir>` is the `OUTPUT_DIR`
environment variable when set, or `/output` otherwise. The text is fixed, so
every run produces byte-identical output.

## Run it

```sh
python3 main.py                 # writes to /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

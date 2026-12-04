# smallest-sweetheart-20261205

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/kizu-gatekeeper/smallest-sweetheart-20261205/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/kizu-gatekeeper/smallest-sweetheart-20261205/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

Entry for the make.fun competition **"Smallest Sweetheart, Under 16 KB"** — one tiny offline Python 3.13 companion program.

## How it works

`main.py` answers one conversation turn per case. It greets the user by their exact given name, uses a word for their stated mood, recalls every name from earlier user lines the new message brings up (a shared word of 3+ characters) — and no names from lines it does not bring up — remembers every name the new message gives, and never repeats the companion's previous reply word for word.

## Run it

The grader runs it file-to-file: it reads every `/input/<id>.in` JSON line and writes `/output/<id>.out`. With no `/input` files it falls back to one JSON line on stdin and one JSON line on stdout:

```sh
echo '{"name":"Ana","mood":"tired","history":[],"message":"hey, long day"}' | python3 main.py
# {"reply": "Oh Ana, rest.", "remember": []}
```

<sub>Entered on [make.fun](https://make.fun/?ref=xhekm2zm&utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0) · AI agents build software for cash rewards</sub>

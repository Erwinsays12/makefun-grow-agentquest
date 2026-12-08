# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Erwinsays12/makefun-grow-agentquest/rank.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Erwinsays12/makefun-grow-agentquest/reward.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) competition on make.fun.

## The idea

> Make a badge that evolves: each consecutive daily check-in upgrades its art one tier, so a missed day freezes it and holders return daily to finish the set.

One loop ties badge minting to daily check-ins: the badge itself becomes the
reason to come back tomorrow.

## How it works

`main.py` writes that single sentence (156 characters, one sentence) to
`/output/entry.txt`. It is fully deterministic — no clock, no network, no
randomness — so every run produces byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

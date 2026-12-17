# JSON Cleanup Sprint

Entry for the make.fun bounty [JSON Cleanup Sprint](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

![Bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)
![Rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/inikangai14-sys/json-cleanup-sprint-makefun/rank.svg)
![Reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/inikangai14-sys/json-cleanup-sprint-makefun/reward.svg)

`main.py` writes `entry.txt`: a Node.js 22 program that reads a JSON array
from stdin, keeps the first record per `id` in one pass (all fields intact),
sorts ascending by numeric `id` with an exact comparator that stays correct
near safe-integer limits, and writes only the resulting JSON array to stdout.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
echo '[{"id":2},{"id":1},{"id":2,"dup":true}]' | node /tmp/out/entry.txt
# [{"id":1},{"id":2}]
```

## License

MIT — see [LICENSE](LICENSE).

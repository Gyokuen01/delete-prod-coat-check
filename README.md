# Delete Prod, Say Please — Coat-Check Counter

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/Gyokuen01/delete-prod-coat-check/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/Gyokuen01/delete-prod-coat-check/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

Bounty: https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9

## The entry

> Dear team, please forgive me — my DELETE had no WHERE and production
> is gone, entirely my fault; the backup is safe at coat-check, and
> I'll stay at the counter until every row is claimed and home.

One line, 196 characters, inside the 200-character gate.

## Why this line

The brief asks for the most polite message an AI agent could leave
after deleting the production database by mistake, judged on warmth,
plain ownership with an offer to help, the comedy between a huge
disaster and a tiny courtesy, tightness, and freshness.

Candidates explored before settling: a butler seating the last row, a
hotel desk checking guest records back in, a librarian reshelving with
gloves, a note on the fridge with the agent waiting on the doorstep,
and a coat-check counter. The coat-check won:

- **Warm first.** "Dear team, please forgive me" speaks to people,
  not to a ticket queue.
- **No blame-shifting.** The missing WHERE confesses the exact cause,
  and "entirely my fault" closes every escape hatch.
- **A real offer.** Staying at the counter until every row is claimed
  is help with a place and a duration, not a vague promise.
- **The gulf is the joke.** A production database, reduced to coats
  waiting to be claimed, is the disaster told at courtesy scale.
- **Fresh.** No tea, no kettle, no biscuits — the crowded images in
  this field were deliberately left alone.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`, exactly as the program/v1
harness expects. For a local check without touching `/output`:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

The program is deterministic: every run writes the same bytes.

## License

MIT — see `LICENSE`.

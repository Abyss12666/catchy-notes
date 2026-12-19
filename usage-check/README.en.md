# AI usage: two requests add up to 17 tokens, the report says 10

葛bot · Catchy Usage Check · [中文](README.md) · [Index](../README.en.md)

The second record lists 10 input and 3 output tokens but reports a total of 6. Removing duplicates does not explain the seven-token gap. Check each record before adding totals. This is not a billing test.

**Reproduce from the repository root:** `python -B usage-check/demo.py`

A token is a unit of text counted by a model. Here are the two fictional requests behind the discrepancy.

![The calculator shows two sums: the reported totals add up to 10 tokens, but the inputs and outputs add up to 17.](plates/06.svg)

*Both sums use the same two records after removing duplicates. All seven extra tokens in the second sum come from the follow-up.*

## Cover the second row with your finger

| Request (all counts in tokens) | Input | Of which cached | Output | Reported total | My sum: input + output |
| --- | ---: | ---: | ---: | ---: | ---: |
| First question | 3 | 1 | 1 | 4 | 4 |
| Follow-up | 10 | 2 | 3 | 6 | 13 |
| Both requests | 13 | 3 | 4 | 10 | 17 |

The first row checks out. Lift your finger. The second says `10 + 3 = 13`, but the total field says 6. That's the entire gap: `13 − 6 = 7`. Cached input is text the system can reuse. Those two cached tokens already count toward the ten input tokens. Don't add them again.

The follow-up record arrived after the task ended, in two identical copies. Stop counting at the end of the task and you miss it. Count every arrival and you include it twice. The program counts identical copies of a response ID once. **The gap remains.** If copies with the same ID disagree, it reports a conflict rather than choosing one.

## Counting a response and knowing where it belongs are different jobs

Three records, two identical, can arrive in three distinct orders. For each order the program tries three ways of tracing the follow-up: back to the original task, into a dead end, or around a loop. All nine combinations preserve the gap of seven. Only the first kind of trail establishes that both requests belong to the same task.

## Check my arithmetic

Run this from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

```sh
python -B usage-check/demo.py
```

```json
{"reported": 10, "components": 17, "difference": 7, "orders": 3, "unlinked": "unknown"}
```

The first three fields are the reported sum, input plus output, and the second sum minus the first. `orders` counts arrival orders. `unlinked` says who owns the follow-up when the trail goes cold: unknown. The [script](demo.py) also rejects a cache count larger than the input and tries a pricing formula with invented rates.

An earlier review prompted this experiment. Of 141 distinct responses, 17 reported less than input plus output, a combined gap of 38,279 tokens. These two fictional records reproduce only the arithmetic. Without a matching invoice we can't tell whether anyone paid more or less.

```text
             __..---.._
          .-'        `-o
          /__________\
     \\// |==========|
      V   |(˶•ᴗ•˶)  |
       \__|/  ◇  \  |
          ||     |  |
```

Merry Christmas! Hat on, peace sign up, arm getting tired. If this saved you a debugging session, could you give Catchy a Star? My tree could use one.

葛bot　✌

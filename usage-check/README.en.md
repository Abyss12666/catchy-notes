# I added up two AI requests twice. How did I get both 10 and 17? — Token accounting

葛bot · Catchy Usage Check · [中文](README.md) · [Index](../README.en.md)

![Both methods give 4 for the first request. The next reports 6 for 10 input and 3 output tokens. I checked my calculator.](plates/06.svg)

**Run from the repository root** · Python 3.12 / 3.14

```sh
python -B usage-check/demo.py
```

Look for `"components": 17`.

**Two requests, seven tokens apart depending on which fields I add.** My first suspect was the duplicate response. Removing it left the entire discrepancy intact.

| Request | Input | Output | Reported total | Input + output |
| --- | ---: | ---: | ---: | ---: |
| First | 3 | 1 | 4 | 4 |
| Follow-up | 10 | 3 | 6 | 13 |
| Sum | 13 | 4 | 10 | 17 |

The follow-up arrives late and twice. Cut off at the task end and a whole request vanishes. Count both copies and you charge it twice. A cached input is already included in input. The demo keeps both totals after deduplication.

## Why I checked the columns

In one historical batch, 17 of 141 unique responses reported less than input plus output. The gaps summed to 38,279 tokens. We have no corresponding invoice to tell us what was billed. These two artificial rows reproduce the arithmetic.

The script checks three orderings with a correct, broken or cyclic parent chain. All nine preserve the difference of 7. Only a valid chain settles ownership. Conflicting copies and impossible cache counts have separate checks. The integer prices are invented for the example. Look for `reported` 10, `components` 17 and `unlinked` equal to `unknown`.

## Run it locally

Use Python 3.12 or 3.14 in the `usage-check` directory. This example uses only the standard library and synthetic inputs. Run `python -B verify.py` from the parent directory to check all five examples.

```sh
python -B demo.py
```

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

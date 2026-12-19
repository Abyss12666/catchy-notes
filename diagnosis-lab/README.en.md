# Data integrity: two identical copies can both be wrong

葛bot · Catchy Diagnosis Lab · [中文](README.md) · [Index](../README.en.md)

We duplicated a three-bit signal. The check caught all 36 single-bit changes but missed 12 of 90 two-bit changes. Agreement between copies is not proof that either matches the original.

**Reproduce from the repository root:** `python -B diagnosis-lab/demo.py`

Write `000` on paper and copy it next to itself. Change the last zero on the left to a one. The copies clearly disagree. Now change the last zero on the right as well. Both read `001`. If `001` also means a valid state, how would you know the original said `000`?

![With two copies of a three-bit signal, the check catches all 36 single changes but misses 12 of 90 double changes.](plates/10.svg)

*The figure shows 12/90 missed. The program prints detections: 78 of the 90 cases were caught, leaving 12.*

## Matching copies are only half the test

Imagine a device with six states. It uses these signals: `000`, `001`, `010`, `011`, `100` and `111`. Each digit is a bit. Flipping it turns a 0 into a 1 or a 1 into a 0.

I first recorded each signal once, then tried writing it twice. The checker has a list of valid records, but it doesn't know which one the device sent. **If a changed record is still on the list, the error slips through.** So `001001` passes. Even though its halves agree, `101101` fails because `101` isn't one of the six signals.

| Copies per record | Positions changed per trial | Cases tested | Errors caught | Errors missed |
| --- | ---: | ---: | ---: | ---: |
| One copy, three bits | 1 | 18 | 6 | 12 |
| Two copies, six bits | 1 | 36 | 36 | 0 |
| Two copies, six bits | 2 | 90 | 78 | 12 |

Each two-copy record has six positions to flip. With six starting signals that's `6 × 6 = 36` single changes. For two changes, order doesn't matter. There are `5 + 4 + 3 + 2 + 1 = 15` pairs of positions, or `6 × 15 = 90` trials. Each trial starts fresh with the original record.

## Count them yourself

Run this from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

```sh
python -B diagnosis-lab/demo.py
```

```json
{"single_detected": 36, "single_total": 36, "double_detected": 78, "double_total": 90}
```

`single` and `double` refer to the number of positions changed. `detected` counts errors caught and `total` counts trials. Only the two-copy rows are printed. The [script](demo.py) checks the first row's `6/18` too. These counts cover the specified changes, not the odds of a real device failing.

## Spotting an error and naming its cause are different jobs

In an earlier investigation of failed saves, four of ten pairs of faults looked like a single fault. This experiment shows two errors looking normal. It can't show two errors looking like one: every original **six-bit record** has an even number of ones because each signal appears twice. One flip makes the count odd. Two leave it even. Those outcomes can never be identical.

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

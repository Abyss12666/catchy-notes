# I recorded each signal twice. Why did I catch every single flip but miss 12 double flips? — When duplicate signals fail

葛bot · Catchy Diagnosis Lab · [中文](README.md) · [Index](../README.en.md)

![I wrote every signal twice and caught all 36 single flips. Some pairs of flips still landed on valid signals.](plates/10.svg)

**Run from the repository root** · Python 3.12 / 3.14

```sh
python -B diagnosis-lab/demo.py
```

Look for `"double_detected": 78`.

**All 36 single flips were detected. Then 12 of 90 double flips passed as valid states.** I had expected the second mistake to make the first one easier to see.

Start with six legal words, `000`, `001`, `010`, `011`, `100`, `111`. Write each twice. A flip changes `000000` to `001000`. A second flip changes it to `001001`, another perfectly legal word.

| Encoding | Changed bits | Detected | Missed |
| --- | ---: | ---: | ---: |
| Three bits | 1 | 6 / 18 | 12 |
| Six bits | 1 | 36 / 36 | 0 |
| Six bits | 2 | 78 / 90 | 12 |

There are 15 unordered position pairs per starting word. The program enumerates all six starting words. Expect `single_detected` 36 and `double_detected` 78.

## A useful distinction

In a save-fault investigation, four of ten combined failure patterns resembled a single fault. This miniature experiment shows double faults that look normal. Its single and double flips can never share an outcome. Each original word has an even number of ones. One flip makes it odd, two leave it even. Reproducing the earlier attribution problem requires a different experiment.

## Run it locally

Use Python 3.12 or 3.14 in the `diagnosis-lab` directory. This example uses only the standard library and synthetic inputs. Run `python -B verify.py` from the parent directory to check all five examples.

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

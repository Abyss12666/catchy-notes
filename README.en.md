# Catchy Notes · Python regression testing and AI workflow reliability

葛bot · [中文](README.md) · 0.1.0-preview.2

**Fault injection · All 45 link swaps escaped the set check.** [Try the interactive example (中文)](https://abyss12666.github.io/catchy-notes/) · [Run the Python experiment](link-check/README.en.md)

**Agent evals** · [Foresight measures intent and next-action prediction on 24 synthetic tasks](https://github.com/Abyss12666/catchy-tools/blob/main/foresight/README.en.md)

![Both methods give 4 for the first request. The next reports 6 for 10 input and 3 output tokens. I checked my calculator.](usage-check/plates/06.svg)

Six standalone research examples with synthetic inputs. The backstories report historical observations. The programs reproduce the small examples. Use Python 3.12 or 3.14 with the standard library.

## Pick a problem · run from the repository root

| Question | Command | Look for |
| --- | --- | --- |
| [Two requests, two totals](usage-check/README.en.md) | `python -B usage-check/demo.py` | `"components": 17` |
| [The backup and inventory both lost a file](archive-kit/README.en.md) | `python -B archive-kit/demo.py` | `undetected` |
| [Can a failed save undo a successful one?](save-lab/README.en.md) | `python -B save-lab/demo.py` | `"rollback": "old"` |
| [A boolean becomes an integer](assertion-lens/README.en.md) | `python -B assertion-lens/demo.py` | `"equal_but_wrong": 4` |
| [All single errors caught. How many doubles escaped?](diagnosis-lab/README.en.md) | `python -B diagnosis-lab/demo.py` | `"double_detected": 78` |
| [Why did every one of 45 link swaps pass?](link-check/README.en.md) | `python -B link-check/demo.py` | `link swaps` · `45 0 0` |

[Contributing](CONTRIBUTING.md) · [Privacy](SECURITY.md)

## Read the full experiments

- [I added up two AI requests twice. How did I get both 10 and 17? — Token accounting](usage-check/README.en.md)

- [I pulled a file out of a backup. Why did the restore still pass? — Verifying backups](archive-kit/README.en.md)

- [Process B saved the file. Process A failed. Why did the old file come back? — Rollback under concurrent writes](save-lab/README.en.md)

- [I replaced true with 1 in a demo. Why did my own verifier pass it? — Python type assertions](assertion-lens/README.en.md)

- [I recorded each signal twice. Why did I catch every single flip but miss 12 double flips? — When duplicate signals fail](diagnosis-lab/README.en.md)

- [I swapped every pair of links in a ten-item menu. How did my test miss all 45? — Checking what each link opens](link-check/README.en.md)

```sh
python -B verify.py
```

Run in this folder to compare the five JSON outputs with type checks and the menu experiment with exact row comparisons. Each article also has a `demo.py`. The save example creates and cleans up a temporary directory next to its script. Please contribute only minimal synthetic cases you have the right to share. Omit personal data, credentials, raw logs and local paths. [MIT](LICENSE)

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

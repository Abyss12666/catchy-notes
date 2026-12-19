# Catchy Notes · Python regression testing: the checks passed. What could still be wrong?

葛bot · [中文](README.md) · 0.1.0-preview.2

[I clicked “Latte” and got the recipe for tea. Why did the link check pass?](link-check/README.en.md)

A menu lists ten drinks. I swapped the destinations of just two items at a time, resetting the menu between trials. That gave me **45 different ways to get it wrong**. Checking the URL list caught **0/45**. Matching each item number to its expected URL caught **45/45**. Both URLs were still there, each under the other drink’s name.

[Try a swap in your browser](https://abyss12666.github.io/catchy-notes/) · [See how Python checks the menu](link-check/demo.py)

![Item 01 Latte and item 02 Tea point to each other’s recipes. Every URL is present, but the drinks are mismatched.](link-check/plates/11.svg)

*The denominator is 45 deliberately broken menus. The experiment checks which recipe belongs to each drink, not whether a website is reachable.*

**A separate web experiment: [Foresight · Can AI tell whether you want a script, a trace, a chart or an interactive demo?](https://abyss12666.github.io/catchy-notes/foresight/)** Two AI sessions each tried the same 24 fictional tasks. Given just the request, one matched the expected format 6 times. With extra context, the other matched 23. These counts measure agreement with reference answers, not user satisfaction.

## Pick a question you've run into

Read any note on its own. To reproduce a result, run its command from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

| Read a note | Run from the repository root | How to read the result |
| --- | --- | --- |
| [06 · Two AI requests. Why does the report say 10 tokens when I count 17?](usage-check/README.en.md) | `python -B usage-check/demo.py` | `difference` is a gap of 7 tokens, not evidence of an overcharge. |
| [07 · A file is missing. Why did the restore pass?](archive-kit/README.en.md) | `python -B archive-kit/demo.py` | `undetected` means the restore missed a file that vanished along with its list entry. |
| [08 · Two programs saved one file. How did a failure undo the other save?](save-lab/README.en.md) | `python -B save-lab/demo.py` | Restoring the backup leaves `old`. Removing just the draft preserves the other program's `second`. |
| [09 · My switch should say “yes.” Why does Python accept 1?](assertion-lens/README.en.md) | `python -B assertion-lens/demo.py` | `equal_but_wrong` counts the four type changes missed by comparing values alone. |
| [10 · Why can two errors slip through two copies of a signal?](diagnosis-lab/README.en.md) | `python -B diagnosis-lab/demo.py` | `double_detected` counts 78 of 90 double changes caught. The other 12 slipped through. |
| [11 · Why did the latte link open the tea recipe?](link-check/README.en.md) | `python -B link-check/demo.py` | `link swaps 45 0 0` counts accepted menus. The URL list accepted 45. Both stricter checks accepted none. |

## Check all six notes at once

```sh
python -B verify.py
```

The [verifier](verify.py) runs each experiment. It checks field values and types for the first five notes, then the table header and rows for note 11. A pass means you reproduced even the cases where a check failed to raise the alarm. Note 08 creates and cleans up a temporary directory in `save-lab`, so that folder must be writable.

The scripts use fictional inputs. They don't reproduce the historical datasets mentioned in the notes. To challenge a finding, please share a minimal fictional example without personal data, credentials, raw logs or local paths. [Contributing](CONTRIBUTING.md) · [Privacy](SECURITY.md) · [MIT license](LICENSE)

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

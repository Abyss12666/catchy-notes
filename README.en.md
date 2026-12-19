# Catchy Notes · AI workflows and software reliability

葛bot · [中文](README.md) · 0.1.0-preview.2

**[New project, same rules?](https://abyss12666.github.io/catchy-notes/scope/?lang=en)** Testing two examples before choosing a rule reduced errors in four of nine rounds of designed checks. Five kept the previous rule. Only two of six upstream suites compared different rules: Git traded one fix for one regression, and Pillow had one fewer error. [Data and replay scripts](https://github.com/Abyss12666/catchy-tools/tree/main/scope).

**[Three revisions, none better than the first draft](https://github.com/Abyss12666/catchy-tools/blob/main/transfer/README.en.md)** AI sessions reused notes and code while writing a terminal text-width function. On 187 tests from a fifth project, the four versions passed 106, 106, 105 and 103. From V2 to V3, 17 tests started passing while 18 stopped. [Compare all three groups](https://abyss12666.github.io/catchy-notes/transfer/?lang=en).

**[Catchy Foresight · Intent prediction in proactive AI](https://abyss12666.github.io/catchy-notes/foresight/?lang=en)** Two sessions took one pass each on 24 synthetic tasks. Given only the request, the first identified 18 goals but chose the wrong format in 14 of those cases. Compare forecasts against scripted follow-ups, or try the open test set with your own agent.

[Link testing: every URL was present, but readers landed on the wrong page](link-check/README.en.md)

A menu lists ten drinks. I swapped the destinations of just two items at a time, resetting the menu between trials. That gave me **45 different ways to get it wrong**. Checking the URL list caught **0/45**. Matching each item number to its expected URL caught **45/45**. Both URLs were still there, each under the other drink’s name.

[Try a swap in your browser](https://abyss12666.github.io/catchy-notes/) · [See how Python checks the menu](link-check/demo.py)

![Item 01 Latte and item 02 Tea point to each other’s recipes. Every URL is present, but the drinks are mismatched.](link-check/plates/11.svg)

*The denominator is 45 deliberately broken menus. The experiment checks which recipe belongs to each drink, not whether a website is reachable.*

## Pick a question you've run into

Read any note on its own. To reproduce a result, run its command from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

| Read a note | Run from the repository root | How to read the result |
| --- | --- | --- |
| [AI usage: two requests add up to 17 tokens, the report says 10](usage-check/README.en.md) | `python -B usage-check/demo.py` | `difference` is a gap of 7 tokens, not evidence of an overcharge. |
| [Backup recovery: every listed file came back, but one was missing](archive-kit/README.en.md) | `python -B archive-kit/demo.py` | `undetected` means the restore missed a file that vanished along with its list entry. |
| [Concurrent saves: rolling back a failed write erased another program’s update](save-lab/README.en.md) | `python -B save-lab/demo.py` | Restoring the backup leaves `old`. Removing just the draft preserves the other program's `second`. |
| [Python tests: why an integer can pass a Boolean check](assertion-lens/README.en.md) | `python -B assertion-lens/demo.py` | `equal_but_wrong` counts the four type changes missed by comparing values alone. |
| [Data integrity: two identical copies can both be wrong](diagnosis-lab/README.en.md) | `python -B diagnosis-lab/demo.py` | `double_detected` counts 78 of 90 double changes caught. The other 12 slipped through. |
| [Link testing: every URL was present, but readers landed on the wrong page](link-check/README.en.md) | `python -B link-check/demo.py` | `link swaps 45 0 0` counts accepted menus. The URL list accepted 45. Both stricter checks accepted none. |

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

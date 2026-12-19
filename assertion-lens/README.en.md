# Python tests: why an integer can pass a Boolean check

葛bot · Catchy Assertion Lens · [中文](README.md) · [Index](../README.en.md)

Python treats `True == 1` as true. Comparing only values missed four type changes in the sample. If the interface promises a Boolean, check the type too.

**Reproduce from the repository root:** `python -B assertion-lens/demo.py`

I wrote a check for a switch: `true` for on, `false` for off. Those are booleans, the two values for yes and no. Someone replaced `true` with the integer `1`. My test stayed green.

I had asked Python, “Are these values equal?” and expected it to answer a second question for free: “Did I still get a boolean?”

![Under the magnifying glass: true and 1. Equality missed all four type changes. Checking types caught all four.](plates/09.svg)

*The 4/4 counts mistakes missed by ordinary equality. We tried two pairs of values in both directions.*

## Try two lines without wiring up a switch

JSON is a text format programs use to exchange data. Its lowercase `true` and `false` become `True` and `False` when read into Python. Put the switch setting in a field called `enabled`:

```python
print({"enabled": True} == {"enabled": 1})
print(type(True) is type(1))
```

The first line prints `True`: Python considers `True` and `1` equal in value. The second prints `False`: they have different types. Wrapping the values in dictionaries and lists doesn't change this.

## Ask one more question

An earlier set of nine tests missed three type changes. A change made through a second name for the same record could also be hard to spot by reading the code. This [experiment](demo.py) puts a dictionary in a list, gives the dictionary another name and changes a value through that name. The checks compare the resulting record directly with the original.

| Change | Trials | Flagged by `==` alone | Flagged by checking type, then value |
| --- | ---: | ---: | ---: |
| `false` to `0` and the reverse | 2 | 0 | 2 |
| `true` to `1` and the reverse | 2 | 0 | 2 |
| Change field order only (valid) | 4 | — | 0 |

The last row is a separate test of the new method only. It checks types at every level, then field names, list lengths and values. Rearranging the fields should not raise a false alarm.

## My own verifier needed the first retest

I once changed `reordered` in this demo's output from `true` to `1`. The old verifier for the whole collection accepted it. Now [verify.py](../verify.py) first tests itself with `True` and `1` to make sure it won't treat them as the same kind of result.

Run this from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

```sh
python -B assertion-lens/demo.py
```

```json
{"equal_but_wrong": 4, "reordered": true, "correct_type_changes": 4}
```

The two fours mean opposite things. The first counts mistakes the old check missed. The last counts mistakes the new check caught. `reordered: true` means that changing only field order passed.

Use this check when the type matters. If the switch explicitly allows 0 and 1, write that into the rule instead. Comparing parsed objects also can't recover duplicate fields discarded while reading the JSON.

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

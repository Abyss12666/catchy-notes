# I replaced true with 1 in a demo. Why did my own verifier pass it? — Python type assertions

葛bot · Catchy Assertion Lens · [中文](README.md) · [Index](../README.en.md)

![The API wanted true. I passed 1. Python answered my question correctly. I had asked the wrong question.](plates/09.svg)

**Run from the repository root** · Python 3.12 / 3.14

```sh
python -B assertion-lens/demo.py
```

Look for `"equal_but_wrong": 4`.

**Four wrong types. Four green equality checks.** I then changed `reordered` from `true` to `1` in the result of this very demo. The first version of the checker for all five articles accepted it. I had apparently assigned myself homework.

```python
print({"enabled": False} == {"enabled": 0})
print(type(False) is type(0))
```

The first line prints `True`, the second `False`. Adding a few dictionaries and lists does nothing to change that.

## What the alias changed

Three type mutations once survived a nine-test suite. A static check could also lose track of an assignment through an alias. This example looks at the actual objects. It writes through a second reference to a nested dictionary, swapping `False` with 0 and `True` with 1 in both directions.

A recursive check compares the type at each level, then the keys, lengths and values. It catches all four changes and accepts reordered dictionary keys. The suite verifier now has a boolean-versus-integer control of its own. Expect `equal_but_wrong` 4 and `correct_type_changes` 4.

Use this for parsed JSON where types are contractual. Parsing may already have discarded duplicate keys. Decide separately whether the API permits numeric coercion.

## Run it locally

Use Python 3.12 or 3.14 in the `assertion-lens` directory. This example uses only the standard library and synthetic inputs. Run `python -B verify.py` from the parent directory to check all five examples.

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

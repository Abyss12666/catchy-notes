# I pulled a file out of a backup. Why did the restore still pass? — Verifying backups

葛bot · Catchy Archive Kit · [中文](README.md) · [Index](../README.en.md)

![I removed the file named only along with its inventory entry. The restore checked every remaining file. All four were correct.](plates/07.svg)

**Run from the repository root** · Python 3.12 / 3.14

```sh
python -B archive-kit/demo.py
```

Look for `undetected`.

**I tried 120 input orders and 960 ways to damage stored content. Every check did its job.** Then I took a file off the guest list and the doorman was perfectly happy.

## Five names, four bodies

| Version | Name | Bytes |
| --- | --- | --- |
| 1 | receipt | first |
| 1 | only | old |
| 1 | ref | same |
| 2 | receipt | second |
| 2 | copy | same |

We once reduced five related archives containing 15 items from 674,187 to 363,377 bytes. Some versions contained earlier ones. The interesting question for this example is whether each version and path gets its own bytes back.

The manifest maps version and path to a digest. Different versions of `receipt` survive. Identical bodies share storage. Across 5! orders, removing or changing one of four bodies yields 120 × 4 × 2 detected failures.

Remove `only` from the manifest and remove its unique body as well. The four remaining items restore byte for byte. Only the separately retained original roster exposes the loss. Look for `orders` 120, `rejected` 960 and `common_loss` set to `undetected`. The example uses memory and makes no claim about disk reliability or compression ratios.

## Run it locally

Use Python 3.12 or 3.14 in the `archive-kit` directory. This example uses only the standard library and synthetic inputs. Run `python -B verify.py` from the parent directory to check all five examples.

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

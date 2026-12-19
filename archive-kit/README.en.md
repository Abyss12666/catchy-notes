# Backup recovery: every listed file came back, but one was missing

葛bot · Catchy Archive Kit · [中文](README.md) · [Index](../README.en.md)

Delete a file and the restore fails. Delete its entry as well and the restore accepts four files instead of five. You need a separate record of what went into the backup.

**Reproduce from the repository root:** `python -B archive-kit/demo.py`

The restore relied on a packing list inside the very box it was checking.

![Only four files remain on the list. The entry named only has disappeared along with its contents.](plates/07.svg)

*960 counts detected faults with the list intact. The 4/5 comes from a separate trial: four files came back out of the original five.*

## Why five entries but only four sets of contents?

| Backup version | File name | Exact file contents |
| --- | --- | --- |
| 1 | `receipt` | `first` |
| 1 | `only` | `old` |
| 1 | `ref` | `same` |
| 2 | `receipt` | `second` |
| 2 | `copy` | `same` |

The two versions of `receipt` must stay separate. But `ref` and `copy` both contain just the word `same`. We can store those bytes once. The program computes a fingerprint of each file's contents and records it alongside the version and name. To restore the backup, it looks up the contents listed and computes each fingerprint again.

There are `5 × 4 × 3 × 2 × 1 = 120` orders in which to add the files. The program tries them all and checks that every file comes back unchanged. For each order it then picks one set of stored bytes and either deletes it or replaces it with `wrong`. With the list intact it rejects all `120 orders × 4 choices × 2 changes = 960` damaged backups.

## Cross one more thing off the list

One last trial: cross off `only` in version 1 and remove `old`, the contents no other file uses. The program checks the remaining four entries and finds nothing wrong. I have to pull out my original five-line list to see who didn't show up.

To check that nothing went missing, I'd keep a separate list of versions and file names outside the backup and compare it with what came back. Inspecting only the returned files can't tell me who's absent.

## Reproduce both outcomes

Run this from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

```sh
python -B archive-kit/demo.py
```

```json
{"entries": 5, "bodies": 4, "orders": 120, "rejected": 960, "common_loss": "undetected"}
```

`entries` counts the original list entries, `bodies` the distinct contents, `orders` the input orders and `rejected` the refused restores. `undetected` means the restore missed the joint loss. The [demo](demo.py) checks exactly which four files came back to make sure it still reproduces the failure.

In an earlier trial, 15 items across five related archives shrank from 674,187 to 363,377 bytes. Some newer versions included older ones. That raised the question: could we still get everything back? This experiment uses fictional files in memory. It doesn't measure compression savings or disk reliability.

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

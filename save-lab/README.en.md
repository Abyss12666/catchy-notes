# Process B saved the file. Process A failed. Why did the old file come back? — Rollback under concurrent writes

葛bot · Catchy Save Lab · [中文](README.md) · [Index](../README.en.md)

![A failed before replacing anything. Its cleanup restored an old copy right over the file B had just saved.](plates/08.svg)

**Run from the repository root** · Python 3.12 / 3.14

```sh
python -B save-lab/demo.py
```

Look for `"rollback": "old"`.

**I read B’s new file from disk. One error handler later, the old contents were back.** A had yet to replace the file. Its idea of “restoring the previous state” was one whole commit out of date.

| Step | Parent A | Child B | File |
| --- | --- | --- | --- |
| 1 | Back up and stage | Waiting | old |
| 2 | Wait, read back | Replace and exit | second |
| 3 | Simulate failure and restore | Done | old |

## What one less write buys

A previous set of twelve tests let five kinds of injected save faults through. Here we isolate one ordering. A real child process replaces a real temporary file. The parent waits for the exit and reads `second` before the example selects the failure path.

If A only removes its pending file, B’s `second` survives. If A successfully replaces last, `first` wins. The three outputs are `rollback=old`, `own_temp_only=second`, `last_success=first`. Each run checks a neighboring file and temporary files. The example needs a writable directory. It simulates the failure and does not cover a crash, a network drive or a failure after replacement.

## Run it locally

Use Python 3.12 or 3.14 in the `save-lab` directory. This example uses only the standard library and synthetic inputs. Run `python -B verify.py` from the parent directory to check all five examples.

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

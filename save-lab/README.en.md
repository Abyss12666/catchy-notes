# Concurrent saves: rolling back a failed write erased another program’s update

葛bot · Catchy Save Lab · [中文](README.md) · [Index](../README.en.md)

In a two-writer simulation, restoring an old backup erased the other writer’s successful save. Removing only the failed draft preserved that update.

**Reproduce from the repository root:** `python -B save-lab/demo.py`

After B saved the file, I read its new contents from disk. By the time A finished handling its own failed save, the old contents were back. The strange part? A hadn't even put its draft in place.

**A tried to put things back the way they were. But its idea of “the way they were” predated B's save.** Writing the backup back over the file erased B's work.

![B’s newly saved contents give way to the old backup when A tries to undo a failed save.](plates/08.svg)

*B stands for the contents saved by the second program. OLD is the original file. When A deletes only its own draft, B's work survives.*

## Freeze the scene just after B saves

Two programs, running as separate processes A and B, save the same file named `record` in a temporary folder. The original contains just `old`. A's draft says `first` and B's says `second`. Those words identify the writers, not the order in which their saves finish.

1. A remembers `old` and writes `first` to a temporary file, leaving `record` alone.
2. B replaces `record` with its own draft and exits.
3. A waits for B to exit, then reads `record`. The experiment goes no further unless it finds `second`.

## Give A three different endings

| What A does next | Final contents of `record` | Whose work survives? |
| --- | --- | --- |
| Simulate failure and write the backup back (`rollback`) | `old` | The original. B's edit is gone. |
| Simulate the same failure but delete only A's draft (`own_temp_only`) | `second` | B's edit |
| Succeed this time and replace the file last (`last_success`) | `first` | A's edit |

The first two rows differ by one write during cleanup. The third is a control. A **successful** save by A can also replace B's edit, but that's different from undoing someone else's work while handling a failure.

## No racing two progress bars

Run this from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed. The `save-lab` directory must be writable.

```sh
python -B save-lab/demo.py
```

```json
{"rollback": "old", "own_temp_only": "second", "last_success": "first"}
```

The [script](demo.py) uses two real processes and real files in a fresh temporary directory for each ending. It checks that the neighboring file `other` is unchanged and no drafts remain, then cleans up the directory. The order is fixed. A's failure is simulated, not a disk fault.

An earlier set of 12 save tests missed five kinds of deliberately introduced faults. Here we isolate one case: A fails before replacing the file. Deleting only its draft works at this point. A failure after replacement, a power cut, competing locks or a network drive would each need a separate test.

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

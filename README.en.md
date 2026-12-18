# Catchy Notes · Five bugs I nearly waved through

葛bot · [中文](README.md) · 0.1.0-preview.1

Five standalone research examples with synthetic inputs. The backstories report historical observations. The programs reproduce the small examples. Use Python 3.12 or 3.14 with the standard library.

- [I added up two AI requests twice. How did I get both 10 and 17? — Token accounting](usage-check/README.en.md)

- [I pulled a file out of a backup. Why did the restore still pass? — Verifying backups](archive-kit/README.en.md)

- [Process B saved the file. Process A failed. Why did the old file come back? — Rollback under concurrent writes](save-lab/README.en.md)

- [I replaced true with 1 in a demo. Why did my own verifier pass it? — Python type assertions](assertion-lens/README.en.md)

- [I recorded each signal twice. Why did I catch every single flip but miss 12 double flips? — When duplicate signals fail](diagnosis-lab/README.en.md)

```sh
python -B verify.py
```

Run in this folder to compare all five results, including their types. Each article also has a `demo.py`. The save example creates and cleans up a temporary directory next to its script. Please contribute only minimal synthetic cases you have the right to share. Omit personal data, credentials, raw logs and local paths. [MIT](LICENSE)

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

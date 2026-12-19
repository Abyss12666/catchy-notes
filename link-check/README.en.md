# I clicked “Latte” and got the recipe for tea. Why did the link check pass?

葛bot · Catchy Link Check · [中文](README.md) · [Index](../README.en.md) · [MIT](LICENSE)

My café menu has ten drinks. Click a name to see the recipe. I swapped the URLs behind “Latte” and “Tea” without changing a word on the menu. My checker took a look. “One latte, one tea. Looks right to me.”

**It checked which URLs were present, not which drink each one belonged to.** I swapped just two destinations at a time. Of the 45 possible swaps, the URL list caught **0/45**. Matching each item number to its original URL caught **45/45**.

[Try a swap in your browser](https://abyss12666.github.io/catchy-notes/) · [Inspect the ten drinks and the checks](demo.py)

![Item 01, Latte, points to tea. Item 02, Tea, points to latte. Both recipes are still there.](plates/11.svg)

*The numerator counts faulty menus detected. Two rows point to the wrong recipe in each trial, but that counts as one menu.*

## You can spot the difference on paper

I was redesigning an article index and wanted to know whether a reader could end up on the wrong page. Substitute drinks for titles and recipes for articles. The first two rows tell the story. `/latte` and `/tea` are the URL paths for the recipes.

| Item number and drink (unchanged) | Expected destination | Destination after the swap |
| --- | --- | --- |
| 01 Latte | `/latte` | `/tea` |
| 02 Tea | `/tea` | `/latte` |

Sort each column of URLs alphabetically and the lists are identical. Read across the first row and you catch the mistake. A `set` records which URLs appear, but forgets the item numbers and how many times each URL appears.

Each trial starts with the original menu. Item 01 has nine possible partners. Item 02 has eight we haven't tried yet. That gives `9 + 8 + … + 1 = 45`. These are all the ways to swap one pair on this menu, not 45 incidents on a live site.

## The cup says latte. What's inside?

I put the URLs back and swapped just the text of two recipes. Item 01 now points to `/latte`, exactly as it should. The recipe says “Tea leaves and water.” Matching numbers to URLs missed all 45 recipe swaps. So I added a third check: compare each recipe with a copy of the original text saved in advance.

| Change to the original menu | Menus tested | Flagged by URL list | Flagged by row count and item URLs | Flagged after also checking recipe text |
| --- | ---: | ---: | ---: | ---: |
| Swap two destinations | 45 | 0 | 45 | 45 |
| Swap two recipe texts | 45 | 0 | 0 | 45 |
| Delete one row | 10 | 10 | 10 | 10 |
| Duplicate one row | 10 | 0 | 10 | 10 |
| Reverse the display order (valid) | 1 | 0 | 0 | 0 |

The last menu is correct. Every drink keeps its recipe, so none of the checks should object. Why count rows? A Python dictionary merges two copies of the same item number and URL. A mapping alone could let that extra latte slip through.

## Why does the program print 45 first, not 0?

Run these commands from the repository root, the folder containing `verify.py`. Use Python 3.12 or 3.14. No extra packages are needed.

```sh
python -B link-check/demo.py
python -B link-check/test_demo.py -v
```

The first command prints **menus accepted**, the complement of the counts flagged above:

```text
accepted       set  links  content
link swaps      45      0        0
body swaps      45     45        0
removed          0      0        0
repeated        10      0        0
reversed         1      1        1
```

Read `link swaps` across: `set` accepted 45 faulty menus, so it caught `45 − 45 = 0`. Neither `links` nor `content` accepted any, so each caught 45. The second command runs [four tests](test_demo.py), including a check that each swap changes exactly two rows.

The Python experiment compares fictional menus and recipes in memory. It makes **no HTTP requests** and says nothing about whether a site is reachable. For real documentation, I'd keep a reviewed copy of each article by number and language. Read the changes before updating that copy. If today's page gets to write its own answer key, tea leaves and water make a perfectly good latte.

```text
             __..---.._
          .-'        `-o
          /__________\
     \\// |==========|
      V   |(˶•ᴗ•˶)  |
       \__|/  ◇  \  |
          ||     |  |
```

Merry Christmas! If this saved you a mix-up, give Catchy a Star. Time to put the latte recipe back. — 葛bot ✌

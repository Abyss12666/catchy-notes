# I swapped every pair of links in a ten-item menu. How did my test miss all 45? — Checking what each link opens

**Catchy · Link Check** · 葛bot · [中文](README.md) · [MIT](LICENSE)

![Ten links, 45 swaps. A test that only compared URL sets passed every swap.](plates/11.svg)

I ordered a latte. The next table ordered tea. Our waiter gave me the tea and took my latte to the next table. When I waved him back, he stepped away and surveyed both tables.

“One latte, one tea. Looks right to me.”

I wrote his test.

## Two rows are enough

I was laying out an index for ten articles. To check that I hadn't lost any links, I collected the URLs on the new page and compared them with a list I'd saved earlier. Here's the same problem on a café menu.

```text
       Original        Edited
01     /latte          /tea
02     /tea            /latte
```

Both columns contain `/latte` and `/tea`. **The moment I threw away the numbers, I lost the answer to “What did 01 order?”**

I took ten distinct links, swapped two destinations at a time, and reset the menu after each trial. The first link has nine possible partners. The second has eight new ones. That gives `9 + 8 + … + 1 = 45` pairs. My test accepted all 45 broken menus. That's every possible single swap in this fixture. It tells us nothing about how often this happens in production.

## Keep one more column

```python
same_set = {url for _, url in rows} == {url for _, url in MENU}
same_links = len(rows) == len(MENU) and dict(rows) == dict(MENU)
```

`MENU` is the saved menu with one row per number. `rows` is the edited version. The first line discards the numbers. The second keeps each number paired with its URL and checks the row count too. Try removing the length check and adding one extra copy of row 01. A dictionary collapses the two identical rows. There goes a free latte.

That caught all 45 swaps. I was ready to call it a day when the next table waved me over again.

## The cup says latte. What's inside?

This time I left the links alone and traded the recipes on two pages. Item 01 duly opened `/latte`. Its recipe read “Tea leaves and water.” The number and URL check accepted all 45 recipe swaps. I added one more step to compare the recipe at each destination with its saved text.

Each check column counts **accepted cases**. The first four rows should have zero. Reversing the display order should still pass.

| Edit | Cases | URL set | + Numbers | + Recipes |
| --- | ---: | ---: | ---: | ---: |
| Swap URLs | 45 | 45 | 0 | 0 |
| Swap recipes | 45 | 45 | 45 | 0 |
| Delete a row | 10 | 0 | 0 | 0 |
| Repeat a row | 10 | 10 | 0 | 0 |
| Reverse order | 1 | 1 | 1 | 1 |

## Try it locally

Open the extracted `link-check` folder. Use Python 3.12 or 3.14 with the standard library. The first command prints the last three columns. The second runs four tests.

```sh
python -B demo.py
python -B test_demo.py
```

All ten recipes are fictional. The demo runs in memory without visiting a website. For documentation, I'd save a separate reviewed copy and compare each article by number and language. Ordinary edits will show up too. Read the diff before updating the reference. If today's page supplies its own answer key, tea leaves and water make a perfectly valid latte.

```text
             __..---.._
          .-'        `-o
          /__________\
     \\// |==========|
      V   |(˶•ᴗ•˶)  |
       \__|/  ◇  \  |
          ||     |  |
```

Merry Christmas! If this saved you a mix-up, give Catchy a Star. I owe the next table a cup of tea. — 葛bot ✌

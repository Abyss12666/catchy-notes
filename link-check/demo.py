"""Run with python -B demo.py. All menu entries and recipes are fictional."""
from itertools import combinations

MENU = [('01', '/latte'), ('02', '/tea'), ('03', '/espresso'), ('04', '/mocha'),
        ('05', '/cocoa'), ('06', '/water'), ('07', '/cola'), ('08', '/lemonade'),
        ('09', '/milk'), ('10', '/juice')]
PAGES = {'/latte': 'Espresso and milk', '/tea': 'Tea leaves and water',
         '/espresso': 'One shot', '/mocha': 'Espresso and chocolate',
         '/cocoa': 'Milk and cocoa', '/water': 'Ice and water',
         '/cola': 'Cola and ice', '/lemonade': 'Lemon and soda',
         '/milk': 'Steamed milk', '/juice': 'Pressed oranges'}


def swap(rows, i, j):
    """Exchange values only. Leave labels and the original rows intact."""
    changed = rows.copy()
    a, x = rows[i]
    b, y = rows[j]
    changed[i], changed[j] = (a, y), (b, x)
    return changed


def check(rows, pages):
    """Compare a sample against the original menu and recipes."""
    same_set = {url for _, url in rows} == {url for _, url in MENU}
    same_links = len(rows) == len(MENU) and dict(rows) == dict(MENU)
    same_content = same_links and all(pages.get(url) == PAGES[url] for _, url in MENU)
    return same_set, same_links, same_content


def experiment():
    """Count acceptances by each check, including the valid reversed menu."""
    pairs = list(combinations(range(len(MENU)), 2))
    pages = list(PAGES.items())
    cases = {
        'link swaps': [check(swap(MENU, i, j), PAGES) for i, j in pairs],
        'body swaps': [check(MENU, dict(swap(pages, i, j))) for i, j in pairs],
        'removed': [check(MENU[:i] + MENU[i+1:], PAGES) for i in range(len(MENU))],
        'repeated': [check(MENU + [row], PAGES) for row in MENU],
        'reversed': [check(MENU[::-1], PAGES)],
    }
    return {name: tuple(map(sum, zip(*results))) for name, results in cases.items()}


if __name__ == '__main__':
    print('accepted       set  links  content')
    for name, (targets, links, content) in experiment().items():
        print(f'{name:13} {targets:4} {links:6} {content:8}')

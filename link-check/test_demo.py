import unittest
from itertools import combinations

from demo import MENU, PAGES, check, experiment, swap


class MenuChecks(unittest.TestCase):
    def test_smallest_example(self):
        self.assertEqual(MENU[:2], [('01', '/latte'), ('02', '/tea')])
        self.assertEqual(swap(MENU, 0, 1)[:2], [('01', '/tea'), ('02', '/latte')])
        self.assertEqual(check(swap(MENU, 0, 1), PAGES), (True, False, False))

    def test_every_exchange(self):
        self.assertEqual(len(set(dict(MENU).values())), 10)
        for a, b in combinations(range(10), 2):
            other = swap(MENU, a, b)
            self.assertEqual(sum(x != y for x, y in zip(MENU, other)), 2)
            self.assertEqual(check(other, PAGES), (True, False, False))
            self.assertEqual(check(MENU, dict(swap(list(PAGES.items()), a, b))),
                             (True, True, False))

    def test_control_cases(self):
        self.assertEqual(check(MENU[::-1], PAGES), (True, True, True))
        for i in range(10):
            self.assertEqual(check(MENU[:i] + MENU[i+1:], PAGES), (False, False, False))
            self.assertEqual(check(MENU + [MENU[i]], PAGES), (True, False, False))
        self.assertEqual(check(MENU, {}), (True, True, False))

    def test_experiment_counts(self):
        self.assertEqual(experiment(), {'link swaps': (45, 0, 0), 'body swaps': (45, 45, 0),
                                        'removed': (0, 0, 0), 'repeated': (10, 0, 0),
                                        'reversed': (1, 1, 1)})


if __name__ == '__main__':
    unittest.main()

"""Execute all five independent examples with their fixed expected results."""
import json
from pathlib import Path
import subprocess
import sys

EXPECTED = {
    'usage-check': dict(reported=10, components=17, difference=7, orders=3, unlinked='unknown'),
    'archive-kit': dict(entries=5, bodies=4, orders=120, rejected=960, common_loss='undetected'),
    'save-lab': dict(rollback='old', own_temp_only='second', last_success='first'),
    'assertion-lens': dict(equal_but_wrong=4, reordered=True, correct_type_changes=4),
    'diagnosis-lab': dict(single_detected=36, single_total=36, double_detected=78, double_total=90),
}


def exact(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(exact(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(exact(x, y) for x, y in zip(a, b))
    return a == b


if exact({'row': [True]}, {'row': [1]}):
    raise SystemExit('Type mismatch accepted')

for name, expected in EXPECTED.items():
    raw = subprocess.check_output([sys.executable, '-I', '-S', '-B', 'demo.py'],
                                  cwd=Path(__file__).resolve().parent/name, timeout=45)
    if not exact(json.loads(raw), expected):
        raise SystemExit('Unexpected output in ' + name)
    print(name, raw.decode('utf8').strip())

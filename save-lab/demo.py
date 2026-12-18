import json
import subprocess
from pathlib import Path
import sys
import tempfile


def exercise(mode):
    with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as tmp:
        root = Path(tmp)
        target = root / 'record'
        target.write_bytes(b'old')
        guard = root / 'other'
        guard.write_bytes(b'unchanged')
        backup = target.read_bytes()
        pending = root / 'first.tmp'
        pending.write_bytes(b'first')
        code = "from pathlib import Path; p=Path('second.tmp'); p.write_bytes(b'second'); p.replace('record')"
        subprocess.run([sys.executable,'-B','-I','-S','-c',code],
                       cwd=root, timeout=10, check=True)
        if target.read_bytes() != b'second':
            raise RuntimeError('Second process did not commit')
        if mode == 'last_success':
            pending.replace(target)
        else:
            # Only this simulated failure takes the rollback path.
            if mode == 'rollback':
                target.write_bytes(backup)
            pending.unlink()
        if guard.read_bytes()!=b'unchanged' or set(root.iterdir()) != {target,guard}:
            raise RuntimeError('Unexpected change to other files')
        return target.read_text('ascii')


if __name__ == '__main__':
    print(json.dumps({k:exercise(k) for k in ['rollback','own_temp_only','last_success']}))

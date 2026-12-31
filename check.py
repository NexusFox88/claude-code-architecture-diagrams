"""Rebuild the browser plates and verify the two edits and SQL examples offline."""
import cases
import json
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"


def run(*args):
    subprocess.run(args, cwd=ROOT, check=True, timeout=120)


def check_sql():
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE orders(id INTEGER PRIMARY KEY,total INTEGER);
    CREATE TABLE items(order_id INTEGER,sku TEXT);
    INSERT INTO orders VALUES (41,30),(42,30),(43,12);
    INSERT INTO items VALUES (41,'tea'),(41,'tea'),(42,'tea'),(43,'cake');
    """)
    for q in json.loads((DOCS / "queries.json").read_text()):
        result = db.execute(q['sql']).fetchone()[0]
        if result != q['total']:
            raise ValueError(q)
        print(q['name'], result)


def build():
    run(sys.executable, 'docs/cloud/replay.py')
    office = DOCS / "office"
    def verify(name):
        return subprocess.run(['isotopo', 'verify', office / 'before.isotopo.json',
                               office / (name + '.isotopo.json'), '--expect', office / 'ticket.json'],
                              timeout=30).returncode
    if verify('office-network') != 0 or verify('wrong') != 1:
        raise ValueError("Cable ticket must accept only the requested connection")
    check_sql()
    cases.render('--write' in sys.argv)
    for source in sorted(DOCS.glob('*/*.isotopo.json')):
        if source.name.startswith("wrong."):
            continue
        for view in ('iso', 'top'):
            with tempfile.TemporaryDirectory() as tmp:
                run('isotopo', 'render', '--projection', view, source, tmp)
                plate = source.with_name(source.name.split('.')[0] + '-' + view + '.svg')
                svg = (Path(tmp) / "topology.svg").read_bytes()
                if '--write' in sys.argv:
                    plate.write_bytes(svg)
                elif plate.read_bytes() != svg:
                    raise ValueError(f"Stale plate: {plate}. Rebuild with python3 check.py --write")


if __name__ == '__main__':
    build()

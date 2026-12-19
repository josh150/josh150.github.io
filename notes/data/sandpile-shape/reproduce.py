"""Compile the accompanying C source and compare exact counts with the record.

Python standard library and a C compiler required. Default: the five R=64 cases.
Use --radii 64 1024 for the note's table, or --all for all 45 recorded cases.
"""
import argparse
import csv
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radii', type=int, nargs='+', default=[64])
    parser.add_argument('--all', action='store_true')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    with (here / 'recorded-counts.tsv').open() as source:
        rows = list(csv.DictReader(source, delimiter='\t'))
    available = {int(r['name'].split('_R')[1].split('_')[0]) for r in rows}
    if not args.all and not set(args.radii) <= available:
        parser.error('available radii: ' + ', '.join(map(str, sorted(available))))
    selected = [r for r in rows if args.all or
                int(r['name'].split('_R')[1].split('_')[0]) in args.radii]
    fields = list(rows[0])
    writer = csv.DictWriter(sys.stdout, fieldnames=fields, delimiter='\t',
                            lineterminator='\n')
    writer.writeheader()
    with tempfile.TemporaryDirectory(prefix='sandpile-note-') as temp:
        binary = str(Path(temp) / 'sandpile')
        subprocess.run(shlex.split(os.environ.get('CC', 'cc')) +
                       ['-O3', '-std=gnu11', str(here / 'sandpile.c'), '-lm',
                        '-o', binary], check=True)
        env = os.environ.copy()
        # These optional study controls must not change the note's masks.
        for key in ('RAW', 'CX', 'CY', 'RF', 'TAG'):
            env.pop(key, None)
        env['NOPGM'] = '1'
        for expected in selected:
            name = expected['name']
            radius = name.split('_R')[1].split('_')[0]
            shape = (['disk', radius, '0'] if name.startswith('disk') else
                     ['poly', name.split('_')[0][4:], radius, '0'])
            line = subprocess.check_output([binary] + shape + [temp], env=env,
                                           text=True).strip().split('\t')
            actual = {'name': line[0], **dict(s.split('=', 1) for s in line[1:])}
            for field in fields:
                if actual[field] != expected[field]:
                    raise RuntimeError(f'{name}: {field}: '
                                       f'{actual[field]} != {expected[field]}')
            writer.writerow({k: actual[k] for k in fields})
            sys.stdout.flush()


if __name__ == '__main__':
    main()

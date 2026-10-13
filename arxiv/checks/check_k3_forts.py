#!/usr/bin/env python3
"""Audit the six Lean data files without invoking Lean.
Usage: python3 check_k3_forts.py /path/to/trureturing-checkout
Reads the pinned revision with git show; uses only the Python standard library.
"""
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys

REV = '7ee4c64c220445cb8c8a3c304466dc47d39522a3'
BASE = 'D5/S3/Combinatorics/GeneralizedPetersen/'

def main():
    checkout = Path(sys.argv[1]).resolve()
    n = 13
    adj = [{(i-1)%n, (i+1)%n, n+i} for i in range(n)]
    adj += [{i, n+(i-3)%n, n+(i+3)%n} for i in range(n)]
    masks = [sum(1 << v for v in a) for a in adj]
    anchors = [(0,13),(0,1),(0,12),(13,0),(13,16),(13,23)]
    output = []
    for part, (source, target) in enumerate(anchors, 1):
        name = BASE+f'ZeroForcingThreeFortData{part}.lean'
        raw = subprocess.run(['git','-C',str(checkout),'show',f'{REV}:{name}'],
                             capture_output=True, check=True).stdout
        rows = [tuple(map(int, pair)) for pair in re.findall(rb'\((\d+), (\d+)\)',raw)]
        required = {source} | (adj[source]-{target})
        available = sorted(set(range(26))-required-{target})
        expected = {sum(1 << v for v in required | set(t))
                    for t in itertools.combinations(available, 4)}
        assert len(rows) == len(expected) == 7315
        assert {s for s,f in rows} == expected
        for s,f in rows:
            assert 0 < f < 1 << 26 and not s & f
            assert all((m & f).bit_count() != 1 for v,m in enumerate(masks)
                       if not (f >> v) & 1)
        output.append({'file':name, 'sha256':hashlib.sha256(raw).hexdigest(),
                       'candidates':len(rows), 'all_forts_valid':True,
                       'complete_anchor_coverage':True})
    print(json.dumps({'revision':REV,'total_rows':sum(r['candidates'] for r in output),
                      'lean_invoked':False,'families':output},indent=2))

if __name__ == '__main__':
    main()

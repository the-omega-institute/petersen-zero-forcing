#!/usr/bin/env python3
"""Package main.tex, then compile the actual archive in an empty temp directory.
Standard library only; needs cc, pdflatex, and pdftotext on PATH. Sequential execution.
"""
from pathlib import Path
import gzip
import hashlib
import io
import json
import os
import platform
import resource
import shutil
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    source = (ROOT / 'main.tex').read_bytes()
    payload = {'main.tex': source}
    for name in ('check_k3.c', 'k3-check.log', 'checker-provenance.json',
                 'lean-provenance.md', 'lean-source-correspondence.json',
                 'lean-historical-current-excerpt.log'):
        payload['anc/' + name] = (ROOT / 'checks' / name).read_bytes()
    (ROOT / 'SOURCE-MANIFEST.sha256').write_text(
        ''.join(f'{sha(data)}  {name}\n' for name, data in payload.items()))
    archive = ROOT / 'arxiv-source.tar.gz'
    with archive.open('wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as zipped:
            with tarfile.open(fileobj=zipped, mode='w') as tar:
                for name, data in payload.items():
                    entry = tarfile.TarInfo(name)
                    entry.size, entry.mode, entry.mtime = len(data), 0o644, 0
                    tar.addfile(entry, io.BytesIO(data))
    with tempfile.TemporaryDirectory(prefix='petersen-arxiv-clean-') as temp:
        work = Path(temp)
        with tarfile.open(archive) as tar:
            assert tar.getnames() == list(payload)
            for name, data in payload.items():
                target = work / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(tar.extractfile(name).read())
                assert target.read_bytes() == data
        assert (work / 'main.tex').read_bytes() == source
        subprocess.run(['cc', '-O2', '-std=c99', '-Wall', '-Wextra',
                        'anc/check_k3.c', '-o', 'check_k3'], cwd=work, check=True)
        checked = subprocess.run([str(work / 'check_k3')], cwd=work,
                                 capture_output=True, text=True, check=True)
        normalize = lambda text: '\n'.join(line.rstrip() for line in text.splitlines())
        assert normalize(checked.stdout) == normalize(payload['anc/k3-check.log'].decode())
        env = os.environ.copy()
        env['TEXINPUTS'] = '.:'
        env['openin_any'] = 'p'
        env['SOURCE_DATE_EPOCH'] = '1791936000'  # 2026-10-14 UTC
        for attempt in range(1, 4):
            run = subprocess.run(['pdflatex', '-interaction=nonstopmode',
                '-halt-on-error', '-no-shell-escape', '-recorder', 'main.tex'],
                cwd=work, env=env, capture_output=True, text=True)
            if run.returncode:
                raise RuntimeError(f'pdflatex pass {attempt}:\n{run.stdout[-6000:]}')
        log = (work / 'main.log').read_text()
        problems = [line for line in log.splitlines()
                    if any(x in line for x in ('Warning:', 'Overfull', 'Underfull', 'Missing character:'))]
        if problems:
            raise RuntimeError('\n'.join(problems))
        # Every non-system relative input must come from the extracted source or
        # this build's auxiliary files; there is no repository input path.
        inputs = sorted({line[6:] for line in (work / 'main.fls').read_text().splitlines()
                         if line.startswith('INPUT ')})
        assert not any(str(ROOT) in name for name in inputs)
        shutil.copyfile(work / 'main.pdf', ROOT / 'preprint.pdf')
        subprocess.run(['pdftotext', '-layout', str(work / 'main.pdf'),
                        str(work / 'main.txt')], check=True)
        extracted = (work / 'main.txt').read_text()
        assert '??' not in extracted
        for expected in ('ARNAV KRISHNAN', 'HAOBO MA', 'WENLIN ZHANG',
                         '0009-0008-4944-977X', '0009-0005-2414-7968'):
            assert expected in extracted, expected
        peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
        if platform.system() != 'Darwin':
            peak *= 1024
        assert peak < 2_000_000_000, peak
        record = {
            'archive_members': list(payload),
            'archive_member_sha256': {name: sha(data) for name, data in payload.items()},
            'extracted_c_checker_output_matches': True,
            'main_tex_sha256': sha(source),
            'archive_sha256': sha(archive.read_bytes()),
            'pdf_sha256': sha((ROOT / 'preprint.pdf').read_bytes()),
            'pdf_text_sha256': sha(extracted.encode()),
            'pages': extracted.count('\f'),
            'pdflatex_passes': 3,
            'final_log_warnings_or_bad_boxes': problems,
            'isolated_extraction_compiled': True,
            'shell_escape': False,
            'parallel_jobs': 1,
            'peak_child_rss_bytes': peak,
            'engine': subprocess.run(['pdflatex', '--version'], capture_output=True,
                text=True, check=True).stdout.splitlines()[0],
        }
        (ROOT / 'checks' / 'build-validation.json').write_text(json.dumps(record, indent=2)+'\n')
        print(json.dumps(record, indent=2))

if __name__ == '__main__':
    main()

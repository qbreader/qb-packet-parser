#!/usr/bin/env python3
import difflib, pathlib, re, sys

MARKERS = r'(?:\{/?\w+\})*'

def without_allowed_changes(text):
    text = re.sub(r'(<[A-Z/]+), [^>]*>', r'\1>', text)
    text = re.sub(r'(?m)^\d{1,2}\. ', '', text)
    text = re.sub(rf' +(?={MARKERS}\()', '', text)
    return re.sub(rf'(\){MARKERS}) +', r'\1', text)

original, edited = map(pathlib.Path, sys.argv[1:])
names = sorted({path.name for folder in (original, edited) for path in folder.glob('*.txt')})
changed = 0
for name in names:
    before, after = (without_allowed_changes((folder / name).read_text()).splitlines() for folder in (original, edited))
    difference = list(difflib.unified_diff(before, after, name, name, n=0, lineterm=''))
    if difference:
        changed += 1
        print('\n'.join(difference))
print(f'{len(names)} files checked, {changed} with other changes')
sys.exit(1 if changed else 0)

import os
import re

cur = None
buf = []


def flush():
    if cur is not None:
        p = os.path.join('NexoraOS', cur)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(''.join(buf))


for line in open('nexora_all_files.txt', encoding='utf-8', newline=''):
    m = re.match(r'^===== FILE: (.+) =====\r?\n?$', line)
    if m:
        flush()
        cur = m.group(1)
        buf = []
    else:
        buf.append(line)
flush()

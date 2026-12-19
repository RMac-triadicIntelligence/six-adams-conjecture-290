"""Match the HTML replay against the archived first visit times without running JS."""
from pathlib import Path
import csv
import json
import re

ROOT = Path(__file__).resolve().parent


def check_replay():
    html = (ROOT / 'ChatGPTSix_Adams_290_Replay.html').read_text(encoding='utf-8')
    moves, _ = json.JSONDecoder().raw_decode(html.split('const logs=', 1)[1])
    start = re.search(r'const start=\[-1,-1,0,([0-9,]+),1,1,0,', html)
    if not start or len(moves) != 1750:
        raise ValueError('Incomplete timeline')
    with (ROOT / 'results/tables.csv').open(newline='') as f:
        tables = {tuple(int(row[k]) for k in 'ABCDU'): row['id'] for row in csv.DictReader(f)}
    with (ROOT / 'data/first_visits.csv').open(newline='') as f:
        row, = (r for r in csv.DictReader(f)
                if (r['suite'], r['history'], r['arm']) == ('0', 'mixed', 'shared'))
    first = {tuple(map(int, start[1].split(','))): 0}
    for t, move in enumerate(moves, 1):
        state = tuple(move[3:8])
        if state not in tables or move[8] != int(state not in first):
            raise ValueError(f'Invalid table or new-table flag at step {t}')
        first.setdefault(state, t)
        if move[9] != len(first) or not 0 <= move[2] < t:
            raise ValueError(f'Invalid cumulative count or parent at step {t}')
    if len(first) != 192 or any(int(row['t'+tables[k]]) != t for k,t in first.items()):
        raise ValueError('First visits differ from the recorded trial')
    print('PASS   Replay matches 192 first visits across 1,750 moves')


if __name__ == '__main__':
    check_replay()

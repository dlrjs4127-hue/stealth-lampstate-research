"""Verify the previous-ITS roll-up using anonymous camera counters; no video or third-party packages needed."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEYS = ('img', 'veh', 'ev_v1', 'ev_F', 'neg', 'fire_v1', 'fire_F')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=ROOT / 'results' / 'prev_validate_camera_counts.json')
    parser.add_argument('--summary', type=Path, default=ROOT / 'results' / 'prev_validate_summary.json')
    args = parser.parse_args()
    records = json.loads(args.inputs.read_text(encoding='utf-8'))['counts']
    expected = json.loads(args.summary.read_text(encoding='utf-8'))
    if len({row['camera_id'] for row in records}) != len(records) or len(records) != expected['cameras']:
        raise SystemExit('Camera count mismatch or duplicate ID')
    for row in records:
        if any(not isinstance(row[k], int) or row[k] < 0 for k in KEYS):
            raise SystemExit('Invalid event counter')
        if any(row[key] > row[den] for key, den in (
            ('ev_v1','veh'), ('ev_F','veh'), ('fire_v1','neg'), ('fire_F','neg')
        )):
            raise SystemExit('Counter exceeds its denominator')
    totals = {k: sum(row[k] for row in records) for k in KEYS}
    observed = {'frames': totals['img'], 'vehicle_boxes': totals['veh'], 'negative_regions': totals['neg']}
    for name in ('v1', 'F'):
        observed[name] = {
            'evidence_boxes': totals[f'ev_{name}'], 'negative_fires': totals[f'fire_{name}'],
            'negative_fire_rate_pct': round(100 * totals[f'fire_{name}'] / totals['neg'], 2),
        }
    if not all(expected[k] == value for k, value in observed.items()):
        raise SystemExit('Summary differs from the saved camera counters')
    print(json.dumps(observed, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

"""Read-only local project checks. These do not approve gates or run agents."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    '00_Project_Overview.md', '01_Market_Intelligence.md',
    '01a_Waves_Current_Audit.md', '01b_Market_Research_Log.md',
    '02_Competitor_Database.md', '02a_Competitor_Digital_Audits.md',
    '02b_Competitor_Brand_Audits.md', '02c_Competitor_Link_Index.md',
    '03_Differentiation_Strategy.md', '04_Brand_System.md',
    '04a_Competitor_Visual_Map.md', '05_Digital_Product.md',
    '06_Content_System.md', '07_Social_Media_System.md',
    '08_Automation_Workflows.md', '09_Reporting_KPIs.md',
    '10_Decision_Log.md', '11_Open_Questions.md',
]


def check(root=ROOT):
    errors = []
    for name in REQUIRED + ['AGENTS.md', 'CLAUDE.md']:
        if not (root / name).is_file():
            errors.append(f'Missing {name}')
    if all((root / n).is_file() for n in ['AGENTS.md', 'CLAUDE.md']):
        if (root / 'AGENTS.md').read_bytes() != (root / 'CLAUDE.md').read_bytes():
            errors.append('AGENTS.md / CLAUDE.md drift')
    for manifest in (root / 'History').rglob('manifest.csv'):
        with manifest.open(encoding='utf-8', newline='') as stream:
            reader = csv.DictReader(stream)
            fields = {'url', 'capture_date', 'method', 'content_hash', 'path', 'status', 'reason'}
            if not fields.issubset(reader.fieldnames or []):
                errors.append(f'Invalid manifest schema: {manifest}')
                continue
            for row in reader:
                target = (root / row['path']).resolve()
                if row['status'] in ('NOTE', 'CAPTURED'):
                    if not target.is_relative_to(root.resolve()):
                        errors.append(f'Archive path escapes workspace: {row["path"]}')
                    elif not target.is_file():
                        errors.append(f'Missing archive: {row["path"]}')
                    elif hashlib.sha256(target.read_bytes()).hexdigest() != row['content_hash']:
                        errors.append(f'Hash mismatch: {row["path"]}')
                elif row['status'] in ('BLOCKED', 'DEAD'):
                    if not row['reason'].strip():
                        errors.append(f'Missing restriction reason: {row["url"]}')
                else:
                    errors.append(f'Invalid archive status: {row["status"]}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['status', 'check', 'gate'])
    args = parser.parse_args()
    if args.command == 'check':
        errors = check()
        print('\n'.join(errors) if errors else 'PASS: local files, rules mirror and recorded archive hashes. Research completeness not assessed.')
        return int(bool(errors))
    state = json.loads((ROOT / 'specs/phase-1/state.json').read_text(encoding='utf-8'))
    if args.command == 'status':
        print(f'Phase: {state["phase"]}\nMilestone: {state["milestone"]}')
        print('Priority competitors: ' + ', '.join(state['priority_competitors']))
        print('Next: expand evidence and resolve venue intake; see 11_Open_Questions.md.')
        return 0
    print('G1 NOT APPROVED — this command cannot approve a phase gate.')
    for name, complete in state['g1'].items():
        print(f'  {name}: {"reported complete; evidence review required" if complete else "pending"}')
    print('Human approval and cross-provider review must be recorded with evidence.')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())

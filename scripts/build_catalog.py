#!/usr/bin/env python3
"""Build the README skill catalog and team pack tables, and fail on catalog or pack drift."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- skill-catalog:begin -->'
END = '<!-- skill-catalog:end -->'
PACK_START = '<!-- team-pack:begin -->'
PACK_END = '<!-- team-pack:end -->'
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
LABELS = {
    'creative': 'Creative and product design',
    'engineering': 'Engineering',
    'knowledge': 'Knowledge and research',
    'legacy': 'Legacy creative workflows',
    'marketing': 'Marketing and sales planning',
    'meta': 'Meta advertising',
    'operations': 'Operations and planning',
    'tools': 'Tools and chat workflows',
    'writing': 'Writing',
    'youtube': 'YouTube',
}


def load_packages_and_descriptions():
    descriptions = json.loads((ROOT / 'docs/skill-catalog.json').read_text())
    packages = {}
    for entry in sorted((ROOT / 'skills').glob('*/*/SKILL.md')):
        name = entry.parent.name
        if name in packages:
            raise ValueError(f'Duplicate package name: {name}')
        if not re.search(r'^name: ' + re.escape(name) + r'\s*$', entry.read_text(), re.M):
            raise ValueError(f'Frontmatter name differs from folder: {entry}')
        packages[name] = entry
    if set(packages) != set(descriptions):
        raise ValueError(
            f'Catalog mismatch. Missing descriptions: {sorted(set(packages) - set(descriptions))}; '
            f'stale descriptions: {sorted(set(descriptions) - set(packages))}'
        )
    for name, description in descriptions.items():
        if not isinstance(description, str) or not description.endswith('.') or any(c in description for c in '\n|'):
            raise ValueError(f'Expected a one-line sentence for {name}')
    return packages, descriptions


def validate_packs(packages):
    packs_dir = ROOT / 'packs'
    packs = {}
    if not packs_dir.exists():
        return packs
    for entry in sorted(packs_dir.glob('*.json')):
        data = json.loads(entry.read_text())
        pack_name = data.get('name')
        if pack_name != entry.stem or not NAME.fullmatch(pack_name):
            raise ValueError(f'Pack name must match filename in {entry}')
        skills = data.get('skills')
        if not isinstance(skills, list) or not skills or len(skills) != len(set(skills)):
            raise ValueError(f'Pack {pack_name} must list unique skill names')
        missing = [skill for skill in skills if skill not in packages]
        if missing:
            raise ValueError(f'Pack {pack_name} references missing skill(s): {", ".join(missing)}')
        packs[pack_name] = data
    return packs


def render_catalog(packages, descriptions):
    categories = sorted({entry.parent.parent.name for entry in packages.values()})
    lines = [START, f'{len(packages)} skills across {len(categories)} categories. Click **Open skill** to read its instructions and requirements.', '']
    for category in categories:
        lines += ['### ' + LABELS.get(category, category.replace('-', ' ').capitalize()), '']
        if category == 'legacy':
            lines += ['These three older workflows are retained for reference. Use [creative](skills/creative/creative/SKILL.md) for the current HTML creative workflow.', '']
        lines += ['| Skill | What it does | |', '| --- | --- | --- |']
        for name, entry in sorted(packages.items()):
            if entry.parent.parent.name != category:
                continue
            link = entry.relative_to(ROOT).as_posix()
            lines.append(f'| `{name}` | {descriptions[name]} | [Open skill]({link}) |')
        lines.append('')
    lines.append(END)
    return '\n'.join(lines)


def render_team_pack(packages, descriptions, packs):
    pack = packs.get('team-best')
    if not pack:
        raise ValueError('Missing packs/team-best.json')
    skills = pack['skills']
    lines = [
        PACK_START,
        f'`team-best` includes {len(skills)} curated skills from [packs/team-best.json](packs/team-best.json).',
        '',
        '| Skill | Category | What it does | |',
        '| --- | --- | --- | --- |',
    ]
    for name in skills:
        entry = packages[name]
        category = LABELS.get(entry.parent.parent.name, entry.parent.parent.name.capitalize())
        link = entry.relative_to(ROOT).as_posix()
        lines.append(f'| `{name}` | {category} | {descriptions[name]} | [Open skill]({link}) |')
    lines.append(PACK_END)
    return '\n'.join(lines)


def replace_block(content, start_marker, end_marker, replacement):
    if content.count(start_marker) != 1 or content.count(end_marker) != 1:
        raise ValueError(f'README must contain exactly one {start_marker} / {end_marker} marker pair')
    start, end = content.index(start_marker), content.index(end_marker) + len(end_marker)
    return content[:start] + replacement + content[end:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    options = parser.parse_args()
    packages, descriptions = load_packages_and_descriptions()
    packs = validate_packs(packages)
    path = ROOT / 'README.md'
    content = path.read_text()
    expected = replace_block(content, START, END, render_catalog(packages, descriptions))
    if PACK_START in expected:
        expected = replace_block(expected, PACK_START, PACK_END, render_team_pack(packages, descriptions, packs))
    if options.check:
        if expected != content:
            raise SystemExit('README catalog or team pack table is stale. Run python3 scripts/build_catalog.py')
        print(f'README catalog ({len(packages)} skills) and {len(packs)} pack(s) are valid and up to date.')
    else:
        path.write_text(expected)
        print(f'Updated README catalog ({len(packages)} skills) and team pack table.')


if __name__ == '__main__':
    main()

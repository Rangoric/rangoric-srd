"""Check that a change to the SRD leaves the cards alone: text, links, pictures and layout only.

    python3 .github/scripts/check_cards_unchanged.py [--base <rev>] [--head <rev>]

The games read three things from a note, all in its frontmatter: `cards`, `decks` and `shared_core_supported`. This
reads them from every note the change edits, adds, deletes or moves, before and after, and compares the values. Their
comments, layout, kind of quotes and place in the frontmatter don't count; the order of what is inside them does.

--base is what to compare from (origin/main when left out), at the point the change branched off it. --head is the
change; left out, it is the folder as it stands, with what isn't committed yet.

Exit 0: no card changed. 1: one did, or a note's frontmatter can't be read; each is listed. 2: it couldn't run.
"""
import argparse, os, subprocess, sys
import yaml

KEYS = ('cards', 'decks', 'shared_core_supported')
Loader = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)


def git(*args, stdin=None):
    run = subprocess.run(['git', *args], input=stdin, capture_output=True)
    if run.returncode:
        print(f'git {args[0]} failed: {run.stderr.decode(errors="replace").strip()}', file=sys.stderr)
        sys.exit(2)
    return run.stdout


def paths(out):
    return [p for p in out.decode().split('\0') if p.endswith('.md')]


def texts_at(rev, rels):
    """{path: text, or None when the note isn't there} at a commit."""
    if not rels:
        return {}
    out, at, found = git('cat-file', '--batch', stdin=''.join(f'{rev}:{r}\n' for r in rels).encode()), 0, {}
    for rel in rels:
        end = out.index(b'\n', at)
        head = out[at:end]
        if head.endswith(b' missing'):
            found[rel], at = None, end + 1
            continue
        size = int(head.split()[-1])
        found[rel] = out[end + 1:end + 1 + size].decode('utf-8', 'replace')
        at = end + 1 + size + 1
    return found


def text_here(rel):
    if not os.path.isfile(rel):
        return None
    with open(rel, encoding='utf-8', errors='replace') as f:
        return f.read()


def plain(node):
    """A YAML value as plain data that keeps what the games can tell apart: its text, its order, and quoted or not."""
    if isinstance(node, yaml.MappingNode):
        return ('map', tuple((plain(k), plain(v)) for k, v in node.value))
    if isinstance(node, yaml.SequenceNode):
        return ('list', tuple(plain(v) for v in node.value))
    return ('text', node.value, node.style in ('"', "'"))


def game_data(text):
    """{key: value} of the KEYS a note has."""
    if text is None:
        return {}
    lines = text.removeprefix('\ufeff').replace('\r\n', '\n').split('\n')
    if lines[0].rstrip() != '---':
        return {}
    end = next((i for i, line in enumerate(lines[1:], 1) if line.rstrip() == '---'), None)
    if end is None:
        raise ValueError('its frontmatter has no closing ---')
    try:
        root = yaml.compose('\n'.join(lines[1:end]) + '\n', Loader=Loader)
    except yaml.YAMLError as e:
        raise ValueError(f'its frontmatter is not valid YAML: {str(e).splitlines()[0]}') from None
    if root is None:
        return {}
    if not isinstance(root, yaml.MappingNode):
        raise ValueError('its frontmatter is not a set of keys')
    return {k.value: plain(v) for k, v in root.value if k.value in KEYS}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='origin/main')
    ap.add_argument('--head')
    a = ap.parse_args()
    os.chdir(git('rev-parse', '--show-toplevel').decode().strip())
    base = git('merge-base', a.base, a.head or 'HEAD').decode().strip()
    diff = ['diff', '--no-renames', '--name-only', '-z', base]
    rels = paths(git(*diff, a.head) if a.head else
                 git(*diff) + git('ls-files', '-z', '--others', '--exclude-standard'))
    before = texts_at(base, rels)
    after = texts_at(a.head, rels) if a.head else {r: text_here(r) for r in rels}
    bad = []
    for rel in rels:
        try:
            old, new = game_data(before[rel]), game_data(after[rel])
        except ValueError as e:
            bad.append(f'{rel}: {e}')
            continue
        said = [f'{k} {"added" if k not in old else "removed" if k not in new else "changed"}'
                for k in KEYS if old.get(k) != new.get(k)]
        if said:
            bad.append(f'{rel}: {", ".join(said)}')
    for line in bad:
        print(line)
    print(f'Cards changed: {len(bad)} of the {len(rels)} notes this touches' if bad else
          f'No card changed in the {len(rels)} notes this touches')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

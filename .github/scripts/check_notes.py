"""Check rangoric-srd's notes before the website builds them.

  python3 .github/scripts/check_notes.py [root] [--changed <file>] [--added <file>]
  python3 .github/scripts/check_notes.py [root] --baseline [--folder <folder>]

- Frontmatter: every note's loads as strict YAML (a set of keys, no duplicate key), as the website's build needs.
  (check_frontmatter.mjs also parses it the way the website does.)
- Links: every link into the SRD has a target, by path ([[rangoric-srd/...]]) or by name ([[Note]]), in a note's
  body and in its frontmatter. Links into the sources (the Changelog's source and workshop columns) aren't
  checked, nor is the Changelog's body: it is history, and links to notes since renamed stay.
- Note rules: the README's "## Note rules" (every note but the root notes and legal/), then the folder's
  `<Folder> Note Rules.md`, then the subfolder's, each read from its tables and heading lists:
    `| Key | Required | Values |` under a heading naming a kind of note (its srd-type), or under "All notes"
    (every note in the folder) or the README's "Note rules". Required is yes, no, never (the key may not be there),
    or "when `key` is `value`" ("is not" too; any other "when ..." reads as no). Values is blank (anything), allowed words in backticks
    (`*` matches any text), `number`, `text`, `date`, `link to <folder>`, `list of ...`, or "list including
    `a` and `b`". A Values cell with other words in it is for Sweep to read, not checked here.
    "Headings, in order:" then a numbered list of headings (`# (name)` is the note's own name, or that name less
    a trailing "(...)" that only keeps file names unique), checked in
    order; one not listed is allowed unless the list ends with "(no others)".
  A folder whose Note Rules has a kind table holds every note in it to one of its kinds.
- Save wording: defenses replace saving throws (Saving Throws as Defenses, 2026-11-27), so no note under the README's
  Note rules but rules/Saving Throws.md and unearthed-arcana/ says "save DC" ("_save_ DC" too), "DC 15 Reflex save",
  "Reflex DC 15" or "Fort DC = 10 + ..." (any DC after a save's name), "Reflex save for half" or "makes a saving
  throw" (SAVE_WORDING), outside code and comments. Base save progressions ("good Fortitude saves") don't match.
- Own checks: no creature rolls its own Reflex, Will or Fortitude check (Own Reflex Saves, OW 1, 2026-11-29):
  what acts on it attacks its defense, or the GM rolls (Saving Throws, When Nothing Attacks). So a changed note's
  text, outside code and comments, has no "Reflex check", "Will checks", "Fortitude check" or "(1d20 + Reflex save
  bonus" (OWN_CHECK). rules/Saving Throws.md, unearthed-arcana/ and the notes exempt from Note rules (the root
  notes and legal/) are exempt.
- Edition names: the SRD's text doesn't name the rulesets it came from (Edition Labels on Main, 2026-11-26), so a
  changed note's text has no "(3.5)" and no bare 3.5 or 3.0 (EDITION). Other publishers' names are checked by the
  workshop's tools before a change reaches this repository, since listing them here would publish them.
  Frontmatter, link targets and numbers ("d6 | 3.5", "3.5 for d6 HD") are skipped; legal/, the Changelog and the
  Note Rules notes are exempt.
- Regeneration: every creature with regeneration names what stops it (Regeneration Pass, 2026-11-27), so a note in
  monsters/ but monsters/abilities/ has no "regeneration N" without a parenthesis after it ("regeneration 5 (acid or
  fire)"), in its frontmatter or its text outside code and comments (REGEN_UNNAMED).
- Flavor points: each Hit Die gives a creature with an Int score 1 Flavor skill point (Monster Flavor Points,
  2026-11-29), so a note in monsters/ but monsters/abilities/ with an Int score and Hit Dice (one form) has Flavor
  skill ranks in `skill-ranks` (an entry naming several subjects counts once per subject) plus Unassigned Flavor
  Skill Points that come to at least its Hit Dice (FLAVOR_ENTRY, UNASSIGNED).
- Mindless: a mindless creature gets 1 skill point per Hit Die, all in one skill (Mindless Racial Bonuses,
  2026-11-29), so a note in monsters/ but monsters/abilities/ with Int — has a `skills` line other than "—", and
  its `skill-ranks` has exactly one skill with ranks, equal to its Hit Dice (a fraction counts as 1; MINDLESS).
- Tables of sources: SRD notes don't carry them (SRD Content Rules, "The SRD's text"; No Source Tables, 2026-11-27),
  so no note but legal/, the Changelog and Rangoric SRD has a table whose header has a cell that is exactly Source,
  Sources, Publisher, Source book or Book source (any case, emphasis ignored; SOURCE_HEADERS), outside code.
- Base Attack/Grapple: 3.5's "Base Attack/Grapple" line (any spacing or bold) and its `base-attack-grapple` key
  are gone (Adopting CMB and CMD; Atropal and Chichimec CMB, 2026-11-27): a stat block has Base Attack, CMB
  and CMD instead (OLD_GRAPPLE).
- Old afflictions: every poison and disease is in the affliction block (Monster Poisons, MP 1, 2026-11-28), so no
  note says "initial damage", "secondary damage" or "incubation period", or gives 3.5's pair of ability damages
  ("1d6 Con/1d6 Con"), in its text outside code and comments (OLD_AFFLICTION). A bomb's or a spell's "initial
  damage" (NOT_AFFLICTIONS) isn't an affliction.
- Ancestry: the game term is ancestry, not race (Ancestry Rename, Wilson 2026-12-08), so no note but the root notes
  and tags/ says racial bonus, penalty, trait, Hit Dice, HD or archetype, race trait(s), race points or subrace(s)
  in its text or frontmatter values outside code and link targets (OLD_RACE_TERM). Plain English ("a race of
  giants") is fine.
- Old ancestry ids: no frontmatter, cards included, uses the ids #876 renamed (OLD_RACE_IDS): a race-points key,
  or race, racial, prestige-race, racial-trait(/...), trait-type/race or racial-ability as an srd-type, tag,
  trait-type, bonus type, deck or card id (Ancestry ids, workshop #876).
- Slips: a changed note's text, outside code and comments, has no doubled full stop that isn't part of an ellipsis or
  a ../ path ("60 ft..") and no ",," (Small Text Fixes, 2026-11-26; SLIPS). The Changelog is exempt. Doubled words and
  spaces before punctuation have right-as-written cases, so they stay in the workshop's scan.
- Feat links: a link labeled with a feat's name points to that feat's note, not to Feats All, another feat overview
  or another feat (or monsters/Monster Feats), and a feat link isn't split in two ("[[X|Craft Magic Arms and]]" then
  "[[X|Armor]]"). A label may add a tag like " (E)", and a replaced feat's old name may point to the feat that
  replaced it. Checked like links (Feat Links by Name, FN 1, 2026-11-27).
- Alignment tags: a note with a `descriptor:` list carries the tag `chaotic`, `lawful`, `good` or `evil` for each
  of the Chaotic, Lawful, Good and Evil descriptors in it, and none for one it lacks (Chaos and Law Descriptors,
  2026-11-27; Magic Overview's ^alignment-descriptors; ALIGNMENT).
- School tags: a note with `school:` or `discipline:` carries `school/<school>` or `discipline/<discipline>`,
  `subschool/<x>` for each subschool or subdiscipline, and the plain tag for each descriptor but "See text" (the
  alignment ones are checked above), and none of those tags without its property. A word of power's `school:` is
  its whole school line ("conjuration (creation) [acid]") (Tags on Everything, 2026-12-05; Magic Overview's
  ^spell-tags; school_tags).
- Cantrip tag: a card tagged `spell-level/<list>-0` for any list carries `cantrip`, and no other card does (Card
  Frontmatter, a choice that isn't a skill; tags/cantrip). A pick list goes by whole tags, so this one says "0-level
  on some list" (Magical Talent; cantrip_tags). Fails anywhere.
- Monster tags: a monster note with `creature-type:` carries `creature-type/<type>` and the plain tag for each
  subtype, and no type or subtype tag without its value. "Dragon (Fire)" is the type and the Fire subtype; a type
  of Giant or Elemental is humanoid or outsider and that subtype; "Augmented X" is `augmented`; "Unknown" and "Any"
  have none (Tags on Everything, 2026-12-05; Monster Types' ^monster-tags; monster_tags). A new subtype gets its
  tag note and a name in MONSTER_SUBTYPES.
- Family tags: a note with `option-type:`, `trait-type:`, `affliction-type:`, `trap-type:` or `ability-type:`, or
  a monster ability with `kind:`, carries `<property>/<value>` for each value (`kind` is `ability-kind`; "Ex or Su"
  is both), and no such tag without its value (Tags on Everything, 2026-12-05; family_tags).
- Two-skill feats: one feat names any two skills (Two-Skill Feats, 2026-11-27; SRD Content Rules, Feats), so a
  changed note in feats/ (or epic/feats/) but Reciprocal Knowledge doesn't have a Benefit that is only a bonus on checks with two or
  more skills (and its "10 or more ranks" step-up). A bonus only in a situation ("when dealing with fey"), given to
  others, or beside another benefit doesn't match (TWO_SKILL).
- Languages: Linguistics' table ("Table: Common Languages and Their Alphabets") holds every language a note names
  (Protean Language, 2026-11-27), so a changed note's "<creatures> speak(s) A, B and C." and "Automatic Languages:"
  / "Bonus Languages:" lines name only languages that are rows in it, links dropped first. A line that's mostly not
  capitalized words ("speak with outsiders") isn't a language list (LANGUAGE).
- Linnorm: no note but legal/ and the Changelog says "linnorm" outside a [[path srd 3.5/...]] link; the SRD calls
  it the lindwurm (Linnorm to Lindwurm, 2026-11-27; LINNORM).
- Letter lists: monsters/ has no hand-kept list "Monsters <letter>..." or "All Monsters" (Monster Letter Lists as
  Bases, LB 1, 2026-11-28; LETTER_LIST): Monsters Index.base lists every monster. Fails anywhere.
- Background subjects: Craft, Profession and Lore are one flavor skill, Background, and Perform is Performance
  (Background Skill, BG 1, 2026-11-28), so no note's text has a "Craft (x)", "Profession (x)", "Lore (x)" or
  "Perform (x)" subject, and every Background (x) and Performance (x) subject is on its note's list: Background's
  Subjects lists and Performance's categories. A placeholder ("any one craft", "chosen at creation") isn't checked,
  nor is an ability, a DC or a tag in brackets ("Bardic Lore (Ex)", "Monster Lore (major)"). Fails anywhere (BG 1.11).
  The Changelog is exempt, and so is unearthed-arcana/Alternate Crafting and Profession Rules, an optional variant of
  the old skills kept as it is (Wilson, BG 4.2). Alchemy is a skill of its own, not a Background subject
  (Alchemy Skill, AS 4, 2026-11-28), so alchemy isn't on the list and any Background (alchemy) fails (BACKGROUND).
- Run-together links: no two links touch ("]][[") in a changed note's text, outside code and comments (Other
  Overview Bases, OB 1, 2026-11-28; RUN_TOGETHER): "[[X|Monstrous]][[X|Humanoid]]" is one link, and two links side
  by side are parted by a word, a comma or a slash. The Changelog is exempt.
- Light levels: light comes in four levels, bright, normal, dim light and darkness (Light Levels, LL 2,
  2026-11-29; Vision and Light in rules/Carrying, Movement, and Exploration), so no note but unearthed-arcana/
  and the notes exempt from Note rules says 3.5's "shadowy illumination", "shadowy light", "clearly
  illuminat...", "clear illumination", "dim illumination", "dimly illuminat...", "bright illumination" or
  "clearly lit" (OLD_LIGHT). Plain description ("a dimly lit dimension") doesn't match.
- Disadvantage: Basics' Fortune and Misfortune is the one name for rolling a d20 twice and taking the
  better or worse result (Rerolls, RR 3, 2026-12-05), so no note but unearthed-arcana/ says "**disadvantage**",
  "with disadvantage", "disadvantage on" an attack, roll or check, or "has/have/gains/gives/grants/takes
  disadvantage" (OLD_DISADVANTAGE). Plain English ("at a disadvantage") doesn't match.
- Ability damage: ability damage is always temporary (Temporary Ability Damage, TAD 1, 2026-11-29;
  Ability Damaged in rules/Special Abilities and Conditions), so no note under the README's Note rules
  but design-notes/Converting Material says "temporary Strength damage" (or another ability's),
  "temporary ability damage", "(temporary damage, ..." or "permanent ability damage"
  (OLD_ABILITY_DAMAGE). "temporary ability bonus" and "permanent ability drain" don't match.
- Rage power first lines: a `rage-power` note's first line under its heading links the Rage Powers overview and
  names the classes in its `class` (Rage Power First Lines, RPF 2, 2026-12-02; Class Options Note Rules):
  "_A [[...Rage Powers|rage power]] (Ex) of the [[...Barbarian#^barbarian-rage-powers|barbarian]]._", with its
  (Ex), (Su) or none, and " and the [[...Skald#^skald-rage-powers|skald]]" when `class` includes Skald
  (RAGE_POWER_LINE). Fails anywhere.
- Patron spells: a `option-type/patron` note's table (witch level, linked spell note) and its cards say the same nine
  spells: a row at each even level from 2nd to 18th, and for the row at level 2n one card tagged
  `witch-patron-spell/<n>`, whose one deck holds the linked note's one card built on `spell` (PATRON_ROW). Fails
  anywhere.
- Tag names: every name a note uses has its note in tags/ (Tags Rework, TG 6, 2026-12-04; Tag Register): its
  `srd-type`, each of its `tags`, and in its `cards` and top-level `decks` every `tags`, capacity `tag`,
  `for-tags`, `pick-tags`, `count-cards-by-tags`, `count-subject-tags` and `takes-ammunition` value (TAG_KEYS), except a `$param`. A nested name is one its family's note
  lists as a value (`weapon-group`'s note lists `weapon-group/axes`), or in a capacity `tag` the whole family (`weapon-group/*`). A `for-tags` or `count-subject-tags` word may
  instead be a damage type some card writes in `damage-types` (DAMAGE_TYPES): those match an attack's damage types
  (Card Frontmatter, Weapons). Fails anywhere.
- Marks: a note marked `sweep: failing` lists its problems in `sweep-issues`; a listed problem is a warning, one
  not listed still fails. A marked note with no problems left, or a listed issue that's gone, is a warning. A note
  added by the change (--added) can't be marked.

With --changed, a link problem fails the check only in a changed note; the rest are printed as warnings, so a PR
is held to its own notes, and so is an edition name or a slip. Frontmatter and note-rule problems fail anywhere. Exit 1
on a failure.

--baseline marks every note (in --folder only, if given) that breaks a rule, and drops the marks from notes with
no problems left, writing frontmatter through frontmatter.py (a copy of the workshop's tools/frontmatter.py), so a
new rule starts green. Note Rules plan, NR 1 (2026-11-25).
"""
import datetime, fnmatch, json, os, re, sys
import yaml

sys.dont_write_bytecode = True   # no __pycache__ beside the notes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frontmatter as F

args = sys.argv[1:]


def opt(name, has_value=True):
    if name not in args:
        return None
    i = args.index(name)
    v = args[i + 1] if has_value else True
    del args[i:i + (2 if has_value else 1)]
    return v


changed_file, added_file = opt('--changed'), opt('--added')
BASELINE, FOLDER = opt('--baseline', False), opt('--folder')
CHANGED = {l.strip() for l in open(changed_file, encoding='utf-8') if l.strip()} if changed_file else None
ADDED = {l.strip() for l in open(added_file, encoding='utf-8') if l.strip()} if added_file else set()
ROOT = args[0] if args else '.'
if len(args) > 1 or not os.path.isdir(ROOT) or any((f or '').endswith('.md') for f in (changed_file, added_file)):  # a note's path here used to check nothing and pass
    sys.exit('usage: check_notes.py [<srd folder>] [--changed <file listing the notes>] [--added <file>]')
PREFIX = 'rangoric-srd/'


class Strict(yaml.SafeLoader):
    pass


def no_dupes(loader, node, deep=False):
    seen = set()
    for k, _ in node.value:
        key = loader.construct_object(k, deep=deep)
        if key in seen:
            raise yaml.YAMLError(f'duplicate key {key!r} (line {k.start_mark.line + 2})')
        seen.add(key)
    return loader.construct_mapping(node, deep)


Strict.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, no_dupes)

WIKI = re.compile(r'!?\[\[([^\]|#^]*)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]')
MD = re.compile(r'(?<!!)\[[^\]]*\]\(([^)\s]+)\)')

files, names = set(), {}
for d, dirs, fs in os.walk(ROOT):
    # spells-psrd/ holds unconverted PSRD spells while #773 compares them (workshop); not notes
    dirs[:] = [x for x in dirs if not x.startswith('.') and not (d == ROOT and x == 'spells-psrd')]
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/')
        files.add(rel)
        names.setdefault(f.lower(), []).append(rel)
        if f.endswith('.md'):
            names.setdefault(f[:-3].lower(), []).append(rel)


def exists(target):
    t = target.strip().rstrip('\\').strip()   # a table cell escapes the | as \|
    if t.startswith(PREFIX):
        t = t[len(PREFIX):]
        return t in files or t + '.md' in files
    return t.lower() in names


def read(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read().replace('\r\n', '\n')


def split(text):
    """(frontmatter text or None, body, error)"""
    if not text.startswith('---\n'):
        return None, text, None
    end = text.find('\n---', 3)
    if end == -1:
        return None, text, 'frontmatter has no closing ---'
    return text[4:end], text[end + 4:], None


# ---- feat links (Feat Links by Name, FN 1) ----

FEAT_LINK = re.compile(r'\[\[([^\]|\\#]+)(#[^\]|\\]*)?(\\?\|)([^\]]*)\]\]')
FEAT_TAG = re.compile(r'^(.*?)( \([A-Z]{1,3}\))?$')   # Feats Compiled's "(E)", "(P)"...
feat_names, feat_replaced = set(), set()
for f in files:
    if f.startswith(('feats/', 'epic/feats/')) and f.endswith('.md'):
        n = f.rsplit('/', 1)[-1][:-3]
        head = read(f).split('\n---', 1)[0]
        (feat_replaced if re.search(r'^replaced-by:', head, re.M) else feat_names).add(n)
feat_overviews = {n for n in feat_names if n.startswith('Feats ')} | {'Feats All'}


def feat_link_problems(body):
    """Links that name a feat but don't point to its note, as the plan's fn_scan.py finds them."""
    out = []
    links = [(n, m) for n, line in enumerate(body.split('\n')) for m in FEAT_LINK.finditer(line)]
    used = set()
    for k in range(len(links) - 1):
        (n1, a), (n2, b) = links[k], links[k + 1]
        if a.group(1) == b.group(1) and a.group(1).startswith((PREFIX + 'feats/', PREFIX + 'epic/feats/')) and n2 - n1 <= 2:
            name = a.group(4) + ' ' + b.group(4)
            if name in feat_names and name not in (a.group(4), b.group(4)):
                out.append(a.group(0) + ' ' + b.group(0))
                used |= {id(a), id(b)}
    for _, m in links:
        if id(m) in used:
            continue
        tgt, label = m.group(1), m.group(4)
        base = tgt.rsplit('/', 1)[-1]
        name = FEAT_TAG.match(label).group(1)
        to_feats = tgt.startswith((PREFIX + 'feats/', PREFIX + 'epic/feats/'))
        if tgt == PREFIX + 'feats/Feats All' and label != 'Feats All' and (name in feat_names or name in feat_replaced):
            out.append(m.group(0))
        elif to_feats and base in feat_overviews and name in feat_names and name != base:
            out.append(m.group(0))
        elif (to_feats or tgt == PREFIX + 'monsters/Monster Feats') and name in feat_names and name != base \
                and name not in feat_overviews and not m.group(2):
            out.append(m.group(0))
    return [f"a feat link that doesn't point to the feat it names: {x}" for x in out]


def strip_code(body):
    body = re.sub(r'```.*?```', '', body, flags=re.S)
    return re.sub(r'`[^`\n]*`', '', body)


# ---- the written rules ----

ROW = re.compile(r'^\|(.*)\|\s*$')
HEADING = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
TICKS = re.compile(r'`([^`]*)`')
ITEM = re.compile(r'^\s*(\d+\.|\(no others\))')


def cells(line):
    return [c.strip() for c in re.split(r'(?<!\\)\|', ROW.match(line).group(1))]


def new_kind():
    return {'keys': {}, 'headings': None, 'only': False}


def parse_rules(text, top_section=None):
    """{kind: {'keys': {key: (required, values)}, 'headings': [...] or None, 'only': bool}} from a Note Rules note,
    or from the README's top_section (read as the "all" kind). Under a Note Rules note's headings, one whose text is
    a single srd-type word (in backticks or not) names a kind; "All notes" is the "all" kind."""
    _, body, _ = split(text)
    lines = re.sub(r'```.*?```', '', body, flags=re.S).split('\n')
    rules, kind, inside = {}, None, top_section is None
    i = 0
    while i < len(lines):
        line = lines[i]
        h = HEADING.match(line)
        if h:
            title = h.group(2).strip().strip('`').strip()
            if top_section is not None and len(h.group(1)) <= 2:
                inside = title.lower() == top_section.lower()
                kind = 'all' if inside else None
            elif inside and top_section is None:
                if title.lower() == 'all notes':
                    kind = 'all'
                elif re.fullmatch(r'[a-z0-9][a-z0-9-]*', title):
                    kind = title
                else:
                    kind = None
            i += 1
            continue
        if inside and kind and ROW.match(line) and [c.lower() for c in cells(line)][:3] == ['key', 'required', 'values']:
            r = rules.setdefault(kind, new_kind())
            i += 2   # the header and its --- line
            while i < len(lines) and ROW.match(lines[i]):
                c = cells(lines[i]) + ['', '']
                key = c[0].strip('`').strip()
                if key:
                    r['keys'][key] = (c[1], c[2])
                i += 1
            continue
        if inside and kind and re.fullmatch(r'Headings, in order:?', line.strip()):
            r = rules.setdefault(kind, new_kind())
            r['headings'] = []
            i += 1
            while i < len(lines):
                s = lines[i].strip()
                if not s:
                    if r['headings'] and not (i + 1 < len(lines) and ITEM.match(lines[i + 1])):
                        break
                elif ITEM.match(s):
                    item = re.sub(r'^\d+\.\s*', '', s)
                    if item.startswith('(no others)'):
                        r['only'] = True
                    else:
                        m = TICKS.search(item)
                        r['headings'].append((m.group(1) if m else item).strip())
                else:
                    break
                i += 1
            continue
        i += 1
    return rules


def merge(*sets):
    """Rules of later sets (a subfolder's) expand on earlier ones (its folder's), key by key."""
    out = {}
    for s in sets:
        for kind, r in s.items():
            o = out.setdefault(kind, new_kind())
            o['keys'].update(r['keys'])
            if r['headings'] is not None:
                o['headings'], o['only'] = r['headings'], r['only']
    return out


README_RULES = parse_rules(read('README.md'), 'Note rules') if 'README.md' in files else {}
NOTE_RULES = {}   # folder path -> its Note Rules
for rel in files:
    if rel.endswith(' Note Rules.md') and '/' in rel:
        NOTE_RULES[rel.rsplit('/', 1)[0]] = parse_rules(read(rel))


def folder_rules(rel):
    parts = rel.split('/')[:-1]
    return merge(*[NOTE_RULES[p] for p in ('/'.join(parts[:n]) for n in range(1, len(parts) + 1)) if p in NOTE_RULES])


def exempt(rel):
    """The root notes (README, Changelog, Rangoric SRD, Tag Register, Card Frontmatter) and legal/ (Note Rules plan,
    Decision 5)."""
    return '/' not in rel or rel.startswith('legal/')


def is_date(v):
    if isinstance(v, (datetime.date, datetime.datetime)):
        return True
    return isinstance(v, str) and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}([ T].*)?', v.strip()))


def show(v):
    s = v if isinstance(v, str) else json.dumps(v, default=str)
    return s if len(s) <= 40 else s[:37] + '...'


def match_one(v, spec):
    """None if v matches a single-value spec (a Values cell, not a list form), else a short reason."""
    s = spec.strip()
    if not s:
        return None
    m = re.fullmatch(r'(?:a\s+)?links?\s+to\s+(\S+)', s)
    if m:
        folder = m.group(1).strip('`').rstrip('/')
        targets = [x.group(1) for x in WIKI.finditer(v)] if isinstance(v, str) else []
        if not targets:
            return 'not a link'
        for t in targets:
            t = t[len(PREFIX):] if t.startswith(PREFIX) else t
            hits = [t] if '/' in t else [p[:-3] for p in names.get(t.lower(), [])]
            if not any(h.startswith(folder + '/') for h in hits):
                return f'not a link to {folder}'
        return None
    words, rest = TICKS.findall(s), TICKS.sub('', s)
    if not words and rest.strip().lower() in ('number', 'text', 'date'):
        words, rest = [rest.strip().lower()], ''
    if words and re.fullmatch(r'[\s,]*(?:(?:or|and)[\s,]*)*', rest):
        for w in words:
            if w == 'number' and isinstance(v, (int, float)) and not isinstance(v, bool):
                return None
            if w == 'text' and isinstance(v, str):
                return None
            if w == 'date' and is_date(v):
                return None
            if w in ('true', 'false') and isinstance(v, bool) and str(v).lower() == w:
                return None
            if isinstance(v, (str, int, float)) and not isinstance(v, bool) and fnmatch.fnmatchcase(str(v), w):
                return None
        return 'not allowed'
    return None   # prose: Sweep reads it


def check_value(key, v, spec):
    s = spec.strip()
    m = re.fullmatch(r'list\s+including\s+(.*)', s)
    if m:
        if not isinstance(v, list):
            return f'{key} not a list'
        missing = [w for w in TICKS.findall(m.group(1)) if not any(fnmatch.fnmatchcase(str(x), w) for x in v)]
        return f'{key} lacks {", ".join(missing)}' if missing else None
    m = re.fullmatch(r'list\s+of\s+(.*)', s)
    if m:
        if not isinstance(v, list):
            return f'{key} not a list'
        inner = re.sub(r'^(numbers|texts|dates)$', lambda x: x.group(1)[:-1], m.group(1).strip())
        for x in v:
            why = match_one(x, inner)
            if why:
                return f'{key} item {why}: {show(x)}'
        return None
    why = match_one(v, s)
    if why == 'not allowed':
        return f'{key} not allowed: {show(v)}'
    return f'{key} {why}' if why else None


def required(req, data):
    if req.strip().lower() == 'yes':
        return True
    m = re.fullmatch(r'when\s+`([^`]+)`\s+is\s+(not\s+)?`([^`]*)`', req.strip(), flags=re.I)
    if m:
        return (m.group(1) in data and str(data[m.group(1)]) == m.group(3)) != bool(m.group(2))
    return False


def apply_table(keys, data, out):
    for key, (req, spec) in keys.items():
        if req.strip().lower() == 'never':
            if key in data:
                out.append(f'{key} not allowed')
            continue
        if key not in data or data[key] is None:
            if required(req, data):
                out.append(f'no {key}')
            continue
        why = check_value(key, data[key], spec)
        if why:
            out.append(why)


def check_headings(rel, body, r, out):
    want = r['headings']
    if want is None:
        return
    name = rel.rsplit('/', 1)[-1][:-3]
    have = [(len(h.group(1)), h.group(2).strip()) for h in map(HEADING.match, strip_code(body).split('\n')) if h]

    # `# (name)` is the note's name, or the name without a trailing "(...)" that only keeps file names unique, as
    # "Stabilize (Action)" titled "# Stabilize" (Wilson, Note Rules 4.p2, 2026-11-25)
    # the name, without its trailing "(…)" differentiator, or with it as a plain word: "Tornado (Blessing)" may be
    # "# Tornado" or "# Tornado Blessing" (NR 7)
    names = {name, re.sub(r'\s*\([^()]*\)$', '', name), re.sub(r'\s*\(([^()]*)\)$', r' \1', name)}

    def norm(s):
        # a "/" or ":" a file name can't hold is "-" there: "Blindness-Deafness" is "# Blindness/Deafness" (NR 6);
        # a curly apostrophe matches a straight one (NR 7)
        return s.replace('\u2019', "'").replace('/', '-').replace(':', '-')
    names |= {norm(x) for x in names}

    def same(w, h):
        lvl = len(w) - len(w.lstrip('#'))
        text = w[lvl:].strip()
        return h[0] == lvl and ((h[1] in names or norm(h[1]) in names) if text == '(name)' else h[1] == text)

    i = 0
    for w in want:
        j = next((k for k in range(i, len(have)) if same(w, have[k])), None)
        shown = w.replace('(name)', name)
        if j is None:
            out.append(f'heading out of order: {shown}' if any(same(w, h) for h in have) else f'no heading {shown}')
            continue
        if r['only']:
            out.extend(f'heading not in Note Rules: {"#" * h[0]} {h[1]}' for h in have[i:j])
        i = j + 1
    if r['only']:
        out.extend(f'heading not in Note Rules: {"#" * h[0]} {h[1]}' for h in have[i:]
                   if not any(same(w, h) for w in want))


NOTE_CG = 'design-notes/Converting Material.md'   # the conversion guide names old words (CG 1.1)
SAVE_WORDING = re.compile(
    r'(?<![\w*])[_*]{0,2}save[_*]{0,2} DCs?\b'
    r'|\bDC \d+ (?:Fortitude|Reflex|Will|Fort|Ref)\.? sav(?:e|ing throw)s?\b(?! bonus)'
    r'|\b(?:Fortitude|Reflex|Will|Fort|Ref)\.? (?:save |saving throw )?DCs?\b'
    r'|\bDC \d+[^.;\n]{0,25}?\bsaving throws?\b'
    r'|\b(?:Fortitude|Reflex|Will) (?:save|saving throw)s? (?:for half|negates|halves|partial)'
    r'|\b(?:makes?|making|attempts?|attempting|succeeds? (?:at|on)|succeeding (?:at|on)|fails?|failing|failed|allows?'
    r'|allowing)\s+(?:an?\s+|its\s+|her\s+|his\s+|their\s+)?(?:(?:Fortitude|Reflex|Will|new|second|successful)\s+)?'
    r'(?:saving throws?\b|(?:Fortitude|Reflex|Will) saves?\b(?! bonus))',
    re.I)


OWN_CHECK = re.compile(r'\b(?:[Rr]eflex|Will|[Ff]ortitude) checks?\b|\(1d20 \+[^)\n]*\bsave bonus\b')


def own_check(rel, body):
    """A creature's own Reflex, Will or Fortitude check (Own Reflex Saves): Saving Throws, which gives the table's
    roll, unearthed-arcana/ and the notes exempt from Note rules may have it."""
    if rel == 'rules/Saving Throws.md' or rel.startswith('unearthed-arcana/') or exempt(rel):
        return []
    text = re.sub(r'<!--.*?-->', '', strip_code(body), flags=re.S)
    return [f'own check: {" ".join(m.group(0).split())}' for m in OWN_CHECK.finditer(text)]


def save_wording(rel, body):
    """Save wording left in a note's text (Saving Throws as Defenses): rules/Saving Throws.md, which defines the old
    words, unearthed-arcana/, kept as printed, and design-notes/Converting Material, which converts them (CG 1.1), may
    have it."""
    if rel in ('rules/Saving Throws.md', NOTE_CG) or rel.startswith('unearthed-arcana/'):
        return []
    text = re.sub(r'<!--.*?-->', '', strip_code(body), flags=re.S)
    return [f'save wording: {" ".join(m.group(0).split())}' for m in SAVE_WORDING.finditer(text)]


SOURCE_HEADERS = {'source', 'sources', 'publisher', 'source book', 'book source'}
TABLE_RULE = re.compile(r'^\|(?:\s*:?-+:?\s*\|)+\s*$')


def source_tables(rel, body):
    """Tables of sources in a note (No Source Tables): a table whose header row has a Source, Sources, Publisher,
    Source book or Book source cell. legal/, the Changelog and Rangoric SRD (its sources table) may have them."""
    if rel.startswith('legal/') or rel in ('Changelog.md', 'Rangoric SRD.md'):
        return []
    lines, out = strip_code(body).split('\n'), []
    for head, rule in zip(lines, lines[1:]):
        if ROW.match(head) and TABLE_RULE.match(rule.strip()):
            names = [re.sub(r'[*_]', '', c).strip().lower() for c in cells(head)]
            if any(n in SOURCE_HEADERS for n in names):
                out.append('a table of sources (SRD Content Rules: the SRD\'s text references only itself)')
    return list(dict.fromkeys(out))


OLD_GRAPPLE = re.compile(r'(?mi)^\W*base attack\W*\s*/\s*grapple\b')
GRAPPLE_PROBLEM = "3.5's Base Attack/Grapple line (use Base Attack, CMB and CMD: Combat Maneuvers)"


def old_grapple(data, body):
    """3.5's Base Attack/Grapple line or key left in a note (Atropal and Chichimec CMB)."""
    text = re.sub(r'<!--.*?-->', '', strip_code(body), flags=re.S)
    return [GRAPPLE_PROBLEM] if OLD_GRAPPLE.search(text) or 'base-attack-grapple' in data else []


REGEN_UNNAMED = re.compile(r'\bregeneration\s+\d+\b(?!\s*\()', re.I)
LINK_TEXT = re.compile(r'\[\[[^\]|]*\|([^\]]*)\]\]|\[\[([^\]]*)\]\]')


def regeneration_unnamed(rel, data, body):
    """A "regeneration N" that doesn't name what stops it (Regeneration Pass): monsters/ but monsters/abilities/,
    where the Regeneration note itself and its kin speak of regeneration in general."""
    if not rel.startswith('monsters/') or rel.startswith('monsters/abilities/'):
        return []
    fm = '\n'.join(str(v) for v in data.values())
    text = re.sub(r'<!--.*?-->', '', strip_code(body), flags=re.S)
    text = LINK_TEXT.sub(lambda m: m.group(1) if m.group(1) is not None else m.group(2).split('/')[-1], fm + '\n' + text)
    return [f'regeneration names nothing: {m.group(0)}' for m in REGEN_UNNAMED.finditer(text)]


FLAVOR_SKILLS = ('Animal Handling', 'Appraise', 'Background', 'Linguistics', 'Performance')
FLAVOR_ENTRY = re.compile(r'(%s)\b(?:\s*\(([^()]*)\))?\s+(\d+)$' % '|'.join(FLAVOR_SKILLS))
UNASSIGNED = re.compile(r'Unassigned Flavor Skill Points\W*?(\d+)')


def flavor_hit_dice(hd):
    """Total Hit Dice of a stat block's one form, or None when it has several forms or can't be read."""
    if re.search(r' / | or ', re.sub(r'\([^()]*\)', '', hd)):
        return None
    if re.search(r'[½¼]|\b1/[24]\b', hd):
        return 1
    dice = re.findall(r'(\d[\d,]*)\s*d\d+', hd.split(';')[0])
    return sum(int(d.replace(',', '')) for d in dice) or None


def flavor_points(rel, data, body):
    """Each Hit Die gives a creature with an Int score 1 Flavor skill point (Monster Flavor Points): in monsters/ but
    monsters/abilities/, a note with an Int score and Hit Dice has Flavor skill ranks (an entry naming several
    subjects counts once per subject) and Unassigned Flavor Skill Points that come to at least its Hit Dice."""
    if not rel.startswith('monsters/') or rel.startswith('monsters/abilities/'):
        return []
    ab, hd = str(data.get('abilities') or ''), data.get('hit-dice')
    if not re.search(r'\bInt \d+', ab) or hd is None:
        return []
    n = flavor_hit_dice(str(hd))
    if not n:
        return []
    have = 0
    for e in re.split(r',\s*(?![^()]*\))', str(data.get('skill-ranks') or '')):
        m = FLAVOR_ENTRY.match(e.strip())
        if m:
            k = len([s for s in m.group(2).split(', ') if not s.startswith('usually ')]) if m.group(2) else 1
            have += int(m.group(3)) * k
    have += sum(int(x) for x in UNASSIGNED.findall(body))
    return [f'Flavor skill points short: {have} of {n} Hit Dice'] if have < n else []


MINDLESS = re.compile(r'\bInt\s+[—-]')
MINDLESS_HD = re.compile(r'\s*(\d+)(/\d+)?')


def mindless(rel, data):
    """A mindless creature gets 1 skill point per Hit Die, all in one skill (Monster Types, ^mindless; Mindless Racial
    Bonuses): in monsters/ but monsters/abilities/, a note with Int — has skills, and its `skill-ranks` has exactly
    one skill with ranks, equal to its Hit Dice (a fraction of a Hit Die counts as 1)."""
    if not rel.startswith('monsters/') or rel.startswith('monsters/abilities/'):
        return []
    if not MINDLESS.search(str(data.get('abilities') or '')):
        return []
    if str(data.get('skills') or '—').strip() in ('—', '-', ''):
        return ['mindless: no skills (1 rank per Hit Die in one skill)']
    m = MINDLESS_HD.match(LINK_TEXT.sub(lambda x: x.group(1) or x.group(2), str(data.get('hit-dice') or '')))
    hd = 1 if not m or m.group(2) else max(1, int(m.group(1)))
    ranked = [e.strip() for e in re.split(r',\s*(?![^()]*\))', str(data.get('skill-ranks') or ''))
              if re.search(r' [1-9]\d*$', e.strip())]
    if len(ranked) != 1:
        return [f'mindless: ranks in {len(ranked)} skills, not one']
    n = int(ranked[0].rsplit(' ', 1)[1])
    return [] if n == hd else [f'mindless: {n} ranks, not its {hd} Hit Dice']


OLD_AFFLICTION = re.compile(r'\b(?:initial|secondary)\s+damage\b|\bincubation\s+period\b'
                            r'|\b\d+(?:d\d+)?\s+(?:Str|Dex|Con|Int|Wis|Cha)\s*/\s*\d+(?:d\d+)?\s+(?:Str|Dex|Con|Int|Wis|Cha)\b',
                            re.I)
NOT_AFFLICTIONS = {'class-options/discoveries/Sticky Bomb (Discovery).md', 'spells/Greater Iron Shards.md',
                   'design-notes/Converting Material.md'}   # it converts the old format (CG 1.1)


def old_affliction(rel, body):
    """3.5's poison or disease format left in a note (Monster Poisons, MP 1): Afflictions' affliction block replaced
    it, and its old reading rule is gone."""
    if rel in NOT_AFFLICTIONS:
        return []
    text = re.sub(r'<!--.*?-->|%%.*?%%', '', strip_code(body), flags=re.S)
    return [f"3.5's affliction format (use the affliction block: Afflictions): {' '.join(m.group(0).split())}"
            for m in OLD_AFFLICTION.finditer(text)]


OLD_LIGHT = re.compile(r'shadowy (?:illumination|light)|clear(?:ly)? illuminat\w*|clear illumination'
                       r'|dim illumination|dimly illuminat\w*|bright illumination|clearly lit', re.I)


def old_light(rel, body):
    """3.5's light terms in a note (Light Levels, LL 2): Vision and Light's four levels replaced them.
    unearthed-arcana/, kept as printed, may have them."""
    if rel.startswith('unearthed-arcana/'):
        return []
    return [f"3.5's light term (use Vision and Light's levels): {m.group(0)}" for m in OLD_LIGHT.finditer(body)]


OLD_DISADVANTAGE = re.compile(
    r'\*\*disadvantage\*\*|\bwith disadvantage\b|\bdisadvantage on (?:(?:the|its|his|her|an?|that|this) )?(?:attack|roll|check)'
    r'|\b(?:has|have|gains?|gives?|grants?|takes?) disadvantage\b', re.I)


def old_disadvantage(rel, body):
    """"Disadvantage" as a game term (Rerolls, RR 3, workshop #529): Basics' Fortune and Misfortune is the one name
    for rolling twice and taking the worse. unearthed-arcana/, kept as printed, may have it."""
    if rel.startswith('unearthed-arcana/'):
        return []
    text = re.sub(r'<!--.*?-->|%%.*?%%', '', strip_code(body), flags=re.S)
    return [f"disadvantage as a game term (use misfortune: Basics, Fortune and Misfortune): {m.group(0)}"
            for m in OLD_DISADVANTAGE.finditer(text)]


OLD_ABILITY_DAMAGE = re.compile(
    r'\b[Tt]emporary\s+(?:Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma|Str|Dex|Con|Int|Wis|Cha)\b'
    r'|\b[Tt]emporary\s+ability\s+damage\b|\(temporary\s+damage,|\b[Pp]ermanent\s+ability\s+damage\b')


def old_ability_damage(rel, body):
    """3.5's "temporary" ability damage in a note (Temporary Ability Damage, TAD 1): ability damage is always
    temporary (Ability Damaged), and permanent loss is drain. Converting Material names the old wording."""
    if rel == NOTE_CG:
        return []
    return [f"3.5's temporary ability damage (write it as ability damage: Ability Damaged): {' '.join(m.group(0).split())}"
            for m in OLD_ABILITY_DAMAGE.finditer(body)]


KI_POOL_NOTE = 'rules/Ki Pool.md'
KI_POOL_REPEAT = re.compile(r'ki\s+pool\s+is\s+replenished\s+each\s+morning|ki\s+points\s+replenish\s+at\s+the\s+start\s+of'
                            r'\s+each\s+day|levels\s+in\s+another\s+class\s+that\s+grants\s+points\s+to\s+a\s+ki\s+pool', re.I)
KI_POOL_CLASS_LINK = re.compile(r'\[\[rangoric-srd/classes/(?:Monk#\^monk-ki-pool|Ninja#\^ninja-ki-pool)(?:\\?\|([^\]]*))?\]\]')
KI_POOL_ANY = ('feats/', 'magic-items/', 'epic/feats/', 'epic/magic-items/', 'equipment/', 'rules/', 'skills/', 'spells/')


OLD_RACE_TERM = re.compile(r'\b(?:racial (?:bonus(?:es)?|penalt(?:y|ies)|traits?|hit dic?e|hd|archetypes?)'
                           r'|race traits?|race points?|subraces?)\b', re.I)
RACE_ID_KEYS = ('srd-type', 'tags', 'sum-of', 'trait-type', 'home', 'goes-on', 'cards')


def old_race_term(rel, data, body):
    """The game term is ancestry (Ancestry Rename, #855): OLD_RACE_TERM outside code and link targets."""
    if exempt(rel) or rel.startswith('tags/'):
        return []
    values = ' '.join(str(v) for k, v in data.items() if k not in RACE_ID_KEYS)
    text = WIKI.sub(lambda m: m.group(0)[:-2].split('|', 1)[1] if '|' in m.group(0) else ' ', strip_code(body) + ' ' + values)
    return [f'says race, not ancestry: {m.group(0)}' for m in OLD_RACE_TERM.finditer(text)]


OLD_RACE_IDS = {'race', 'racial', 'prestige-race', 'racial-trait', 'trait-type/race', 'racial-ability'}
OLD_RACE_ID_KEYS = ('srd-type', 'tags', 'tag', 'trait-type', 'type', 'sum-of', 'deck', 'id')


def old_race_id(data):
    """The ids #876 renamed (Ancestry ids): race-points, and race, racial and the rest as an id value, anywhere in
    the frontmatter, cards included."""
    found = []

    def walk(v, key=None):
        if isinstance(v, dict):
            for k, x in v.items():
                if k == 'race-points':
                    found.append('race-points (now ancestry-points)')
                walk(x, k)
        elif isinstance(v, list):
            for x in v:
                walk(x, key)
        elif isinstance(v, str) and key in OLD_RACE_ID_KEYS:
            if v in OLD_RACE_IDS or v.startswith('racial-trait/'):
                found.append(f'{key}: {v}')

    walk(data)
    return [f'old ancestry id: {f} (Ancestry ids, #876)' for f in found]


def ki_pool(rel, body):
    """Ki pools share one note, Ki Pool (One Home for the Ki Pool, KP 1): no other note restates its refill or how
    pools combine, and a feat's Prerequisites or an item's construction line that needs a ki pool links it, not a class's
    (a label naming the monk or ninja may). Emphasis and non-breaking spaces are folded first."""
    if rel == KI_POOL_NOTE or rel.startswith('unearthed-arcana/'):
        return []
    plain = body.replace('\u00a0', ' ').replace('_', '')
    out = [f'repeats the Ki Pool rules (point to Ki Pool): {" ".join(m.group(0).split())}' for m in KI_POOL_REPEAT.finditer(plain)]
    if rel.startswith(KI_POOL_ANY):   # requirement lines: a feat's Prerequisites, an item's construction line
        for line in body.split('\n'):
            if line.startswith('- **Prerequisites**') or 'creator must have' in line:
                out += [f"links a class's ki pool where any ki pool is meant (link Ki Pool): {m.group(0)}"
                        for m in KI_POOL_CLASS_LINK.finditer(line)
                        if not any(w in (m.group(1) or '').lower() for w in ('monk', 'ninja'))]
    return out


RACE_PERKS = re.compile(r'^Perks:\s*$', re.M)


def ancestry_perks(rel, data, body):
    """An ancestry note still listing "Perks:" (Racial Traits Grouped by Effect, Wilson 2026-11-28): its ability scores
    are one "Ability Scores:" line and its traits an "Ancestry Traits:" list (Ancestries Note Rules)."""
    if not rel.startswith('ancestries/') or data.get('srd-type') != 'ancestry':
        return []
    return ['"Perks:" list (use Ability Scores and Ancestry Traits: Ancestries Note Rules)'] if RACE_PERKS.search(body) else []


RAGE_POWER_CLASSES = {'Barbarian': '[[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|barbarian]]',
                      'Skald': '[[rangoric-srd/classes/Skald#^skald-rage-powers|skald]]'}
RAGE_POWER_LINE = re.compile(r'_A \[\[rangoric-srd/class-options/rage-powers/Rage Powers\|rage power\]\]'
                             r'(?: \((?:Ex|Su)\))? of (.+)\._')


def rage_power_line(data, body):
    """A rage power note's first line under its heading (Rage Power First Lines, RPF 2; Class Options Note Rules):
    it links the Rage Powers overview and names the classes in `class`, the barbarian first."""
    if data.get('option-type') != 'rage-power':
        return []
    lines = [s.strip() for s in body.split('\n') if s.strip()]
    first = lines[1] if len(lines) > 1 and lines[0].startswith('# ') else (lines[0] if lines else '')
    m = RAGE_POWER_LINE.fullmatch(first)
    if not m:
        return ['first line isn\'t the rage power form: the Rage Powers overview link, (Ex), (Su) or no type, then the classes (Class Options Note Rules)']
    cls = data.get('class')
    cls = [cls] if isinstance(cls, str) else list(cls or [])
    if any(c not in RAGE_POWER_CLASSES for c in cls) or 'Barbarian' not in cls:
        return [f'rage power class not in the first-line rule: {show(data.get("class"))} (Class Options Note Rules)']
    want = ' and '.join(f'the {RAGE_POWER_CLASSES[c]}' for c in sorted(cls, key=list(RAGE_POWER_CLASSES).index))
    return [] if m.group(1) == want else ['first line doesn\'t name the classes in `class` (Class Options Note Rules)']


def option_type_kebab(data):
    """A class option's `option-type` is kebab-case, like a tag (Class Options Note Rules; Wilson, 2026-12-05)."""
    ot = data.get('option-type')
    if data.get('srd-type') != 'class-option' or not isinstance(ot, str):
        return []
    if re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', ot):
        return []
    return [f'option-type not kebab-case: {show(ot)} (Class Options Note Rules)']


ALIGNMENT = {'Chaotic': 'chaotic', 'Lawful': 'lawful', 'Good': 'good', 'Evil': 'evil'}


def alignment_tags(data):
    """A note's alignment tags against its descriptors (Chaos and Law Descriptors): each of Chaotic, Lawful, Good
    and Evil in `descriptor:` has its tag, and no alignment tag is there without its descriptor."""
    if 'descriptor' not in data:
        return []
    vals = data.get('descriptor') or []
    vals = [str(v) for v in (vals if isinstance(vals, list) else [vals])]
    tags = data.get('tags') or []
    tags = [str(t) for t in (tags if isinstance(tags, list) else [tags])]
    want = {ALIGNMENT[v] for v in vals if v in ALIGNMENT}
    have = {t for t in tags if t in ALIGNMENT.values()}
    return ([f'descriptor {d.capitalize()} without the tag {d}' for d in sorted(want - have)]
            + [f'tag {d} without the descriptor {d.capitalize()}' for d in sorted(have - want)])


SCHOOL_LINE = re.compile(r'^\s*([a-z]+)\s*(?:\(([^)]*)\))?\s*(?:\[([^\]]*)\])?\s*$', re.I)
SPELL_DESCRIPTORS = {'acid', 'air', 'cold', 'cold-iron', 'curse', 'darkness', 'death', 'disease', 'earth', 'electricity',
                     'emotion', 'fear', 'fire', 'force', 'language-dependent', 'light', 'mind-affecting', 'pain',
                     'poison', 'ruse', 'shadow', 'sonic', 'teleportation', 'transportation', 'water'}


def school_tags(data):
    """A note's school, subschool, discipline and descriptor tags against its properties (Tags on Everything): each
    value has its tag, and no such tag is there without its value. A word of power's `school:` is its school line."""
    if 'school' not in data and 'discipline' not in data:
        return []
    def slug(v):
        return re.sub(r'\s+', '-', str(v).strip().lower())
    def listed(v):
        return [] if v is None else [str(x) for x in (v if isinstance(v, list) else [v])]
    def subs(v):
        v = re.sub(r';\s*see text', '', str(v), flags=re.I)
        return [x for x in re.split(r',| or ', v) if x.strip()]
    want = set()
    if data.get('srd-type') == 'word-of-power':
        m = SCHOOL_LINE.match(str(data.get('school')))
        if not m:
            return [f"school line {data.get('school')!r} not read (Tags on Everything)"]
        want.add('school/' + slug(m.group(1)))
        want |= {'subschool/' + slug(x) for x in subs(m.group(2) or '')}
        desc = [x for x in (m.group(3) or '').split(',') if x.strip()]
    else:
        want |= {'school/' + slug(v) for v in listed(data.get('school'))}
        want |= {'discipline/' + slug(v) for v in listed(data.get('discipline'))}
        for k in ('subschool', 'subdiscipline'):
            if data.get(k):
                want |= {'subschool/' + slug(x) for x in subs(data[k])}
        desc = listed(data.get('descriptor'))
    # a word of power's alignment descriptors are in its school line, which alignment_tags doesn't read
    names = SPELL_DESCRIPTORS | (set(ALIGNMENT.values()) if data.get('srd-type') == 'word-of-power' else set())
    want |= {slug(x) for x in desc if slug(x) in names}
    tags = {str(t) for t in listed(data.get('tags'))}
    have = {t for t in tags if t.split('/')[0] in ('school', 'subschool', 'discipline') and '/' in t
            or t in names}
    return ([f'no tag {t} for its school, subschool, discipline or descriptor (Tags on Everything)' for t in sorted(want - have)]
            + [f'tag {t} without the school, subschool, discipline or descriptor (Tags on Everything)' for t in sorted(have - want)])



def cantrip_tags(data):
    """Spell cards whose `cantrip` tag and 0-level `spell-level/<list>-0` tags disagree (tags/cantrip)."""
    out = []
    for card in data.get('cards') or []:
        if not isinstance(card, dict):
            continue
        tags = card.get('tags') or []
        tags = [str(t) for t in (tags if isinstance(tags, list) else [tags])]
        zero = any(re.fullmatch(r'spell-level/.+-0', t) for t in tags)
        if zero and 'cantrip' not in tags:
            out.append(f"card {card.get('id')} is 0-level on a list and has no tag cantrip (tags/cantrip)")
        elif 'cantrip' in tags and not zero:
            out.append(f"card {card.get('id')} has the tag cantrip and is 0-level on no list (tags/cantrip)")
    return out


MONSTER_SUBTYPES = set(['adlet', 'aeon', 'agathion', 'air', 'angel', 'aquatic', 'archon', 'asura', 'augmented', 'avian', 'azata', 'behemoth', 'boggard', 'canine', 'caprine', 'catfolk', 'changeling', 'chaotic', 'clockwork', 'cold', 'daemon', 'dark-folk', 'deep-one', 'demodand', 'demon', 'derro', 'devil', 'dhampir', 'div', 'dwarf', 'earth', 'elemental', 'elf', 'evil', 'extraplanar', 'feline', 'fire', 'giant', 'gnoll', 'gnome', 'goblinoid', 'good', 'great-old-one', 'grippli', 'halfling', 'human', 'incorporeal', 'inevitable', 'kaiju', 'kami', 'kasatha', 'kitsune', 'kyton', 'lawful', 'leshy', 'maenad', 'native', 'nightling', 'nightshade', 'oni', 'orc', 'protean', 'psionic', 'psychopomp', 'qlippoth', 'rakshasa', 'ratfolk', 'reptilian', 'sasquatch', 'shapechanger', 'skulk', 'swarm', 'tengu', 'vanara', 'vishkanya', 'water', 'xeph'])


def monster_tags(data):
    """A monster's type and subtype tags against creature-type: and subtypes: (Tags on Everything)."""
    if 'creature-type' not in data or data.get('srd-type') != 'monster':   # armies use creature-type otherwise
        return []
    def tag(v):
        v = str(v).strip()
        if v in ('Unknown', 'Any'):
            return None
        return 'augmented' if v.startswith('Augmented') else re.sub(r'\s+', '-', v.lower())
    m = re.fullmatch(r'\s*([^()]+?)\s*(?:\(([^)]*)\))?\s*', str(data['creature-type']))
    if not m:
        return [f"creature-type {data['creature-type']!r} not read (Tags on Everything)"]
    typ = re.sub(r'\s+', '-', m.group(1).lower())
    retyped = {'giant': 'humanoid', 'elemental': 'outsider'}   # subtypes in Monster Types (^retyped)
    subs = data.get('subtypes') or []
    subs = ([m.group(1)] if typ in retyped else []) + ([m.group(2)] if m.group(2) else []) + [str(x) for x in (subs if isinstance(subs, list) else [subs])]
    want = {'creature-type/' + retyped.get(typ, typ)} | {t for t in map(tag, subs) if t}
    tags = data.get('tags') or []
    tags = {str(t) for t in (tags if isinstance(tags, list) else [tags])}
    have = {t for t in tags if t.startswith('creature-type/') or t in MONSTER_SUBTYPES}
    return ([f'no tag {t} for its creature type or subtype (Tags on Everything)' for t in sorted(want - have)]
            + [f'tag {t} without the creature type or subtype (Tags on Everything)' for t in sorted(have - want)])


FAMILY_KEYS = {'option-type': 'option-type', 'trait-type': 'trait-type', 'affliction-type': 'affliction-type',
               'trap-type': 'trap-type', 'kind': 'ability-kind', 'ability-type': 'ability-type'}


def family_tags(data):
    """A note's family tags against the properties they mirror (Tags on Everything): `<property>/<value>` for each
    value, and none without it. `kind` counts only on monster abilities."""
    want = set()
    for k, fam in FAMILY_KEYS.items():
        if k not in data or (k == 'kind' and data.get('srd-type') != 'monster-ability'):
            continue
        v = data[k]
        for x in (v if isinstance(v, list) else [v]):
            want |= {fam + '/' + re.sub(r'\s+', '-', y.strip().lower()) for y in re.split(r'\s+or\s+', str(x)) if y.strip()}
    tags = data.get('tags') or []
    tags = {str(t) for t in (tags if isinstance(tags, list) else [tags])}
    have = {t for t in tags if t.split('/')[0] in FAMILY_KEYS.values() and '/' in t}
    return ([f'no tag {t} for its {t.split("/")[0]} (Tags on Everything)' for t in sorted(want - have)]
            + [f'tag {t} without the property it mirrors (Tags on Everything)' for t in sorted(have - want)])


EDITION = re.compile(r"\(3\.5\)"
                     r"|(?<![\d.|])\b3\.[05](?:’s|'s)?(?=[\s’'*]|$)(?! for d)")


def edition_names(rel, body):
    """Edition names in a note's text (Edition Labels on Main): what a reader sees, link targets dropped, rows of
    numbers skipped. legal/, the Changelog and the Note Rules notes are exempt.
    Converting Material may say "3.5 SRD", as what it converts from (Conversion Guide 0.1): only that phrase, and only
    in that note; a bare 3.5 there still counts."""
    if rel.startswith('legal/') or rel == 'Changelog.md' or rel.endswith(' Note Rules.md'):
        return []
    out = []
    for line in body.split('\n'):
        vis = re.sub(r'\[\[[^\]|]*\\?\|', '[[', line)
        vis = re.sub(r'\[\[[^\]|]*/([^\]|/]*)\]\]', r'[[\1]]', vis)
        if rel == 'design-notes/Converting Material.md':
            vis = vis.replace('3.5 SRD', 'SRD')   # Conversion Guide 0.1
        if vis.lstrip().startswith('|') and re.fullmatch(r'[|\s\w.*]+', vis) and not re.search('[A-Za-z]{3}', vis):
            continue   # a row of numbers
        out += [f'edition name: {m.group(0)} -- {vis.strip()[:80]}' for m in EDITION.finditer(vis)]
    return out


TWO_SKILL = {
    'skill': re.compile(r"\[\[rangoric-srd/skills/[^\]|]*\\?\|([^\]]*)\]\]"),
    'bonus': re.compile(r"\+\d+ (?:\w+ )?bonus (?:on|to)\b"),
    'target': re.compile(r"bonus (?:on|to) (?:all )?(.*?)(?:\.|;|,? and (?:a|an|you|can)\b|$)"),
    'more': re.compile(r"bonus (?:on|to) .*?,? and (?:a|an|you|can)\b"),
    'situation': re.compile(r"\b(when|whenever|against|while|as long as|made to|to (?:identify|recall|avoid|resist"
                            r"|climb|swim|catch|maintain))\b|\bgrant\b", re.I),
    'step_up': re.compile(r"10 or more ranks|increases to \+\d"),
    'benefit': re.compile(r"^(?:\*\*)?Benefits?(?:\*\*)?:\s*(.*?)(?=^(?:\*\*)?(?:Special|Normal|Prerequisites?|Note)"
                          r"(?:\*\*)?:|^This feat is part of|^#|\Z)", re.S | re.M),
}


def two_skill_feat(rel, body):
    """A feat whose whole Benefit is a bonus on two or more skills (Two-Skill Feats): it's Reciprocal Knowledge."""
    if not (rel.startswith('feats/') and rel.count('/') == 1 or rel.startswith('epic/feats/') and rel.count('/') == 2) \
            or rel == 'feats/Reciprocal Knowledge.md':
        return []
    m = TWO_SKILL['benefit'].search(body)
    if not m:
        return []
    two = other = 0
    for s in (s.strip() for s in re.split(r"(?<=\.)\s+(?=[A-Z_*])", m.group(1)) if s.strip()):
        names = [n for t in TWO_SKILL['target'].findall(s) for n in TWO_SKILL['skill'].findall(t)]
        if TWO_SKILL['bonus'].search(s) and len(names) >= 2:
            two += 1
            if TWO_SKILL['situation'].search(s) or TWO_SKILL['more'].search(s):
                other += 1
        elif not TWO_SKILL['step_up'].search(s):
            other += 1
    if two and not other:
        return ['a +2/+2 two-skill feat: use Reciprocal Knowledge (SRD Content Rules: Feats)']
    return []


LANGUAGE = {
    'line': re.compile(r'\b(?:speaks?|(?:Automatic|Bonus) Languages:)\s+([^.\n]+)'),
    'split': re.compile(r',\s*(?:and\s+|or\s+)?|\s+and\s+|\s+or\s+'),
    'word': re.compile(r'[A-Z][a-z]+(?: Sign Language)?'),
    'not': {'Linguistics', 'Languages'},
}
LANGUAGES = set()


def table_languages():
    """The language names in Linguistics' table (Protean Language)."""
    if 'skills/Linguistics.md' not in files:
        return set()
    return set(re.findall(r'^\| ([A-Z][\w ]*?) +\|', read('skills/Linguistics.md'), re.M)) - {
        'Language', 'Task', 'Writing Results'}


def languages(rel, body):
    """Languages a note's language lines name that Linguistics' table lacks (Protean Language)."""
    if rel == 'Changelog.md' or not LANGUAGES:
        return []
    out = []
    for m in LANGUAGE['line'].finditer(re.sub(r'\[\[[^\]]*\]\]', '', strip_code(body))):
        words = [w.strip(' *_') for w in LANGUAGE['split'].split(m.group(1))]
        named = [w for w in words if LANGUAGE['word'].fullmatch(w) and w not in LANGUAGE['not']]
        if len(named) < max(1, len(words) // 2):   # mostly not a language list ("speak with outsiders")
            continue
        out += [f'language not in Linguistics\' table: {w}' for w in named if w not in LANGUAGES]
    return list(dict.fromkeys(out))


LINNORM = re.compile(r'linnorm', re.I)


def linnorm(rel, text):
    """"linnorm" in a note, outside links into the sources (Linnorm to Lindwurm). legal/ and the Changelog are exempt."""
    if rel.startswith('legal/') or rel == 'Changelog.md':
        return []
    text = re.sub(r'\[\[path srd 3\.5/[^\]]*\]\]', '', text)
    return [f'linnorm (the SRD says lindwurm) -- {line.strip()[:80]}' for line in text.split('\n')
            if LINNORM.search(line)]


BACKGROUND = {
    'old': re.compile(r'\b(Craft|Profession|Lore|Perform)(?:\]\])?\s?\(([^()\n]{1,80})\)'),
    'new': re.compile(r'\b(Background|Performance)(?:\]\])?\s?\(([^()\n]{1,80})\)'),
    'noise': re.compile(r'^(Int|Wis|Cha|Str|Dex|Con|Intelligence.*|Wisdom.*|Charisma.*|Ex|Su|Sp|M|M F|E|Quality|'
                        r'Investigator Talent|Exploit|Hex|major|minor|DC \d+|(Int|Wis|Cha); .*)$'),
    'split': re.compile(r',\s*(?:and |or )?|\s+or\s+|\s+and\s+'),
    'placeholder': re.compile(r'^(any|all|choose|chosen|your|one|two|three|several|the|its|item|determined|varies)\b'
                              r'|\b(craft|crafts|profession|professions|lore)$', re.I),
}


def background_lists():
    """Background's Subjects lists and Performance's categories (Background Skill, BG 1)."""
    bg = read('skills/Background.md') if 'skills/Background.md' in files else ''
    subj = bg.split('## Subjects', 1)[1].split('\n## ', 1)[0] if '## Subjects' in bg else ''
    perf = read('skills/Performance.md') if 'skills/Performance.md' in files else ''
    return ({m.lower() for m in re.findall(r'^- \*\*([^*]+)\*\*:', subj, re.M)},
            {m.lower() for m in re.findall(r'^- ([A-Z][a-z]+(?: instruments)?) \(', perf, re.M)})


BACKGROUND_EXEMPT = {'Changelog.md', 'unearthed-arcana/Alternate Crafting and Profession Rules.md',
                     'design-notes/Converting Material.md'}   # it converts the old skills (CG 1.1)


def background_subjects(rel, body):
    """Old Craft, Profession, Lore and Perform subjects, and Background and Performance subjects not on their note's
    list (Background Skill, BG 1). The Changelog and the alternate rules kept as they are (BG 4.2) are exempt."""
    if rel in BACKGROUND_EXEMPT or not BACKGROUND_LISTS[0]:
        return []
    text = re.sub(r'<!--.*?-->|%%.*?%%', '', strip_code(body), flags=re.S)
    text = re.sub(r'\[\[[^\]|]*\\?\|', '[[', text)
    out = []
    for m in BACKGROUND['old'].finditer(text):
        if not BACKGROUND['noise'].match(m.group(2).strip()):
            out.append(f'{m.group(1)} ({m.group(2)}) is Background or Performance now (see skills/Background)')
    for m in BACKGROUND['new'].finditer(text):
        if BACKGROUND['noise'].match(m.group(2).strip()):
            continue
        listed = BACKGROUND_LISTS[0] if m.group(1) == 'Background' else BACKGROUND_LISTS[1]
        for part in BACKGROUND['split'].split(m.group(2)):
            part = re.sub(r'^usually ', '', part.strip().strip('*_'), flags=re.I)
            if part and not BACKGROUND['placeholder'].search(part) and part.lower() not in listed:
                out.append(f'{m.group(1)} subject not on its note\'s list: {part}')
    return list(dict.fromkeys(out))


LETTER_LIST = re.compile(r'monsters/(Monsters [A-Z][a-z]?( to [A-Z][a-z]?)?|All Monsters)\.md')


def letter_list(rel):
    """A hand-kept monster list, which Monsters Index.base replaced (Monster Letter Lists as Bases, LB 1)."""
    return ['a hand-kept monster list; Monsters Index.base lists every monster (embedded in Monsters)'] \
        if LETTER_LIST.fullmatch(rel) else []


SLIPS = [(re.compile(r'(?<![.\]/])(?<!\.\.)\.\.(?![./])'), 'a doubled full stop'), (re.compile(r',,'), 'a doubled comma')]


def slips(rel, text):
    """Doubled full stops and commas in a note's text, outside code and comments (Small Text Fixes)."""
    if rel == 'Changelog.md':
        return []
    text = re.sub(r'<!--.*?-->|%%.*?%%', '', strip_code(text), flags=re.S)
    return [f'{name} -- {line.strip()[max(0, m.start() - 40):m.end() + 20]}' for line in text.split('\n')
            for pat, name in SLIPS for m in pat.finditer(line.strip())]


RUN_TOGETHER = re.compile(r'\]\]\[\[')


def run_together(rel, body):
    """Two links run together ("]][["), outside code and comments (Other Overview Bases, OB 1)."""
    if rel == 'Changelog.md':
        return []
    text = re.sub(r'<!--.*?-->|%%.*?%%', '', strip_code(body), flags=re.S)
    return [f'links run together: {line.strip()[max(0, m.start() - 60):m.end() + 60]}' for line in text.split('\n')
            for m in RUN_TOGETHER.finditer(line.strip())]


TABLE_LINK = re.compile(r'\[\[[^\]\n]*?(?<!\\)\|')


def table_links(rel, body):
    """A wikilink in a table row whose | isn't escaped as \\|: the row splits at it, and Prettier then pads it into a
    broken link (Retro 2026-11-27: five monster and patron tables)."""
    return [f'unescaped | in a link in a table row: {m.group(0)[:80]}' for line in strip_code(body).split('\n')
            if ROW.match(line) for m in TABLE_LINK.finditer(line)]


SPELL_ABBR = {'Sor/Wiz': 'Sorcerer and Wizards', 'Wiz': 'Sorcerer and Wizards', 'Psy': 'Psychic', 'Wit': 'Witch',
              'Clr': 'Cleric', 'Brd': 'Bard', 'Hun': 'Hunter', 'Occ': 'Occultist', 'Drd': 'Druid', 'Mes': 'Mesmerist',
              'Inq': 'Inquisitor', 'Spi': 'Spiritualist', 'Mag': 'Magus', 'Sha': 'Shaman', 'Med': 'Medium',
              'Alc': 'Alchemist Formula', 'Sum': 'Summoner', 'Rgr': 'Ranger',
              'Blr': 'Bloodrager', 'Pal': 'Paladin', 'Apl': 'Antipaladin', 'Tot': 'Totem Mage'}
SPELL_LIST = re.compile(r'spells/(.+?)(?: Spell List| List)\.md')
SPELL_LINK = re.compile(r'\[\[rangoric-srd/spells/([^\]\\|]+)\\\|([^\]]*)\]\]\s*(?:\(([^)]*)\))?')
SPELL_INDEX = re.compile(r'Spells [A-Z](?: to [A-Z])?')
SPELL_LEVEL = re.compile(r'#+\s*(\d+)(?:st|nd|rd|th)?-Level')
SPELL_NOTES = None   # spell name -> ({list: level}, has XP), read once


def spell_notes():
    global SPELL_NOTES
    if SPELL_NOTES is None:
        SPELL_NOTES = {}
        for rel in files:
            if not (rel.startswith('spells/') and rel.endswith('.md') and rel.count('/') == 1):
                continue
            fm = split(read(rel))[0] or ''
            if not re.search(r'^srd-type: "?spell"?\s*$', fm, re.M):
                continue
            def items(key):
                m = re.search(r'^%s:\n((?:[ \t]+- .*\n?)+)' % key, fm + '\n', re.M)
                return re.findall(r'- "?([^"\n]+)"?', m.group(1)) if m else []
            levels = {}
            for x in items('level'):
                m = re.match(r'(.+?)\s*(\d+)$', x)
                if m and m.group(1) in SPELL_ABBR:
                    levels[SPELL_ABBR[m.group(1)]] = int(m.group(2))
            SPELL_NOTES[rel[len('spells/'):-3]] = (levels, any('XP' in c for c in items('components')))
    return SPELL_NOTES


DF_LINE = re.compile(r'^(?:- \*\*Components\*\*: |\*\*Components:\*\* |Components: ).*\bDF\b', re.M)


def divine_focus(rel, data, body):
    """No spell lists a divine focus: it is part of the caster (Magic Overview, Divine Focus; #773, PSW 6)."""
    if rel.startswith('epic/') or '(Epic)' in rel or 'to-develop' in data or 'spellcraft-dc' in data:
        return []   # epic notes are left alone (#773, question 12)
    comps = data.get('components') or []
    if any('DF' in str(c) for c in comps) or (rel.startswith('spells/') and DF_LINE.search(body)):
        return ['a spell lists DF; the divine focus is part of the caster (Magic Overview, Divine Focus)']
    return []


def spell_list(rel, body):
    """A class spell list's slips (Spell List Cleanup, LC 1): a blank Brief Description, a link to an index note, a
    spell missing from the list (or level) its note's `level` names or on a list its `level` doesn't name, and an X
    marker that doesn't match the note's XP component."""
    m = SPELL_LIST.fullmatch(rel)
    if not m:
        return []
    cls, notes, out, on_list, level = m.group(1), spell_notes(), [], {}, None
    for line in strip_code(body).split('\n'):
        h = SPELL_LEVEL.match(line) or re.match(r'#+\s*(0)-Level', line)
        if h:
            level = int(h.group(1))
            continue
        if not ROW.match(line):
            continue
        row = [c.strip() for c in re.split(r'(?<!\\)\|', line.strip())[1:-1]]
        for lk in SPELL_LINK.finditer(line):
            target, label, marker = lk.group(1), lk.group(2), (lk.group(3) or '').split()
            if SPELL_INDEX.fullmatch(target):
                out.append(f'spell list links an index note: {label} -> {target}')
                continue
            on_list.setdefault(target, set()).add(level)
            if row and not row[-1]:
                out.append(f'spell list row has no Brief Description: {target}')
            if target in notes:
                xp = 'X' in marker or label.endswith('(X)')
                if xp != notes[target][1]:
                    out.append(f'spell list X marker doesn\'t match the note\'s XP component: {target}')
                if cls not in notes[target][0]:
                    out.append(f'spell on the list but its level doesn\'t name {cls}: {target}')
    for spell, (levels, _) in sorted(notes.items()):
        if cls in levels and levels[cls] not in on_list.get(spell, set()):
            out.append(f'spell missing from the list at level {levels[cls]}: {spell}')
    return out


PATRON_ROW = re.compile(r'^\| *(\d+)(?:st|nd|rd|th) *\| *\[\[rangoric-srd/([^\]|\\]+)', re.M)


def patron_spells(data, body):
    """A patron's table and the cards that hold its spells differ."""
    if 'option-type/patron' not in (data.get('tags') or []):
        return []
    rows = [(int(level), note) for level, note in PATRON_ROW.findall(body)]
    if [level for level, _ in rows] != list(range(2, 19, 2)):
        return [f'patron table: rows at witch levels {[level for level, _ in rows]}, not 2 to 18 by twos']
    cards, out = data.get('cards') or [], []
    for level, note in rows:
        tag = f'witch-patron-spell/{level // 2}'
        fm = split(read(f'{note}.md'))[0] if f'{note}.md' in files else None
        want = [c['id'] for c in (yaml.safe_load(fm or '') or {}).get('cards') or [] if c.get('base') == 'spell']
        have = [[x for d in c.get('decks') or [] if isinstance(d, dict) for x in d.get('cards') or []] for c in cards if tag in (c.get('tags') or [])]
        if len(want) != 1 or have != [want]:
            out.append(f'patron table: level {level} links {note} (spell cards {want}), its {tag} cards hold {have}')
    return out


def rule_problems(rel, data, body):
    """The note's problems against the written rules, in the checker's words (also its sweep-issues lines)."""
    if exempt(rel):
        return source_tables(rel, body) + table_links(rel, body)
    out = source_tables(rel, body) + table_links(rel, body) + save_wording(rel, body) + old_grapple(data, body)
    folder = folder_rules(rel)
    data = {k: v for k, v in data.items() if k not in ('sweep', 'sweep-issues')}
    out += regeneration_unnamed(rel, data, body)
    out += flavor_points(rel, data, body)
    out += mindless(rel, data)
    out += old_affliction(rel, body)
    out += old_light(rel, body)
    out += old_ability_damage(rel, body)
    out += old_disadvantage(rel, body)
    out += ki_pool(rel, body)
    out += alignment_tags(data)
    out += school_tags(data)
    out += cantrip_tags(data)
    out += monster_tags(data)
    out += family_tags(data)
    out += spell_list(rel, body)
    out += divine_focus(rel, data, body)
    out += ancestry_perks(rel, data, body)
    out += old_race_term(rel, data, body)
    out += old_race_id(data)
    out += rage_power_line(data, body)
    out += option_type_kebab(data)
    out += patron_spells(data, body)
    if 'all' in README_RULES:
        apply_table(README_RULES['all']['keys'], data, out)
    if 'all' in folder:
        apply_table(folder['all']['keys'], data, out)
        check_headings(rel, body, folder['all'], out)
    kinds = [k for k in folder if k != 'all']
    kind = data.get('srd-type')
    if kinds and kind is not None and kind != 'note-rules':   # a Note Rules note is held to the README only
        if str(kind) in folder:
            apply_table(folder[str(kind)]['keys'], data, out)
            check_headings(rel, body, folder[str(kind)], out)
        else:
            out.append(f'srd-type not in Note Rules: {show(kind)}')
    return list(dict.fromkeys(out))


TAG_KEYS = ('tags', 'tag', 'for-tags', 'pick-tags', 'count-cards-by-tags', 'count-subject-tags',
            'takes-ammunition')
TAG_NOTES = {f[len('tags/'):-len('.md')] for f in files if f.startswith('tags/') and f.endswith('.md') and f.count('/') == 1}
# a family's values are the `family/value` items its note lists ("- `weapon-group/axes`")
FAMILY_VALUES = {v for n in TAG_NOTES for v in re.findall(r'(?m)^- `(' + re.escape(n) + r'/[^`]+)`', read(f'tags/{n}.md'))}
# `for-tags` and `count-subject-tags` match an attack's damage types as tags: every word a card writes in `damage-types`
SUBJECT_KEYS = ('for-tags', 'count-subject-tags')


def damage_types():
    found = set()
    for f in files:
        if not f.endswith('.md'):
            continue
        text = read(f)
        head = text.split('\n---\n', 1)[0] if text.startswith('---\n') else ''
        for value in re.findall(r'(?m)^[ \t-]*damage-types:[ \t]*(.+)$', head):
            try:
                items = yaml.safe_load(value)
            except yaml.YAMLError:
                continue
            found.update(str(x) for x in (items if isinstance(items, list) else [items]) if isinstance(x, str))
    return found


DAMAGE_TYPES = damage_types()


def card_tags(o):
    """Every (key, name) under TAG_KEYS anywhere in a note's cards or top-level decks."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k in TAG_KEYS:
                yield from ((k, x) for x in (v if isinstance(v, list) else [v]) if isinstance(x, (str, int)))
            else:
                yield from card_tags(v)
    elif isinstance(o, list):
        for x in o:
            yield from card_tags(x)


def tag_names(data):
    """Names the note uses that have no note in tags/ (TG 6)."""
    used = [('srd-type', data['srd-type'])] if data.get('srd-type') is not None else []
    tags = data.get('tags') or []
    used += [('tag', x) for x in (tags if isinstance(tags, list) else [tags])]
    used += [(f'card {k}', x) for k, x in card_tags(data.get('cards') or [])]
    used += [(f'deck {k}', x) for k, x in card_tags(data.get('decks') if isinstance(data.get('decks'), list) else [])]
    out = []
    for k, x in used:
        x = str(x)
        if x.startswith('$'):  # a query card's param (`count-cards-by-tags: $class`), filled in when it's asked
            continue
        if k.split(' ')[-1] in SUBJECT_KEYS and x in DAMAGE_TYPES:  # a damage type, matched as a tag
            continue
        if k.endswith(' tag') and x.endswith('/*') and any(v.startswith(x[:-1]) for v in FAMILY_VALUES):
            continue  # a capacity row for every value of a family (`tag: spellcasting/*`; Card Frontmatter)
        if '/' in x and x not in FAMILY_VALUES:
            out.append(f"{k} {x} is not a value its family's note in tags/ lists (Tag Register)")
        elif '/' not in x and x not in TAG_NOTES:
            out.append(f'{k} {x} has no note in tags/ (Tag Register)')
    return list(dict.fromkeys(out))


def yaml_item(s):
    """A sweep-issues line as a YAML list item: plain where it loads back as itself, else double quoted."""
    try:
        if yaml.safe_load(s) == s and not re.search(r':\s|\s#', s):
            return s
    except yaml.YAMLError:
        pass
    return json.dumps(s, ensure_ascii=False)


# ---- the check ----

problems, warnings = [], []
marks = {}   # rel -> its problems, for --baseline
LANGUAGES = table_languages()
BACKGROUND_LISTS = background_lists()

for rel in sorted(f for f in files if f.endswith('.md')):
    if FOLDER and not rel.startswith(FOLDER.rstrip('/') + '/'):
        continue
    text = read(rel)
    links = problems if CHANGED is None or rel in CHANGED else warnings
    fm, body, err = split(text)
    data = {}
    if err:
        problems.append(f'{rel}: {err}'); continue
    if fm is not None:
        try:
            data = (yaml.load(fm, Loader=Strict) if fm.strip() else {}) or {}
            if not isinstance(data, dict):
                problems.append(f'{rel}: frontmatter is not a set of keys'); continue
        except yaml.YAMLError as e:
            problems.append(f'{rel}: frontmatter: {str(e).splitlines()[0]}'); continue
        for m in WIKI.finditer(fm):   # only links into the SRD
            if m.group(1).startswith(PREFIX) and not exists(m.group(1)):
                links.append(f'{rel}: frontmatter link has no target: [[{m.group(1)}]]')

    found = rule_problems(rel, data, body)
    problems.extend(f'{rel}: {p}' for p in letter_list(rel))
    links.extend(f'{rel}: {p}' for p in edition_names(rel, body))
    links.extend(f'{rel}: {p}' for p in slips(rel, text))
    links.extend(f'{rel}: {p}' for p in run_together(rel, body))
    links.extend(f'{rel}: {p}' for p in own_check(rel, body))
    links.extend(f'{rel}: {p}' for p in linnorm(rel, text))
    links.extend(f'{rel}: {p}' for p in two_skill_feat(rel, body))
    links.extend(f'{rel}: {p}' for p in languages(rel, body))
    problems.extend(f'{rel}: {p}' for p in background_subjects(rel, body))   # fails anywhere (BG 1.11)
    problems.extend(f'{rel}: {p}' for p in tag_names(data))   # fails anywhere (TG 6)
    marked = data.get('sweep') == 'failing'
    listed = data.get('sweep-issues') or []
    listed = [str(x) for x in listed] if isinstance(listed, list) else [str(listed)]
    if BASELINE:
        if found != (listed if marked else []) or ('sweep' in data and not marked) or ('sweep-issues' in data and not found):
            marks[rel] = found
    else:
        if 'sweep' in data and not marked:
            problems.append(f'{rel}: sweep is {show(data["sweep"])}; the only mark is `failing`')
        if 'sweep-issues' in data and not marked:
            problems.append(f'{rel}: sweep-issues without sweep: failing')
        if marked and rel in ADDED:
            problems.append(f'{rel}: a note this change adds can\'t be marked sweep: failing; fix it instead')
        for p in found:
            (warnings if marked and p in listed else problems).append(f'{rel}: {p}' + (' (marked failing)' if marked and p in listed else ''))
        if marked and not found:
            warnings.append(f'{rel}: no problems left; drop sweep and sweep-issues')
        elif marked:
            warnings.extend(f'{rel}: fixed, drop it from sweep-issues: {p}' for p in listed if p not in found)

    if rel == 'Changelog.md':
        continue
    links.extend(f'{rel}: {p}' for p in feat_link_problems(strip_code(body)))
    body = strip_code(body)
    for m in WIKI.finditer(body):
        t = m.group(1)
        if not t or ('/' in t and not t.startswith(PREFIX)):
            continue   # a heading in this note, or a source path
        if not exists(t):
            links.append(f'{rel}: link has no target: [[{t}]]')
    for m in MD.finditer(body):
        t = m.group(1)
        if re.match(r'[a-z]+:', t) or t.startswith('#'):
            continue
        p = os.path.normpath(os.path.join(os.path.dirname(rel), t.split('#')[0])).replace(os.sep, '/')
        p = p.replace('%20', ' ')
        if p not in files and p + '.md' not in files:
            links.append(f'{rel}: link has no target: ({t})')

if BASELINE:
    added = dropped = 0
    for rel, found in sorted(marks.items()):
        text = read(rel)
        if not text.startswith('---\n'):
            text = '---\n---\n' + text
        if found:
            text = F.set_key(text, 'sweep', 'failing', name=rel)
            text = F.set_key(text, 'sweep-issues', '\n' + '\n'.join(f'  - {yaml_item(p)}' for p in found), name=rel)
            added += 1
        else:
            text = F.remove_key(F.remove_key(text, 'sweep-issues', rel), 'sweep', rel)
            dropped += 1
        with open(os.path.join(ROOT, rel), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        print(f'marked {rel}: {"; ".join(found)}' if found else f'unmarked {rel}')
    print(f'baseline: {added} note(s) marked, {dropped} unmarked')
    sys.exit(0)

for w in warnings:
    print(f'::warning::{w}')
for p in problems:
    print(f'::error::{p}')
print(f'{len(problems)} problem(s); {len(warnings)} warning(s); {len([f for f in files if f.endswith(".md")])} notes')
sys.exit(1 if problems else 0)

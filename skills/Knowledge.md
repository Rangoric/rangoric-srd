---
srd-type: "overview"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: class-skill-knowledge-all
    name: "Class Skill: all Knowledge skills"
    decks:
      - id: knowledge-class-skills
        name: "Knowledge Class Skills"
        cards: [class-skill-arcana, class-skill-dungeoneering, class-skill-nature, class-skill-psionics, class-skill-psychic, class-skill-society, class-skill-tactics, class-skill-theology]
  - id: query-knowledge-skill
    name: "Knowledge Skill"
    tags: [query]
    steps:
      - count-subject-tags: knowledge
  - id: knowledge-unlocks
    name: "Knowledge Unlocks"
    tags: [skill-unlocks, unique]
    pick-tags: [skill-rank, knowledge]
---

# Knowledge

The Knowledge skills (the [[rangoric-srd/Tag Register|tag]] _knowledge_) each cover a body of lore, possibly an academic or even scientific discipline:

- Core skills: [[rangoric-srd/skills/Arcana|Arcana]], [[rangoric-srd/skills/Dungeoneering|Dungeoneering]], [[rangoric-srd/skills/Nature|Nature]], [[rangoric-srd/skills/Psionics (Skill)|Psionics]], [[rangoric-srd/skills/Psychic (Skill)|Psychic]], [[rangoric-srd/skills/Society|Society]], [[rangoric-srd/skills/Tactics|Tactics]], [[rangoric-srd/skills/Theology|Theology]].
- Flavor skill: [[rangoric-srd/skills/Background#Knowing a Subject|Background]], one narrow lore subject per skill.

These rules apply to every Knowledge skill.

**Check**: Answering a question within your field of study has a DC of 10 (for really easy questions), 15 (for basic questions), or 20 to 30 (for really tough questions).

You can also use a Knowledge skill to identify creatures (see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]]). Identifying spells, powers and magic items is [[rangoric-srd/skills/Mysticism|Mysticism]].

**Action**: Usually none. In most cases, making a Knowledge skill check doesn’t take an action—you simply know the answer or you don’t.

**Try Again**: No. The check represents what you know, and thinking about a topic a second time doesn’t let you know something that you never learned in the first place.

**Untrained**: An untrained Knowledge skill check is simply an Intelligence check. Without actual training, you know only common knowledge (DC 10 or lower).

**Epic Seeds**: 21 ranks in a Knowledge skill opens the epic seeds of that field; see [[rangoric-srd/epic/Developing Epic Spells#^seed-fields|Developing Epic Spells]].

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]]. These are shared by every Knowledge skill. Each Knowledge skill counts as its own skill for them, so a Signature Skill in Arcana gives Arcana’s unlocks only.

**5 Ranks**: When you successfully identify a creature, you gain one additional piece of information for every 5 ranks you possess in that Knowledge skill.

**10 Ranks**: When you successfully identify a creature, you gain a +1 competence bonus on attack rolls, opposed ability checks, skill checks, and caster level checks against creatures of that kind (e.g., glabrezu demons, but not other demons or evil outsiders) for 1 minute. This bonus increases by 1 for every 5 ranks beyond 10 you possess in that Knowledge skill.

**15 Ranks**: When you fail a Knowledge check, you can reroll the check at a –10 penalty. The competence bonus above also applies to defenses against exceptional, spell-like, or supernatural abilities used by creatures you identify.

**20 Ranks**: Whenever you attempt a Knowledge check, you can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the better result]].

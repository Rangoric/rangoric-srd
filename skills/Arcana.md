---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-30
tags: [core, knowledge]
cards:
  - id: arcana-rank
    name: "Arcana Rank"
    tags: [skill-rank, knowledge, trait-skill/mathematical-prodigy]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: arcana-rank
        minimum: 1
    on: Arcana
    type: ranks
    magnitude: 1
  - id: query-skill-arcana-trained
    name: "Arcana Trained"
    tags: [query]
    steps:
      - add-value: Arcana
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-arcana-class-bonus
    name: "Arcana Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-arcana-trained
      - multiply-value: Arcana
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-arcana-ability
    name: "Arcana Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-arcana
    name: "Arcana"
    tags: [query]
    steps:
      - add-value: [Arcana, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-arcana-ability
      - add-query: query-skill-arcana-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-arcana-untrained-use
    name: "Arcana Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-arcana-trained
      - add-value: [Arcana Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-arcana-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Arcana Usable Untrained"
    tags: [query]
    steps:
      - add-value: Arcana Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-arcana
    name: "Class Skill: Arcana"
    short-name: "Arcana"
    tags: [class-skill, class-skill/knowledge]
    on: Arcana
    type: class-skill
    magnitude: 1
---

# Arcana

Arcana covers ancient mysteries, magic traditions, arcane symbols, cryptic phrases, arcane magic, magical constructs, dragons and magical beasts. It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there.

**Identifying Creatures**: Arcana identifies magical constructs, dragons and magical beasts; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

**Identifying Magic**: Identifying an arcane spell or effect is a [[rangoric-srd/skills/Mysticism|Mysticism]] check; Arcana is what you know about arcane magic and its traditions.

**Unlocks**: Arcana uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).

## Occult Unlocks

Occult skill unlocks need the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat; see [[rangoric-srd/skills/Skills Overview#^occult-unlocks|Occult Skill Unlocks]] for who can use them and how often.

### Phrenology

You examine the skulls of intelligent creatures to analyze their psychological attributes, since the shape of the brain influences the shape of the skull.

**Items that help**: a [[rangoric-srd/equipment/gear/Phrenologist's Kit|phrenologist's kit]].

**Check**: Once per day, you can use your fingertips to examine the shape of a creature’s skull. Reading a skull takes 1 minute of concentration and scrutiny while you handle it. You can do this to a willing, [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] or paralyzed creature, or to decomposed remains (as long as the skull is intact or can be pieced together). It doesn’t work on creatures without discernible skulls, such as constructs, elementals, oozes or plants. After the minute, the GM attempts a secret Arcana check, against a DC usually modified by the subject’s Hit Dice. With one check, you learn everything whose DC you meet: for instance, with a result of 22 against a creature with 2 HD, you learn its ancestry and age, gender, alignment and class, but not its level or HD.

| Task                       | DC                   |
| -------------------------- | -------------------- |
| Determine ancestry and age | 10                   |
| Determine gender           | 15                   |
| Determine alignment        | 15 + creature’s HD\* |
| Determine class            | 20 + creature’s HD\* |
| Determine level or HD      | 25 + creature’s HD\* |

\* A dead creature’s skull uses the HD it had when alive.

**Action**: Reading a skull takes 1 minute of uninterrupted study.

**Try Again**: Yes. Reexamining a skull may give new insights, but you can attempt only one such check per day.

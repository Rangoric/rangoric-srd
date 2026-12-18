---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-08
cards:
  - id: menacing-combat-style
    name: "Menacing Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: menacing-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/menacing
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/menacing-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/menacing-10
            value: query-ranger-combat-style-feats-from-10
  - id: menacing-combat-style-slayer
    base: menacing-combat-style
    name: "Menacing Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: menacing-combat-style-feats
        capacity:
          - tag: combat-style/menacing
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/menacing-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/menacing-10
            value: query-slayer-combat-style-feats-from-10
---

# Menacing Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the menacing combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Dazzling Display|Dazzling Display]], [[rangoric-srd/feats/Enforcer|Enforcer]], [[rangoric-srd/feats/Gory Finish|Gory Finish]], and [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]].
- **From 6th level**, also: [[rangoric-srd/feats/Martial Dominance|Martial Dominance]] and [[rangoric-srd/feats/Shatter Defenses|Shatter Defenses]].
- **From 10th level**, also: [[rangoric-srd/feats/Dreadful Carnage|Dreadful Carnage]] and [[rangoric-srd/feats/Improved Critical|Improved Critical]].

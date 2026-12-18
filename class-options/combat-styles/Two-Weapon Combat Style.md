---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: two-weapon-combat-style
    name: "Two-Weapon Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: two-weapon-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/two-weapon
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/two-weapon-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/two-weapon-10
            value: query-ranger-combat-style-feats-from-10
  - id: two-weapon-combat-style-slayer
    base: two-weapon-combat-style
    name: "Two-Weapon Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: two-weapon-combat-style-feats
        capacity:
          - tag: combat-style/two-weapon
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/two-weapon-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/two-weapon-10
            value: query-slayer-combat-style-feats-from-10
---

# Two-Weapon Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the two-weapon combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Double Slice|Double Slice]], [[rangoric-srd/feats/Improved Shield Bash|Improved Shield Bash]], [[rangoric-srd/feats/Quick Draw|Quick Draw]], and [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]].
- **From 6th level**, also: [[rangoric-srd/feats/Improved Two-Weapon Fighting|Improved Two-Weapon Fighting]] and [[rangoric-srd/feats/Two-Weapon Defense|Two-Weapon Defense]].
- **From 10th level**, also: [[rangoric-srd/feats/Greater Two-Weapon Fighting|Greater Two-Weapon Fighting]] and [[rangoric-srd/epic/feats/Two-Weapon Rend|Two-Weapon Rend]].

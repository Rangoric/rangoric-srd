---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: two-handed-weapon-combat-style
    name: "Two-Handed Weapon Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: two-handed-weapon-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/two-handed-weapon
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/two-handed-weapon-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/two-handed-weapon-10
            value: query-ranger-combat-style-feats-from-10
  - id: two-handed-weapon-combat-style-slayer
    base: two-handed-weapon-combat-style
    name: "Two-Handed Weapon Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: two-handed-weapon-combat-style-feats
        capacity:
          - tag: combat-style/two-handed-weapon
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/two-handed-weapon-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/two-handed-weapon-10
            value: query-slayer-combat-style-feats-from-10
---

# Two-Handed Weapon Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the two-handed weapon combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Cleave|Cleave]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Pushing Assault|Pushing Assault]], and [[rangoric-srd/feats/Shield of Swings|Shield of Swings]].
- **From 6th level**, also: [[rangoric-srd/feats/Furious Focus|Furious Focus]] and [[rangoric-srd/feats/Great Cleave|Great Cleave]].
- **From 10th level**, also: [[rangoric-srd/feats/Dreadful Carnage|Dreadful Carnage]] and [[rangoric-srd/feats/Improved Sunder|Improved Sunder]].

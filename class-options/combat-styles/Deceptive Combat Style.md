---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-08
cards:
  - id: deceptive-combat-style
    name: "Deceptive Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: deceptive-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/deceptive
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/deceptive-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/deceptive-10
            value: query-ranger-combat-style-feats-from-10
  - id: deceptive-combat-style-slayer
    base: deceptive-combat-style
    name: "Deceptive Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: deceptive-combat-style-feats
        capacity:
          - tag: combat-style/deceptive
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/deceptive-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/deceptive-10
            value: query-slayer-combat-style-feats-from-10
---

# Deceptive Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the deceptive combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Disengaging Feint|Disengaging Feint]], [[rangoric-srd/feats/Improved Feint|Improved Feint]], [[rangoric-srd/feats/Ranged Feint|Ranged Feint]], and [[rangoric-srd/feats/Two-Weapon Feint|Two-Weapon Feint]].
- **From 6th level**, also: [[rangoric-srd/feats/Greater Feint|Greater Feint]] and [[rangoric-srd/feats/Misdirection Tactics|Misdirection Tactics]].
- **From 10th level**, also: [[rangoric-srd/feats/Disengaging Shot|Disengaging Shot]] and [[rangoric-srd/feats/Passing Trick|Passing Trick]].

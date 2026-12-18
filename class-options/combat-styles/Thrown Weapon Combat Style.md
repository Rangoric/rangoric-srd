---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-08
cards:
  - id: thrown-weapon-combat-style
    name: "Thrown Weapon Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: thrown-weapon-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/thrown-weapon
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/thrown-weapon-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/thrown-weapon-10
            value: query-ranger-combat-style-feats-from-10
  - id: thrown-weapon-combat-style-slayer
    base: thrown-weapon-combat-style
    name: "Thrown Weapon Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: thrown-weapon-combat-style-feats
        capacity:
          - tag: combat-style/thrown-weapon
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/thrown-weapon-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/thrown-weapon-10
            value: query-slayer-combat-style-feats-from-10
---

# Thrown Weapon Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the thrown weapon combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Distance Thrower|Distance Thrower]], [[rangoric-srd/feats/Precise Shot|Precise Shot]], [[rangoric-srd/feats/Quick Draw|Quick Draw]], and [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]].
- **From 6th level**, also: [[rangoric-srd/feats/Close-Quarters Thrower|Close-Quarters Thrower]] and [[rangoric-srd/feats/False Opening|False Opening]].
- **From 10th level**, also: [[rangoric-srd/feats/Pinpoint Targeting|Pinpoint Targeting]] and [[rangoric-srd/feats/Shot on the Run|Shot on the Run]].

---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: archery-combat-style
    name: "Archery Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: archery-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/archery
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/archery-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/archery-10
            value: query-ranger-combat-style-feats-from-10
  - id: archery-combat-style-slayer
    base: archery-combat-style
    name: "Archery Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: archery-combat-style-feats
        capacity:
          - tag: combat-style/archery
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/archery-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/archery-10
            value: query-slayer-combat-style-feats-from-10
---

# Archery Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the archery combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Far Shot|Far Shot]], [[rangoric-srd/feats/Focused Shot|Focused Shot]], [[rangoric-srd/feats/Point Blank Shot|Point Blank Shot]], [[rangoric-srd/feats/Precise Shot|Precise Shot]], and [[rangoric-srd/feats/Rapid Shot|Rapid Shot]].
- **From 6th level**, also: [[rangoric-srd/feats/Crossbow Mastery|Crossbow Mastery]], [[rangoric-srd/feats/Improved Precise Shot|Improved Precise Shot]], [[rangoric-srd/feats/Manyshot|Manyshot]], [[rangoric-srd/feats/Parting Shot|Parting Shot]], and [[rangoric-srd/feats/Point Blank Master|Point Blank Master]] (with Weapon Focus in the weapon instead of Weapon Specialization).
- **From 10th level**, also: [[rangoric-srd/feats/Pinpoint Targeting|Pinpoint Targeting]] and [[rangoric-srd/feats/Shot on the Run|Shot on the Run]].

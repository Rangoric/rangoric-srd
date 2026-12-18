---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: crossbow-combat-style
    name: "Crossbow Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: crossbow-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/crossbow
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/crossbow-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/crossbow-10
            value: query-ranger-combat-style-feats-from-10
  - id: crossbow-combat-style-slayer
    base: crossbow-combat-style
    name: "Crossbow Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: crossbow-combat-style-feats
        capacity:
          - tag: combat-style/crossbow
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/crossbow-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/crossbow-10
            value: query-slayer-combat-style-feats-from-10
---

# Crossbow Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the crossbow combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Deadly Aim|Deadly Aim]], [[rangoric-srd/feats/Focused Shot|Focused Shot]], [[rangoric-srd/feats/Precise Shot|Precise Shot]], and [[rangoric-srd/feats/Rapid Reload|Rapid Reload]].
- **From 6th level**, also: [[rangoric-srd/feats/Crossbow Mastery|Crossbow Mastery]] and [[rangoric-srd/feats/Improved Precise Shot|Improved Precise Shot]].
- **From 10th level**, also: [[rangoric-srd/feats/Pinpoint Targeting|Pinpoint Targeting]] and [[rangoric-srd/feats/Shot on the Run|Shot on the Run]].

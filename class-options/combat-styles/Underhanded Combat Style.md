---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-08
cards:
  - id: underhanded-combat-style
    name: "Underhanded Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: underhanded-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/underhanded
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/underhanded-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/underhanded-10
            value: query-ranger-combat-style-feats-from-10
  - id: underhanded-combat-style-slayer
    base: underhanded-combat-style
    name: "Underhanded Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: underhanded-combat-style-feats
        capacity:
          - tag: combat-style/underhanded
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/underhanded-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/underhanded-10
            value: query-slayer-combat-style-feats-from-10
---

# Underhanded Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the underhanded combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Combat Expertise|Combat Expertise]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Improved Dirty Trick|Improved Dirty Trick]], and [[rangoric-srd/feats/Improved Steal|Improved Steal]].
- **From 6th level**, also: [[rangoric-srd/feats/Greater Dirty Trick|Greater Dirty Trick]] and [[rangoric-srd/feats/Greater Steal|Greater Steal]].
- **From 10th level**, also: [[rangoric-srd/feats/Quick Dirty Trick|Quick Dirty Trick]] and [[rangoric-srd/feats/Quick Steal|Quick Steal]].

If he chooses Combat Expertise, he counts as having 13 Intelligence for the purpose of selecting that feat and others that have Combat Expertise as a prerequisite.

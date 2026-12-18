---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: mounted-combat-style
    name: "Mounted Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: mounted-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/mounted
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/mounted-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/mounted-10
            value: query-ranger-combat-style-feats-from-10
  - id: mounted-combat-style-slayer
    base: mounted-combat-style
    name: "Mounted Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: mounted-combat-style-feats
        capacity:
          - tag: combat-style/mounted
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/mounted-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/mounted-10
            value: query-slayer-combat-style-feats-from-10
---

# Mounted Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the mounted combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Mounted Archery|Mounted Archery]], [[rangoric-srd/feats/Ride-By Attack|Ride-By Attack]], and [[rangoric-srd/feats/Trick Riding|Trick Riding]].
- **From 6th level**, also: [[rangoric-srd/feats/Mounted Shield|Mounted Shield]] and [[rangoric-srd/feats/Spirited Charge|Spirited Charge]].
- **From 10th level**, also: [[rangoric-srd/feats/Mounted Skirmisher|Mounted Skirmisher]] and [[rangoric-srd/feats/Unseat|Unseat]].

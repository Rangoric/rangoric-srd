---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: weapon-and-shield-combat-style
    name: "Weapon and Shield Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: weapon-and-shield-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/weapon-and-shield
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/weapon-and-shield-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/weapon-and-shield-10
            value: query-ranger-combat-style-feats-from-10
  - id: weapon-and-shield-combat-style-slayer
    base: weapon-and-shield-combat-style
    name: "Weapon and Shield Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: weapon-and-shield-combat-style-feats
        capacity:
          - tag: combat-style/weapon-and-shield
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/weapon-and-shield-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/weapon-and-shield-10
            value: query-slayer-combat-style-feats-from-10
---

# Weapon and Shield Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the weapon and shield combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Improved Shield Bash|Improved Shield Bash]], [[rangoric-srd/feats/Shield Focus|Shield Focus]], [[rangoric-srd/feats/Shield Slam|Shield Slam]], and [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]].
- **From 6th level**, also: [[rangoric-srd/feats/Saving Shield|Saving Shield]] and [[rangoric-srd/feats/Shield Master|Shield Master]].
- **From 10th level**, also: [[rangoric-srd/feats/Bashing Finish|Bashing Finish]] and [[rangoric-srd/feats/Greater Shield Focus|Greater Shield Focus]].

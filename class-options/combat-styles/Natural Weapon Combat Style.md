---
srd-type: "class-option"
section: "Class Options"
option-type: "combat-style"
class: ["Ranger", "Slayer"]
tags: [option-type/combat-style]
status: draft
pi-review: 2026-11-02
cards:
  - id: natural-weapon-combat-style
    name: "Natural Weapon Combat Style"
    tags: [option-type/combat-style]
    decks:
      - id: natural-weapon-combat-style-feats
        name: "Combat Style Feats"
        granted: true
        capacity:
          - tag: combat-style/natural-weapon
            value: query-ranger-combat-style-feats
          - tag: combat-style-level/natural-weapon-6
            value: query-ranger-combat-style-feats-from-6
          - tag: combat-style-level/natural-weapon-10
            value: query-ranger-combat-style-feats-from-10
  - id: natural-weapon-combat-style-slayer
    base: natural-weapon-combat-style
    name: "Natural Weapon Combat Style (Slayer)"
    tags: [slayer-combat-style]
    decks:
      - id: natural-weapon-combat-style-feats
        capacity:
          - tag: combat-style/natural-weapon
            value: query-slayer-combat-style-feats
          - tag: combat-style-level/natural-weapon-6
            value: query-slayer-combat-style-feats-from-6
          - tag: combat-style-level/natural-weapon-10
            value: query-slayer-combat-style-feats-from-10
---

# Natural Weapon Combat Style

A [[rangoric-srd/classes/Ranger#^ranger-combat-style|ranger]] who selects the natural weapon combat style can choose from the following feats whenever he gains a combat style feat, even if he does not have the normal prerequisites.

- **From 2nd level**: [[rangoric-srd/feats/Aspect of the Beast|Aspect of the Beast]], [[rangoric-srd/feats/Improved Natural Attack|Improved Natural Attack]], [[rangoric-srd/feats/Rending Claws|Rending Claws]], and [[rangoric-srd/feats/Weapon Focus|Weapon Focus]].
- **From 6th level**, also: [[rangoric-srd/feats/Eldritch Claws|Eldritch Claws]] and [[rangoric-srd/feats/Vital Strike|Vital Strike]].
- **From 10th level**, also: [[rangoric-srd/feats/Multiattack|Multiattack]] and [[rangoric-srd/feats/Improved Vital Strike|Improved Vital Strike]].

A ranger who selects this style can also take [[rangoric-srd/feats/Aspect of the Beast|Aspect of the Beast]] as an ordinary feat without having to meet its prerequisites, even when it isn’t one of his combat style feats.

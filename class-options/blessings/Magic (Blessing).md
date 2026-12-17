---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: magic-blessing
    name: "Magic Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: magic-blessing-minor
        name: "Minor Power"
        cards: [magic-blessing-hand-of-the-acolyte]
      - id: magic-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/magic
            value: query-warpriest-major-blessing
  - id: magic-blessing-hand-of-the-acolyte
    name: "Hand of the Acolyte"
    tags: [blessing-power]
  - id: magic-blessing-blessed-magic
    name: "Blessed Magic"
    tags: [blessing-power, blessing-power/magic]
---

# Magic Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Magic Domain|Magic domain]]._

**Hand of the Acolyte (minor)**: At 1st level, you can cause your melee weapon to fly from your grasp and strike an opponent, then instantly return to you. You can make a single attack using a melee weapon at a range of 30 feet. This attack is treated as a ranged attack with a thrown weapon, except that you add your Wisdom modifier to the attack roll instead of your Dexterity modifier (you still add your Strength modifier to the damage roll as normal). This ability cannot be used to perform a combat maneuver.

**Blessed Magic (major)**: At 10th level, you can cast a prepared warpriest spell without expending its spell slot. The spell must have a casting time of 1 standard action and must use a spell slot that is at least 3 spell levels lower than the highest warpriest spell level you can cast. In addition, the spell must be one that damages a creature or causes a creature to take penalties (such as _[[rangoric-srd/spells/Inflict Light Wounds|inflict light wounds]]_ or _[[rangoric-srd/spells/Bane|bane]]_). For example, if you are 10th level and can cast 4th-level warpriest spells, you could use this blessing to cast a 1st-level warpriest spell without expending its spell slot.

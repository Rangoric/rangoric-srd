---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Lore"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: arcane-enlightenment-hex
    name: "Arcane Enlightenment (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        count: 1
---

# Arcane Enlightenment

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Lore Spirit|lore spirit]]._

The shaman's native intelligence grants her the ability to tap into arcane lore. The shaman can add a number of spells from the [[rangoric-srd/spells/Sorcerer and Wizards Spell List|sorcerer/wizard spell list]] equal to her Charisma modifier (minimum 1) to the list of shaman spells she can prepare. To cast these spells she must have an Intelligence score equal to at least 10 + the spell's level, but the attack bonuses of these spells are based on her Wisdom rather than Intelligence. When she casts these spells, they are treated as divine rather than arcane. Each time the shaman gains a level after taking this hex, she can choose to replace one of these spells for a new spell on the wizard/sorcerer spell list.

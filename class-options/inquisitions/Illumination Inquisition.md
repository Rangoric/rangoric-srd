---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: illumination-inquisition
    name: "Illumination Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: illumination-inquisition-powers
        name: "Granted Powers"
        cards: [illumination-inquisition-illuminating-touch]
      - id: illumination-inquisition-power-4
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/aura-of-enlightenment
            value: query-domain-power-4
  - id: illumination-inquisition-illuminating-touch
    name: "Illuminating Touch"
    tags: [inquisition-power]
  - id: illumination-inquisition-aura-of-enlightenment
    name: "Aura of Enlightenment"
    tags: [inquisition-power, inquisition-power/aura-of-enlightenment]
---

# Illumination Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Many times an inquisitor’s greatest weapon is pure and unflinching illumination; errors are often illuminated by light and wisdom.

**Illuminating Touch (Sp)**: You cause your hand to shimmer with divine radiance, allowing you to touch a creature as a standard action and give it a bonus equal to 1/2 your inquisitor level to its Will Defense against a single attack, or on a single [[rangoric-srd/skills/Knowledge|Knowledge]] check, [[rangoric-srd/skills/Perception|Perception]] check, or [[rangoric-srd/skills/Sense Motive|Sense Motive]] check. This ability lasts for 1 hour or until the creature chooses to apply the bonus to a roll or defense. You can use this ability to grant the bonus a number of times per day equal to 3 + your Wisdom modifier.

**Aura of Enlightenment (Su)**: At 4th level, you can create a 30-foot-radius aura of normal light. Allies in this aura gain a +2 insight bonus on skill checks. This counts as a 2nd-level light effect for the purpose of countering or dispelling darkness effects. You can use this aura for a number of rounds per day equal to your inquisitor level. These rounds do not need to be consecutive.

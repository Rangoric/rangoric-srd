---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: truth-inquisition
    name: "Truth Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: truth-inquisition-powers
        name: "Granted Powers"
        cards: [truth-inquisition-justices-true-path]
      - id: truth-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/grasp-of-honesty
            value: query-domain-power-8
  - id: truth-inquisition-justices-true-path
    name: "Justice's True Path"
    tags: [inquisition-power]
  - id: truth-inquisition-grasp-of-honesty
    name: "Grasp of Honesty"
    tags: [inquisition-power, inquisition-power/grasp-of-honesty]
---

# Truth Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

To find truth, one has to wring honesty from others—whether in a friendly or hostile manner.

**Justice's True Path (Sp)**: As a standard action, you can touch a creature, granting an insight bonus on one attack roll, skill check, or ability check, or to one defense against one attack, before your next turn; this bonus is equal to half your inquisitor level (minimum 1) and lasts for 1 round. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Grasp of Honesty (Su)**: At 8th level, any creature you are [[rangoric-srd/rules/conditions/Grappled (Condition)|grappling]] or [[rangoric-srd/rules/conditions/Pinned (Condition)|pinning]] is affected by _[[rangoric-srd/spells/Zone of Truth|zone of truth]]_ (vs Will). Outside of combat, you may use this ability by touching a target with both hands. You can use this ability a number of rounds per day equal to your inquisitor level. These rounds do not need to be consecutive. The effect ends if you stop grappling, pinning, or touching the target.

---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: order-inquisition
    name: "Order Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: order-inquisition-powers
        name: "Granted Powers"
        cards: [order-inquisition-mantle-against-chaos]
      - id: order-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/commanding-order
            value: query-domain-power-8
  - id: order-inquisition-mantle-against-chaos
    name: "Mantle against Chaos"
    tags: [inquisition-power]
  - id: order-inquisition-commanding-order
    name: "Commanding Order"
    tags: [inquisition-power, inquisition-power/commanding-order]
---

# Order Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Most inquisitors fight insane aberrations and demonic creatures as well as the chaos of heresy. They use the dictum and the mantles of law in order to aid their struggle.

**Mantle against Chaos (Sp)**: You can use _[[rangoric-srd/spells/Protection from Chaos|protection from chaos]]_ on yourself or another creature as a spell-like ability. You can use this ability for a number of minutes per day equal to your inquisitor level (minimum 1). This duration does not need to be consecutive, but it must be used in 1 minute increments.

**Commanding Order (Sp)**: At 8th level, you can use _[[rangoric-srd/spells/Command, Greater|greater command]]_, except it only affects a single target. You can use this ability a number of times per day equal to 3 + your Wisdom bonus.

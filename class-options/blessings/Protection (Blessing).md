---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: protection-blessing
    name: "Protection Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: protection-blessing-minor
        name: "Minor Power"
        cards: [protection-blessing-increased-defense]
      - id: protection-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/protection
            value: query-warpriest-major-blessing
  - id: protection-blessing-increased-defense
    name: "Increased Defense"
    tags: [blessing-power]
  - id: protection-blessing-aura-of-protection
    name: "Aura of Protection"
    tags: [blessing-power, blessing-power/protection]
---

# Protection Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Protection Domain|Protection domain]]._

**Increased Defense (minor)**: At 1st level, you can gain a +1 sacred bonus on defenses and a +1 sacred bonus to AC for 1 minute. The bonus increases to +2 at 10th level and +3 at 20th level.

**Aura of Protection (major)**: At 10th level, you can emit a 30-foot aura of protection for 1 minute. You and your allies within this aura gain resistance 10 against acid, cold, electricity, fire, and sonic. At 15th level, the energy resistance increases to 20.

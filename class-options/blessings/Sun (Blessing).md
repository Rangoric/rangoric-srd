---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: sun-blessing
    name: "Sun Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: sun-blessing-minor
        name: "Minor Power"
        cards: [sun-blessing-blinding-strike]
      - id: sun-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/sun
            value: query-warpriest-major-blessing
  - id: sun-blessing-blinding-strike
    name: "Blinding Strike"
    tags: [blessing-power]
  - id: sun-blessing-cleansing-fire
    name: "Cleansing Fire"
    tags: [blessing-power, blessing-power/sun]
---

# Sun Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Sun Domain|Sun domain]]._

**Blinding Strike (minor)**: At 1st level, you can create a flash of sunlight in the eyes of one of your opponents. The target is blinded for 1 round. The flash attacks its Reflex, and on a miss it’s instead dazzled for 1 round. Creatures with light blindness or light sensitivity take a –4 penalty to this defense. This is a light effect. Sightless creatures are unaffected by this ability.

**Cleansing Fire (major)**: At 10th level, you can touch a weapon and grant it either the _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_ or _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|undead-bane]]_ weapon special ability for 1 minute. If you spend two uses of your blessing when activating this ability, the weapon can have both weapon special abilities.

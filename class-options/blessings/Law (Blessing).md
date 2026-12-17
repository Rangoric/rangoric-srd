---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: law-blessing
    name: "Law Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: law-blessing-minor
        name: "Minor Power"
        cards: [law-blessing-axiomatic-strike]
      - id: law-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/law
            value: query-warpriest-major-blessing
  - id: law-blessing-axiomatic-strike
    name: "Axiomatic Strike"
    tags: [blessing-power]
  - id: law-blessing-battle-companion
    name: "Battle Companion"
    tags: [blessing-power, blessing-power/law]
---

# Law Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Law Domain|Law domain]]._

**Axiomatic Strike (minor)**: At 1st level, you can touch one weapon and enhance it with the essence of law. For 1 minute, this weapon glows blue, pale yellow, or white and deals an additional 1d6 points of damage against chaotic creatures. During this time, it’s treated as lawful for the purposes of overcoming damage reduction. This additional damage doesn’t stack with the additional damage from the _[[rangoric-srd/magic-items/weapon-abilities/Axiomatic|axiomatic]]_ weapon special ability.

**Battle Companion (major)**: At 10th level, you can summon a battle companion. This ability functions as _[[rangoric-srd/spells/Summon Monster IV|summon monster IV]]_ with a duration of 1 minute, but for only a lawful outsider or an animal with the [[rangoric-srd/monsters/simple-templates/Resolute Creature|resolute creature simple template]]. This ability can summon only one creature, regardless of the list used. For every 2 levels beyond 10th, the level of the _[[rangoric-srd/spells/Summon Monster I|summon monster]]_ spell increases by 1 (to a maximum of _[[rangoric-srd/spells/Summon Monster IX|summon monster IX]]_ at 20 level).

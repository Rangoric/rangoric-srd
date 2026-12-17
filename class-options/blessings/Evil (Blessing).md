---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: evil-blessing
    name: "Evil Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: evil-blessing-minor
        name: "Minor Power"
        cards: [evil-blessing-unholy-strike]
      - id: evil-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/evil
            value: query-warpriest-major-blessing
  - id: evil-blessing-unholy-strike
    name: "Unholy Strike"
    tags: [blessing-power]
  - id: evil-blessing-battle-companion
    name: "Battle Companion"
    tags: [blessing-power, blessing-power/evil]
---

# Evil Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Evil Domain|Evil domain]]._

**Unholy Strike (minor)**: At 1st level, you can touch one weapon and give it an evil blessing. For 1 minute, this weapon takes on a black, orange, or violet cast and deals an additional 1d6 points of damage against good creatures. During this time, it’s treated as evil for the purposes of overcoming damage reduction. This additional damage doesn’t stack with the additional damage from the _[[rangoric-srd/magic-items/weapon-abilities/Unholy|unholy]]_ weapon special ability.

**Battle Companion (major)**: At 10th level, you can summon a battle companion. This ability functions as _[[rangoric-srd/spells/Summon Monster IV|summon monster IV]]_ with a duration of 1 minute, but for only an evil outsider or an animal with the [[rangoric-srd/monsters/fiendish-creatures/Alternate Fiendish Creature|fiendish creature simple template]]. This ability can summon only one creature, regardless of the list used. For every 2 levels beyond 10th, the level of the _[[rangoric-srd/spells/Summon Monster I|summon monster]]_ spell increases by 1 (to a maximum of _[[rangoric-srd/spells/Summon Monster IX|summon monster IX]]_ at 20th level).

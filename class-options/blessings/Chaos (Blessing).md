---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: chaos-blessing
    name: "Chaos Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: chaos-blessing-minor
        name: "Minor Power"
        cards: [chaos-blessing-anarchic-strike]
      - id: chaos-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/chaos
            value: query-warpriest-major-blessing
  - id: chaos-blessing-anarchic-strike
    name: "Anarchic Strike"
    tags: [blessing-power]
  - id: chaos-blessing-battle-companion
    name: "Battle Companion"
    tags: [blessing-power, blessing-power/chaos]
---

# Chaos Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Chaos Domain|Chaos domain]]._

**Anarchic Strike (minor)**: At 1st level, you can touch one weapon and grant it a chaotic blessing. For 1 minute, this weapon glows yellow or purple and deals an additional 1d6 points of damage against lawful creatures. During this time, it’s treated as chaotic for the purposes of overcoming damage reduction. This blessing’s additional damage doesn’t stack with the additional damage from the _[[rangoric-srd/magic-items/weapon-abilities/Anarchic|anarchic]]_ weapon special ability.

**Battle Companion (major)**: At 10th level, you can summon a battle companion. This ability functions as _[[rangoric-srd/spells/Summon Monster IV|summon monster IV]]_ with a duration of 1 minute, but for only a chaotic outsider or an animal with the [[rangoric-srd/monsters/simple-templates/Entropic Creature|entropic creature simple template]]. This ability can summon only one creature, regardless of the list used. For every 2 levels beyond 10th, the level of the _[[rangoric-srd/spells/Summon Monster I|summon monster]]_ spell increases by 1 (to a maximum of _[[rangoric-srd/spells/Summon Monster IX|summon monster IX]]_ at 20th level).

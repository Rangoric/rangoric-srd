---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: good-blessing
    name: "Good Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: good-blessing-minor
        name: "Minor Power"
        cards: [good-blessing-holy-strike]
      - id: good-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/good
            value: query-warpriest-major-blessing
  - id: good-blessing-holy-strike
    name: "Holy Strike"
    tags: [blessing-power]
  - id: good-blessing-battle-companion
    name: "Battle Companion"
    tags: [blessing-power, blessing-power/good]
---

# Good Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Good Domain|Good domain]]._

**Holy Strike (minor)**: At 1st level, you can touch one weapon and bless it with the power of purity and goodness. For 1 minute, this weapon glows green, white, or yellow-gold and deals an additional 1d6 points of damage against evil creatures. During this time, it’s treated as good for the purposes of overcoming damage reduction. This additional damage doesn’t stack with the additional damage from the _[[rangoric-srd/magic-items/weapon-abilities/Holy|holy]]_ weapon special ability.

**Battle Companion (major)**: At 10th level, you can summon a battle companion. This ability functions as _[[rangoric-srd/spells/Summon Monster IV|summon monster IV]]_ with a duration of 1 minute, but for only a good outsider or an animal with the [[rangoric-srd/monsters/celestial-creatures/Alternate Celestial Creature|celestial creature simple template]]. This ability can summon only one creature, regardless of the list used. For every 2 levels beyond 10th, the level of the _[[rangoric-srd/spells/Summon Monster I|summon monster]]_ spell increases by 1 (to a maximum of _[[rangoric-srd/spells/Summon Monster IX|summon monster IX]]_ at 20th level).

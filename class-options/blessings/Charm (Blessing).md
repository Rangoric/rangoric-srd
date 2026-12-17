---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: charm-blessing
    name: "Charm Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: charm-blessing-minor
        name: "Minor Power"
        cards: [charm-blessing-charming-presence]
      - id: charm-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/charm
            value: query-warpriest-major-blessing
  - id: charm-blessing-charming-presence
    name: "Charming Presence"
    tags: [blessing-power]
  - id: charm-blessing-dominance-aura
    name: "Dominance Aura"
    tags: [blessing-power, blessing-power/charm]
---

# Charm Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Charm Domain|Charm domain]]._

**Charming Presence (minor)**: At 1st level, you can touch an ally and grant an entrancing blessing. For 1 minute, the ally becomes mesmerizing to her opponents, filling them with either abject admiration or paralyzing fear. This effect functions as _[[rangoric-srd/spells/Sanctuary|sanctuary]]_, except if the ally attacks an opponent, the effect ends with respect to only that opponent. This is a mind-affecting effect.

**Dominance Aura (major)**: At 10th level, you can surround yourself with a tangible aura of majesty for 1 minute. While this aura is active, once per round as a swift action you can issue a command (as the _[[rangoric-srd/spells/Command|command]]_ spell) to one creature within 30 feet; it attacks the creature’s Will, and on a hit the creature submits for 1 round.

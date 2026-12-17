---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: healing-blessing
    name: "Healing Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: healing-blessing-minor
        name: "Minor Power"
        cards: [healing-blessing-powerful-healer]
      - id: healing-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/healing
            value: query-warpriest-major-blessing
  - id: healing-blessing-powerful-healer
    name: "Powerful Healer"
    tags: [blessing-power]
  - id: healing-blessing-fast-healing
    name: "Fast Healing"
    tags: [blessing-power, blessing-power/healing]
---

# Healing Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Healing Domain|Healing domain]]._

**Powerful Healer (minor)**: At 1st level, you can add power to a cure spell as you cast it. As a swift action, you can treat any cure spell as if it were empowered (as the [[rangoric-srd/feats/Empower Spell|Empower Spell]] feat), causing it to heal 50% more damage (or deal 50% more damage if used against undead). This ability doesn’t stack with itself or the Empower Spell feat.

**Fast Healing (major)**: At 10th level, you can touch an ally and grant it [[rangoric-srd/rules/Special Abilities and Conditions#Fast Healing|fast healing]] 3 for 1 minute.

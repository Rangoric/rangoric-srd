---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: death-blessing
    name: "Death Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: death-blessing-minor
        name: "Minor Power"
        cards: [death-blessing-from-the-grave]
      - id: death-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/death
            value: query-warpriest-major-blessing
  - id: death-blessing-from-the-grave
    name: "From the Grave"
    tags: [blessing-power]
  - id: death-blessing-deaths-touch
    name: "Death’s Touch"
    tags: [blessing-power, blessing-power/death]
---

# Death Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Death Domain|Death domain]]._

**From the Grave (minor)**: At 1st level, you can take on a corpse-like visage for 1 minute, making you more intimidating and giving you undead-like protection from harm. You gain a +4 bonus on Imitation checks to resemble an undead creature and on Intimidation checks, as well as a +2 profane bonus on defenses against disease, mind-affecting effects, paralysis, poison, and stun.

**Death’s Touch (major)**: At 10th level, you can make a melee touch attack against an opponent to deliver grim suffering. If you succeed, you inflict 1 temporary negative level on the target for 1 minute. Alternatively, you can activate this ability as a swift action upon hitting an opponent with a melee attack. These temporary negative levels stack. You gain no benefit from imposing these negative levels (such as the temporary hit points undead gain from _[[rangoric-srd/spells/Enervation|enervation]]_).

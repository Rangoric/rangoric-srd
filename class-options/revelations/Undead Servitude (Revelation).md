---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Bones"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-undead-servitude
    name: "Undead Servitude (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bones-mystery
        count: 1
    decks:
      - id: revelation-undead-servitude-feat
        name: "Bonus Feat"
        granted: true
        cards: [command-undead-feat]
---

# Undead Servitude

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Bones Mystery|bones]] mystery._

You gain [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] as a bonus feat. You can channel negative energy (see [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|channel energy]]) a number of times per day equal to 3 + your Charisma modifier, but only to use Command Undead. You can take other feats to add to this ability, such as [[rangoric-srd/feats/Improved Channel|Improved Channel]], but not feats that alter this ability, such as [[rangoric-srd/feats/Alignment Channel|Alignment Channel]].

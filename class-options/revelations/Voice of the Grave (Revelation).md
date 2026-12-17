---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Bones", "Ancestor"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-voice-of-the-grave
    name: "Voice of the Grave (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: bones-mystery
          second: ancestor-mystery
        minimum: 1
---

# Voice of the Grave

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Bones Mystery|bones]] and [[rangoric-srd/class-options/mysteries/Ancestor Mystery|ancestor]] mysteries._

You can _[[rangoric-srd/spells/Speak with Dead|speak with dead]]_, as per the spell, for a number of rounds per day equal to your oracle level. These rounds do not need to be consecutive. At 5th level, and every five levels thereafter, the dead creature takes a cumulative –2 penalty to its Will Defense against this effect.

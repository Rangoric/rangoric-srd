---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-signature-weapon
    name: "Signature Weapon"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
    decks:
      - id: vigilante-talent-signature-weapon-feat
        name: "Bonus Feat"
        granted: true
        cards: [weapon-focus]
---

# Signature Weapon

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante must select one type of weapon (such as longsword or crossbow) when he gains this talent. He gains [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] as a bonus feat for his selected weapon type. If he already has the [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] feat with the selected weapon, he can immediately swap it for another feat for which he qualified at the level he chose Weapon Focus in the selected weapon.

At 8th level, he also gains [[rangoric-srd/feats/Weapon Specialization|Weapon Specialization]] as a bonus feat for his selected weapon. He doesn’t have to meet any of the prerequisites for these feats.

Only an avenger vigilante can select this talent.

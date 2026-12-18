---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["universal"]
talent-type: "form infusion"
talent-level: 3
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flurry-of-blasts
    name: "Flurry of Blasts"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-extended-range
        count: 1
        as-of: levels
---

# Flurry of Blasts

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Elements#Universal|universal]]
- **Type**: form infusion
- **Level**: 3
- **Burn**: 2
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Extended Range|extended range]]
- **Associated Blasts**: any
- **Defense**: none

Instead of a single kinetic blast, you shoot two kinetic blasts at targets within 120 feet that each deal damage as if your kineticist level were 1st (effects or abilities that increase your kinetic blast’s damage don’t apply). At 10th level, you can shoot three blasts with flurry of blasts; this increases to four blasts at 16th level and to five blasts at 20th level. If you are under the effect of _[[rangoric-srd/spells/Haste|haste]]_ or similar magic that increases your number of attacks in a [[rangoric-srd/combat/Combat Actions#Full Attack|full-attack action]], the number of kinetic blasts in your flurry of blasts increases by 1.

No two targets can be more than 30 feet apart. You must assign the targets of all your blasts before rolling any of the attacks. Any blast beyond the first that hits the same target adds 1d6 points of damage; bonuses and penalties to damage don’t apply. If you are using a substance infusion that attacks a defense, it attacks a target only once (even if the target was hit multiple times), but it gains a bonus on that attack equal to the number of times the target was hit beyond the first. If you are using a substance infusion that requires a caster level check or combat maneuver check, you roll the check only once against each target, but you gain a bonus on the check equal to the number of times that target was hit beyond the first. If you are using the [[rangoric-srd/class-options/wild-talents/Pushing Infusion|pushing]] substance infusion, the maximum distance of the push increases by 5 feet for each time the target was hit beyond the first.

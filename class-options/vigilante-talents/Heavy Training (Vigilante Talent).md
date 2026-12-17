---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-heavy-training
    name: "Heavy Training"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
    decks:
      - id: vigilante-talent-heavy-training-feat
        name: "Bonus Feat"
        granted: true
        cards: [armor-proficiency-heavy-feat]
    effects:
      - on: Acrobatics Armor Check Penalty Ignored # armor skin's penalty half reaches heavy armor
        type: base
        magnitude: 3
        conditional-when-query: query-heavy-training-armor-skin
      - on: Escape Artist Armor Check Penalty Ignored
        type: base
        magnitude: 3
        conditional-when-query: query-heavy-training-armor-skin
      - on: Stealth Armor Check Penalty Ignored
        type: base
        magnitude: 3
        conditional-when-query: query-heavy-training-armor-skin
      - on: Normal Speed In Armor # full speed in heavy armor
        type: base
        magnitude: 2
        conditional-when-query: query-heavy-training-armor-skin
        conditional-minimum: 16 # "At 16th level, if the vigilante has the armor skin vigilante talent"
  - id: query-heavy-training-armor-skin # the vigilante level while he holds Armor Skin, else 0
    name: "Heavy Training with Armor Skin"
    tags: [query]
    steps:
      - add-query: query-vigilante-level
      - multiply-query: query-card-by-id
        query-params:
          id: vigilante-talent-armor-skin
---

# Heavy Training

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante gains [[rangoric-srd/feats/Armor Proficiency (Heavy)|Armor Proficiency (Heavy)]] as a bonus feat, if he does not have that feat already. The [[rangoric-srd/class-options/vigilante-talents/Armor Skin (Vigilante Talent)|armor skin]] vigilante talent also applies to heavy armor.

At 16th level, if the vigilante has the armor skin vigilante talent, he can move at full speed in heavy armor.

Only an avenger vigilante can select this talent.

---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Kobold|Kobold]]"
replaces: "armor"
status: draft
pi-review: 2026-11-10
cards:
  - id: kobold-dragon-scaled
    name: "Dragon-Scaled"
    tags: [ancestry-slot/kobold-armor]
    decks:
      - id: kobold-scale-color
        name: "Scale Color"
        capacity:
          - tag: ancestry-choice/kobold-scale-color
            value: 1
  - id: kobold-dragon-scaled-black
    name: "Black Scales"
    tags: [ancestry-choice/kobold-scale-color]
    on: acid
    type: resistance
    magnitude: 5
  - id: kobold-dragon-scaled-blue
    name: "Blue Scales"
    tags: [ancestry-choice/kobold-scale-color]
    on: electricity
    type: resistance
    magnitude: 5
  - id: kobold-dragon-scaled-green
    name: "Green Scales"
    tags: [ancestry-choice/kobold-scale-color]
    on: acid
    type: resistance
    magnitude: 5
  - id: kobold-dragon-scaled-red
    name: "Red Scales"
    tags: [ancestry-choice/kobold-scale-color]
    on: fire
    type: resistance
    magnitude: 5
  - id: kobold-dragon-scaled-white
    name: "White Scales"
    tags: [ancestry-choice/kobold-scale-color]
    on: cold
    type: resistance
    magnitude: 5
---

# Dragon-Scaled

**Ancestry**: [[rangoric-srd/ancestries/Kobold|Kobold]]. **Replaces**: armor.

Some kobolds are hatched with scales of such vivid color that their connection to a particular sort of chromatic dragon seems undeniable. Whether this coloration is just a quirk of a stray egg or a trait shared by all the members of a tribe, these kobolds gain a resistance that makes them especially suited to work alongside dragons matching the color of the kobold's scales. Black-scaled and green-scaled kobolds with this ancestry trait gain acid resistance 5. Blue-scaled kobolds with this ancestry trait gain electricity resistance 5. Red-scaled kobolds with this ancestry trait gain fire resistance 5. White-scaled kobolds with this ancestry trait gain cold resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).

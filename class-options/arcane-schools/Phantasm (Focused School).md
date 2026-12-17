---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "focused"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-23
cards:
  - id: phantasm-focused-school
    name: "Phantasm (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: phantasm-focused-school-powers
        name: "School Powers"
        cards: [illusion-extended-illusions, phantasm-terror]
      - id: phantasm-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: phantasm-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/bedeviling-aura
            value: query-wizard-school-power-8
  - id: phantasm-terror
    name: "Terror"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: phantasm-bedeviling-aura
    name: "Bedeviling Aura"
    tags: [arcane-school-power, arcane-school-power/bedeviling-aura]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Phantasm (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of illusion._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Illusion School|illusion]].

**Replacement powers**: The following school powers replace the _[[rangoric-srd/spells/Blinding Ray|blinding ray]]_ and _invisibility field_ powers of the illusion school.

**Terror (Su)**: As a _standard action_, you can make a _melee touch attack_ that causes a creature to be assailed by nightmares only it can see. The creature provokes an _attack of opportunity_ from you or an ally of your choice. Creatures with more Hit Dice than your wizard level are unaffected. This is a mind-affecting [[rangoric-srd/rules/Special Abilities and Conditions#Fear|fear]] effect. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Bedeviling Aura (Su)**: At 8th level, you can emit a 30-foot aura that bedevils your enemies with phantasmal assailants. Enemies within this aura move at half speed, are unable to take _attacks of opportunity_, and are considered to be _flanked_. This is a mind-affecting effect. You can use this ability for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive.

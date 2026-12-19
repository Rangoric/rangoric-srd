---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "elemental"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: earth-elemental-school
    name: "Earth Elemental School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: earth-elemental-school-powers
        name: "School Powers"
        cards: [earth-earth-supremacy, earth-acid-cloud]
      - id: earth-elemental-school-opposition
        name: "Opposition School"
        cards: [opposition-school-air]
      - id: earth-elemental-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/earth-glide
            value: query-wizard-school-power-8
  - id: earth-earth-supremacy
    name: "Earth Supremacy"
    tags: [arcane-school-power]
  - id: earth-acid-cloud
    name: "Acid Cloud"
    tags: [arcane-school-power, action]
    action-type: standard
    target: area
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    do:
      - id: dice
        roll: 1
        die-sides: 6
        add-query: query-arcane-school-half-level
        damage-types: acid
      - id: fortitude
        attack-defense: query-fortitude
        attack-query: query-arcane-school-power-attack
    apply:
      - damage: dice
        half-on-miss: fortitude
      - add-card: earth-acid-cloud-sickened
        deck: penalties
        on-hit: fortitude
    recoil:
      - spend: uses-spent
  - id: earth-acid-cloud-sickened # 1 round
    name: "Acid Cloud (Sickened)"
    base: sickened
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: earth-earth-glide
    name: "Earth Glide"
    tags: [arcane-school-power, arcane-school-power/earth-glide]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Earth Elemental School

_An [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental school]]._

The earth elementalist draws power from the stone around him, shaping it, shattering it, and bending it to his will. He can use it to defend himself or cause it to rise up and crush his foes.

**Opposed element**: [[rangoric-srd/class-options/arcane-schools/Air Elemental School|air]] (the opposition school; see [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental schools]]).

**Earth Supremacy (Su)**: You gain a +2 enhancement bonus to your CMD to resist bull rush, reposition, trip, and overrun attempts as long as you are touching the ground. This bonus increases by +1 for every five wizard levels you possess. In addition, you gain a +1 insight bonus on melee attack and damage rolls whenever both you and your foe are touching the ground. At 20th level, earth and stone do not block the line of effect of your spells, although they do still block your line of sight.

**Acid Cloud (Su)**: As a standard action, you can create a 5-foot-radius cloud of acid vapor within 30 feet that lasts for 1 round. This cloud deals 1d6 points of acid damage + 1 point for every two wizard levels you possess to all creatures in the cloud and sickens them for 1 round. It attacks their Fortitude, and a miss negates the sickened effect and halves the damage. Its attack bonus is equal to 1/2 your wizard level + your Intelligence modifier. Creatures that begin their turn inside the cloud can move out that turn without penalty, but those that enter the cloud are affected. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Earth Glide (Su)**: At 8th level, you gain the ability to move through earth, dirt, and stone for a number of rounds per day equal to your wizard level. You cannot move through worked earth or stone; only natural substances can be traversed. If your total duration expires before you exit the earth, you are flung back to the point where you entered the stone, take 4d6 points of damage, and are stunned for 1 round. Your burrowing does not leave a hole, nor does it give any sign of your presence (although you can be detected by creatures with tremorsense). These rounds do not need to be consecutive.

**Earth Elementalist Wizard Spells**: 0—_[[rangoric-srd/spells/Acid Splash|acid splash]]_; 1—_[[rangoric-srd/spells/Corrosive Touch|corrosive touch]]_, _[[rangoric-srd/spells/Expeditious Excavation|expeditious excavation]]_, _[[rangoric-srd/spells/Grease|grease]]_, _[[rangoric-srd/spells/Mudball|mudball]]_, _[[rangoric-srd/spells/Stone Fist|stone fist]]_, _[[rangoric-srd/spells/Stone Shield|stone shield]]_, _[[rangoric-srd/spells/Thunderstomp|thunderstomp]]_; 2—_[[rangoric-srd/spells/Acid Arrow|acid arrow]]_, _[[rangoric-srd/spells/Create Pit|create pit]]_, _[[rangoric-srd/spells/Elemental Speech|elemental speech]]_, _[[rangoric-srd/spells/Elemental Touch|elemental touch]]_, _[[rangoric-srd/spells/Glitterdust|glitterdust]]_, _[[rangoric-srd/spells/Molten Orb|molten orb]]_, _[[rangoric-srd/spells/Resist Energy|resist energy]]_, _[[rangoric-srd/spells/Shatter|shatter]]_, _[[rangoric-srd/spells/Stone Call|stone call]]_, _[[rangoric-srd/spells/Stone Discus|stone discus]]_, _[[rangoric-srd/spells/Summon Monster II|summon monster ii]]_; 3—_[[rangoric-srd/spells/Burrow|burrow]]_, _[[rangoric-srd/spells/Draconic Reservoir|draconic reservoir]]_, _[[rangoric-srd/spells/Elemental Aura|elemental aura]]_, _[[rangoric-srd/spells/Heart of the Metal|heart of the metal]]_, _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_, _[[rangoric-srd/spells/Raging Rubble|raging rubble]]_, _[[rangoric-srd/spells/Resist Energy, Communal|resist energy, communal]]_, _[[rangoric-srd/spells/Shifting Sand|shifting sand]]_, _[[rangoric-srd/spells/Spiked Pit|spiked pit]]_, _[[rangoric-srd/spells/Stinking Cloud|stinking cloud]]_, _[[rangoric-srd/spells/Thunderstomp, Greater|thunderstomp, greater]]_; 4—_[[rangoric-srd/spells/Acid Pit|acid pit]]_, _[[rangoric-srd/spells/Calcific Touch|calcific touch]]_, _[[rangoric-srd/spells/Detonate|detonate]]_, _[[rangoric-srd/spells/Dragon’s Breath|dragon's breath]]_, _[[rangoric-srd/spells/Earth Glide|earth glide]]_, _[[rangoric-srd/spells/Elemental Body I|elemental body i]]_, _[[rangoric-srd/spells/Obsidian Flow|obsidian flow]]_, _[[rangoric-srd/spells/Protection from Energy, Communal|protection from energy, communal]]_, _[[rangoric-srd/spells/Stone Shape|stone shape]]_, _[[rangoric-srd/spells/Stoneskin|stoneskin]]_, _[[rangoric-srd/spells/Summon Monster IV|summon monster iv]]_, _[[rangoric-srd/spells/Vitriolic Mist|vitriolic mist]]_; 5—_[[rangoric-srd/spells/Acidic Spray|acidic spray]]_, _[[rangoric-srd/spells/Corrosive Consumption|corrosive consumption]]_, _[[rangoric-srd/spells/Elemental Body II|elemental body ii]]_, _[[rangoric-srd/spells/Hungry Pit|hungry pit]]_, _[[rangoric-srd/spells/Passwall|passwall]]_, _[[rangoric-srd/spells/Planar Adaptation|planar adaptation]]_, _[[rangoric-srd/spells/Planar Binding, Lesser|planar binding, lesser]]_, _[[rangoric-srd/spells/Stoneskin, Communal|stoneskin, communal]]_, _[[rangoric-srd/spells/Summon Monster V|summon monster v]]_, _[[rangoric-srd/spells/Transmute Mud to Rock|transmute mud to rock]]_, _[[rangoric-srd/spells/Transmute Rock to Mud|transmute rock to mud]]_, _[[rangoric-srd/spells/Wall of Stone|wall of stone]]_; 6—_[[rangoric-srd/spells/Acid Fog|acid fog]]_, _[[rangoric-srd/spells/Elemental Body III|elemental body iii]]_, _[[rangoric-srd/spells/Flesh to Stone|flesh to stone]]_, _[[rangoric-srd/spells/Move Earth|move earth]]_, _[[rangoric-srd/spells/Planar Binding|planar binding]]_, _[[rangoric-srd/spells/Stone to Flesh|stone to flesh]]_, _[[rangoric-srd/spells/Summon Monster VI|summon monster vi]]_, _[[rangoric-srd/spells/Tar Pool|tar pool]]_, _[[rangoric-srd/spells/Wall of Iron|wall of iron]]_; 7—_[[rangoric-srd/spells/Caustic Eruption|caustic eruption]]_, _[[rangoric-srd/spells/Elemental Body IV|elemental body iv]]_, _[[rangoric-srd/spells/Planar Adaptation, Mass|planar adaptation, mass]]_, _[[rangoric-srd/spells/Rampart|rampart]]_, _[[rangoric-srd/spells/Reverse Gravity|reverse gravity]]_, _[[rangoric-srd/spells/Statue|statue]]_, _[[rangoric-srd/spells/Summon Monster VII|summon monster vii]]_; 8—_[[rangoric-srd/spells/Iron Body|iron body]]_, _[[rangoric-srd/spells/Planar Binding, Greater|planar binding, greater]]_, _[[rangoric-srd/spells/Summon Monster VIII|summon monster viii]]_, _[[rangoric-srd/spells/Wall of Lava|wall of lava]]_; 9—_[[rangoric-srd/spells/Clashing Rocks|clashing rocks]]_, _[[rangoric-srd/spells/Gate|gate]]_, _[[rangoric-srd/spells/World Wave|world wave]]_.

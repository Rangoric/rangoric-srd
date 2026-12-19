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
  - id: fire-elemental-school
    name: "Fire Elemental School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: fire-elemental-school-powers
        name: "School Powers"
        cards: [fire-fire-supremacy, fire-fire-jet]
      - id: fire-elemental-school-opposition
        name: "Opposition School"
        cards: [opposition-school-water]
      - id: fire-elemental-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/dancing-flame
            value: query-wizard-school-power-8
  - id: fire-fire-supremacy
    name: "Fire Supremacy"
    tags: [arcane-school-power]
    effects:
      - on: fire
        type: resistance
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: fire
        type: resistance
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: fire
        type: immunity
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: fire-fire-jet
    name: "Fire Jet"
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
        damage-types: fire
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-arcane-school-power-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
  - id: fire-dancing-flame
    name: "Dancing Flame"
    tags: [arcane-school-power, arcane-school-power/dancing-flame]
    scalars:
      - id: uses-spent
        max: query-arcane-school-half-level
---

# Fire Elemental School

_An [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental school]]._

The fire elementalist sees a world around him that is made to burn, and he can bring that fire to consume his foes. He has also learned that fire can purify and protect, if properly controlled.

**Opposed element**: [[rangoric-srd/class-options/arcane-schools/Water Elemental School|water]] (the opposition school; see [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental schools]]).

**Fire Supremacy (Su)**: You gain resistance 5 to fire. At 10th level, this resistance increases to 10. At 20th level, you gain immunity to fire damage. In addition, whenever you are within 5 feet of a source of flame at least as large as a campfire, you can draw the fire around you for 1 round as a swift action. Anyone striking you with a melee weapon or unarmed strike takes an amount of fire damage equal to 1/2 your wizard level (minimum 1). Weapons with reach avoid this damage.

**Fire Jet (Su)**: As a standard action, you can send forth a 20-foot line of fire. Anyone in this line takes 1d6 points of fire damage + 1 point for every two wizard levels you possess. The line attacks their Reflex, and a miss halves this damage. Its attack bonus is equal to 1/2 your wizard level + your Intelligence modifier. Creatures it hits catch fire and take 1d6 points of fire damage on the following round. Creatures that catch fire can avoid this damage by taking a full action to extinguish the flames: the flames attack their Reflex at +5, and on a miss they're extinguished. Rolling on the ground gives a +2 circumstance bonus on their Reflex Defense against the flames. Dousing the creature with water automatically extinguishes the flame. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Dancing Flame (Su)**: At 8th level, as a standard action, you can sculpt fire to suit your desires. With one use of this ability you can move any nonmagical fire up to 30 feet. Alternatively you can use this ability to alter any fire spell that you cast with a duration of instantaneous by removing any number of squares from its area of affect. If the fire spell has a duration, you can use this ability to reposition the spell, within its original range (treat this as if you had just cast the spell, even though the duration is unchanged). You cannot use this ability on a fire spell that you did not cast. If you move a nonmagical flame, it must have a new source of fuel. If it does not, it is extinguished in one round. You can use this ability a number of times per day equal to 1/2 your wizard level.

**Fire Elementalist Wizard Spells**: 0—_[[rangoric-srd/spells/Spark|spark]]_; 1—_[[rangoric-srd/spells/Burning Hands|burning hands]]_, _[[rangoric-srd/spells/Dancing Lantern|dancing lantern]]_, _[[rangoric-srd/spells/Touch of Combustion|touch of combustion]]_; 2—_[[rangoric-srd/spells/Burning Gaze|burning gaze]]_, _[[rangoric-srd/spells/Elemental Speech|elemental speech]]_, _[[rangoric-srd/spells/Elemental Touch|elemental touch]]_, _[[rangoric-srd/spells/Fiery Shuriken|fiery shuriken]]_, _[[rangoric-srd/spells/Fire Breath|fire breath]]_, _[[rangoric-srd/spells/Flaming Sphere|flaming sphere]]_, _[[rangoric-srd/spells/Molten Orb|molten orb]]_, _[[rangoric-srd/spells/Pyrotechnics|pyrotechnics]]_, _[[rangoric-srd/spells/Resist Energy|resist energy]]_, _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_, _[[rangoric-srd/spells/Summon Monster II|summon monster ii]]_; 3—_[[rangoric-srd/spells/Ash Storm|ash storm]]_, _[[rangoric-srd/spells/Campfire Wall|campfire wall]]_, _[[rangoric-srd/spells/Draconic Reservoir|draconic reservoir]]_, _[[rangoric-srd/spells/Elemental Aura|elemental aura]]_, _[[rangoric-srd/spells/Fire Trail|fire trail]]_, _[[rangoric-srd/spells/Fireball|fireball]]_, _[[rangoric-srd/spells/Firestream|firestream]]_, _[[rangoric-srd/spells/Flame Arrow|flame arrow]]_, _[[rangoric-srd/spells/Flash Fire|flash fire]]_, _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_, _[[rangoric-srd/spells/Resist Energy, Communal|resist energy, communal]]_; 4—_[[rangoric-srd/spells/Controlled Fireball|controlled fireball]]_, _[[rangoric-srd/spells/Detonate|detonate]]_, _[[rangoric-srd/spells/Dragon’s Breath|dragon's breath]]_, _[[rangoric-srd/spells/Elemental Body I|elemental body i]]_, _[[rangoric-srd/spells/Fire Shield|fire shield]]_, _[[rangoric-srd/spells/Fire Trap|fire trap]]_, _[[rangoric-srd/spells/Firefall|firefall]]_, _[[rangoric-srd/spells/Flaming Sphere, Greater|flaming sphere, greater]]_, _[[rangoric-srd/spells/Obsidian Flow|obsidian flow]]_, _[[rangoric-srd/spells/Protection from Energy, Communal|protection from energy, communal]]_, _[[rangoric-srd/spells/Scorching Ash Form|scorching ash form]]_, _[[rangoric-srd/spells/Summon Monster IV|summon monster iv]]_, _[[rangoric-srd/spells/Volcanic Storm|volcanic storm]]_, _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_; 5—_[[rangoric-srd/spells/Damnation Stride|damnation stride]]_, _[[rangoric-srd/spells/Elemental Body II|elemental body ii]]_, _[[rangoric-srd/spells/Fire Snake|fire snake]]_, _[[rangoric-srd/spells/Geyser|geyser]]_, _[[rangoric-srd/spells/Planar Adaptation|planar adaptation]]_, _[[rangoric-srd/spells/Planar Binding, Lesser|planar binding, lesser]]_, _[[rangoric-srd/spells/Summon Monster V|summon monster v]]_; 6—_[[rangoric-srd/spells/Chains of Fire|chains of fire]]_, _[[rangoric-srd/spells/Contagious Flame|contagious flame]]_, _[[rangoric-srd/spells/Elemental Body III|elemental body iii]]_, _[[rangoric-srd/spells/Planar Binding|planar binding]]_, _[[rangoric-srd/spells/Sirocco|sirocco]]_, _[[rangoric-srd/spells/Summon Monster VI|summon monster vi]]_, _[[rangoric-srd/spells/Tar Pool|tar pool]]_; 7—_[[rangoric-srd/spells/Delayed Blast Fireball|delayed blast fireball]]_, _[[rangoric-srd/spells/Elemental Body IV|elemental body iv]]_, _[[rangoric-srd/spells/Firebrand|firebrand]]_, _[[rangoric-srd/spells/Planar Adaptation, Mass|planar adaptation, mass]]_, _[[rangoric-srd/spells/Summon Monster VII|summon monster vii]]_; 8—_[[rangoric-srd/spells/Incendiary Cloud|incendiary cloud]]_, _[[rangoric-srd/spells/Planar Binding, Greater|planar binding, greater]]_, _[[rangoric-srd/spells/Summon Monster VIII|summon monster viii]]_, _[[rangoric-srd/spells/Wall of Lava|wall of lava]]_; 9—_[[rangoric-srd/spells/Fiery Body|fiery body]]_, _[[rangoric-srd/spells/Gate|gate]]_, _[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]_.

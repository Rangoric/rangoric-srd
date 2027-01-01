---
srd-type: "weapon"
section: "Equipment"
table-name: "Cloak, dueling"
proficiency: "exotic"
category: "ranged"
cost-gp: 15
range-ft: 10
weight-lb: 3
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dueling-cloak # a buckler wound round the arm, thrown off it like a net
    base: breaks-as-cloth-weapon
    name: "Dueling Cloak"
    tags: [item, shield, arms, buckler, weapon, weapon-group/thrown]
    settable-values: [size, nonhumanoid]
    hit-points: 3
    weight: 30
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dueling-cloak-thrown
            name: "Thrown"
            tags: [exotic, ranged, thrown, entangles] # thrown like a net, a hit entangles
            range: 10
            range-max: 10
            attack-query: query-weapon-ranged-attack
            defense: query-ac-touch
            effects:
              - on: Entangle Escape DC # Escape Artist DC 10, Strength DC 20
                type: base
                magnitude: 10
                for: self
              - on: Entangle Burst DC
                type: base
                magnitude: 20
                for: self
              - on: Attack # the throw is made with the buckler arm (equipment/armor/Buckler); this note waives no -1
                type: penalty
                magnitude: -1
                for: self
                for-query: query-buckler-hand-not-free
    effects: # the buckler's three, as equipment/armor/Buckler writes them
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
      - on: Attack # the shield arm helping wield a weapon
        type: penalty
        magnitude: -1
        for-query: query-buckler-arm-attack
  - id: weapon-proficiency-dueling-cloak
    name: "Weapon Proficiency (Dueling Cloak)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dueling-cloak
---

# Dueling Cloak

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Range** 10 ft.
- **Cost** 15 gp
- **Weight** 3 lb.

^stats

These large, heavy, often elaborate cloaks are weighted along the bottom edge with numerous small lead beads sewn into the seam. Dueling cloaks are used to parry with, and wound around a character’s off-hand to act as a buckler (+1 Armor Bonus, –1 Armor Check Penalty, 5% Arcane Spell Failure), but may also be thrown like a net to entangle opponents. When thrown, a dueling cloak requires a ranged touch attack against its target. The cloak’s maximum range is 10 feet, and it suffers no range penalties. Upon a successful hit, the cloak entangles its target. An entangled creature suffers a –2 penalty on attack rolls, a –4 penalty on effective Dexterity, and may not charge, run, or move at more than half speed. An entangled creature must succeed at a [[rangoric-srd/rules/Concentration (Check)|concentration check]] (DC 15) to cast a spell. The entangled creature may attempt to escape by taking a full action to pass an Escape Artist check (DC 10) or Strength check (DC 20; the cloak has 3 hp). A dueling cloak is only useful against creatures between Tiny and Medium size and need not be folded to be thrown effectively.

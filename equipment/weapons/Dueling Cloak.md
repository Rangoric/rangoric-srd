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
cards:
  - id: dueling-cloak
    name: "Dueling Cloak"
    tags: [item, weapon, held, exotic, ranged, thrown, weapon-group/thrown]
    weight: 30
    cost: 1500
    range: 10
    range-max: 10
    attack-query: query-weapon-ranged-attack
    defense: query-ac-touch
  - id: weapon-proficiency-dueling-cloak
    name: "Weapon Proficiency (Dueling Cloak)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dueling-cloak
---

# Dueling Cloak

_Exotic ranged weapon._ Cost 15 gp; Range Increment 10 ft.; Weight 3 lb. ^stats

These large, heavy, often elaborate cloaks are weighted along the bottom edge with numerous small lead beads sewn into the seam. Dueling cloaks are used to parry with, and wound around a character’s off-hand to act as a buckler (+1 Armor Bonus, –1 Armor Check Penalty, 5% Arcane Spell Failure), but may also be thrown like a net to entangle opponents. When thrown, a dueling cloak requires a ranged touch attack against its target. The cloak’s maximum range is 10 feet, and it suffers no range penalties. Upon a successful hit, the cloak entangles its target. An entangled creature suffers a –2 penalty on attack rolls, a –4 penalty on effective Dexterity, and may not charge, run, or move at more than half speed. An entangled creature must succeed at a [[rangoric-srd/rules/Concentration (Check)|concentration check]] (DC 15) to cast a spell. The entangled creature may attempt to escape by taking a full action to pass an Escape Artist check (DC 10) or Strength check (DC 20; the cloak has 3 hp). A dueling cloak is only useful against creatures between Tiny and Medium size and need not be folded to be thrown effectively.

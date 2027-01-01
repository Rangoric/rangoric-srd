---
srd-type: "weapon"
section: "Equipment"
table-name: "Pilam"
proficiency: "simple"
category: "one-handed"
cost-gp: 2
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
range-ft: 20
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pilam
    base: breaks-as-one-handed-hafted
    name: "Pilam"
    tags: [item, weapon, held, simple, one-handed, lodges-in-shield-on-critical, weapon-group/spears, weapon-group/thrown] # a critical, melee or thrown, imbeds it in a shield-using foe's shield
    settable-values: [size, uses]
    weight: 40
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: pilam-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: pilam-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            multiplier: 3
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pilam
    name: "Weapon Proficiency (Pilam)"
    short-name: "Pilam"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: pilam
  - id: query-weapon-lodges-in-shield-on-critical # 1 for an attack whose weapon imbeds in a shield-using foe's shield on a critical hit (a pilam)
    name: "Lodges in Shield on a Critical"
    tags: [query]
    steps:
      - count-subject-tags: lodges-in-shield-on-critical
  - id: pilam-in-shield # a pilam imbedded in a shield: none of its AC bonuses until pulled out
    name: "Pilam in Shield"
    tags: [penalty]
    on: AC
    limit: query-shield
    to: 0
    decks:
      - id: actions
        name: "Actions"
        cards: [action-extract-pilam]
  - id: action-extract-pilam # a Strength check (DC 15); provokes an attack of opportunity (action types aren't carded yet)
    name: "Extract Pilam from Shield"
    tags: [action, provokes]
    do:
      - id: strength
        check: query-strength-check
        dc: 15
    recoil:
      - remove-card: pilam-in-shield
        on-success: strength
---

# Pilam

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 2 gp
- **Weight** 4 lb.

^stats

This is a stocky javelin with a 2 ft. long, barbed steel rod as a spearhead. Although less aerodynamic than a standard javelin, the pilam has tremendous penetrating power. Upon a critical hit, along with whatever critical damage and critical effect, the pilam penetrates and imbeds itself in the target’s shield (if it uses one) and weights it down as the spearhead bends, itself becoming useless. This does, however, make the shield encumbered and useless, negating its AC bonus. Extracting the pilam requires a Strength check (DC 15) and provokes an attack of opportunity. Because the spearhead often bends, becoming useless, the pilam is considered a disposable weapon so masterwork pilam are a rarity and magical ones are unheard of.

See also the [[rangoric-srd/equipment/weapons/Pilum|pilum]], a similar thrown weapon that is a martial weapon.

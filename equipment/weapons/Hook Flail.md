---
srd-type: "weapon"
section: "Equipment"
table-name: "Flail, hook"
proficiency: "exotic"
category: "two-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 20
damage-type: "Bludgeoning or slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hook-flail
    base: breaks-as-two-handed-hafted
    name: "Hook Flail"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, disarm, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: hook-flail-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: hook-flail-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hook-flail
    name: "Weapon Proficiency (Hook Flail)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: hook-flail
---

# Hook Flail

_Exotic two-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Bludgeoning or slashing
- **Cost** 15 gp
- **Weight** 20 lb.

^stats

This weapon is similar to a standard heavy flail, except that its head consists of a large bladed hook. When used to disarm an opponent, it provides a +3 bonus on the [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver check]]. This flail can also be used to make trip attacks. If the wielder is tripped during a trip attempt with a hook flail, she can drop it to avoid being tripped herself.

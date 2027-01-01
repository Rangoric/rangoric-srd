---
srd-type: "weapon"
section: "Equipment"
table-name: "Double hackbut"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 4000
damage-small: "2d10"
damage-medium: "2d12"
critical: "x4"
range-ft: 50
misfire: "1–2 (5 ft.)"
capacity: 2
weight-lb: 18
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-hackbut
    name: "Double Hackbut"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 2
    weight: 180
    cost: 400000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 2
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-hackbut-near
            name: "Near"
            die-count: 2
            die-sides: 12
            multiplier: 4
            range: 50
            range-max: 50
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: double-hackbut-far
            name: "Far"
            die-count: 2
            die-sides: 12
            multiplier: 4
            range: 50
            range-max: 250
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Double Hackbut

_Exotic two-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d12 (Small 2d10)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 50 ft.
- **Misfire** 1–2 (5 ft.)
- **Capacity** 2
- **Cost** 4,000 gp
- **Weight** 18 lb.

^stats

This double-length rifle uses a pair of trunnions to mount its barrel into a swiveling mechanism fastened to a lightweight, two-wheeled carriage. It takes a full action to set up the carriage. The carriage has a hind leg, allowing the wielder to wheel the device about and immediately prop it for stability during combat. Unlike other two-handed firearms, you must fire the double hackbut while it is mounted, or else firing it imparts a –4 penalty on attack rolls and the recoil knocks the wielder prone. A Large or larger creature can fire a double hackbut one size smaller than it is without its mounting as a normal two-handed weapon and without the danger of being knocked prone, but takes the normal penalty for firing an [[rangoric-srd/equipment/Firearms#Firearm Rules|inappropriately sized]] weapon.

---
srd-type: "weapon"
section: "Equipment"
table-name: "Culverin"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 4000
damage-small: "2d6"
damage-medium: "2d8"
critical: "x4"
range-ft: 30
misfire: "1 (10 ft.)"
capacity: 1
weight-lb: 40
damage-type: "Bludgeoning and piercing"
special: ["scatter"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: culverin
    name: "Culverin"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, scatter, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 1
    weight: 400
    cost: 400000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: culverin-near
            name: "Near"
            die-count: 2
            die-sides: 8
            multiplier: 4
            range: 30
            range-max: 30
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: culverin-far
            name: "Far"
            die-count: 2
            die-sides: 8
            multiplier: 4
            range: 30
            range-max: 150
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Culverin

_Exotic two-handed early firearm (scatter)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d8 (Small 2d6)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 30 ft.
- **Misfire** 1 (10 ft.)
- **Capacity** 1
- **Cost** 4,000 gp
- **Weight** 40 lb.

^stats

The culverin, also known as a hand bombard, consists of a simple smoothbore tube, sealed at one end except for a small hole used to ignite a gunpowder charge. A wooden stock partially encases the barrel, allowing the wielder to hold it under his arm with relative ease when carrying it. Firing a culverin without support (such as a wall, a window, or a stand) imparts a –4 penalty on the attack rolls, and the wielder is knocked prone. A culverin uses 4 doses of black powder and grapeshot. Note that these statistics simulate only the original, hand-held culverins—their larger descendants are considered [[rangoric-srd/equipment/siege-engines/Cannon (Siege Engine)|cannons]] and are [[rangoric-srd/rules/Siege Engines|siege weapons]].

---
srd-type: "weapon"
section: "Equipment"
table-name: "Hammer, gnome hooked"
proficiency: "exotic"
category: "two-handed"
cost-gp: 20
damage-small: "1d6/1d4"
damage-medium: "1d8/1d6"
critical: "x3/x4"
weight-lb: 6
damage-type: "Bludgeoning and piercing"
special: ["double", "trip"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: gnome-hooked-hammer
    base: breaks-as-two-handed-hafted
    name: "Gnome Hooked Hammer"
    tags: [item, weapon, held, exotic, two-handed, melee, double, trip, weapon-familiarity/gnome, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 60
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: gnome-hooked-hammer-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: gnome-hooked-hammer-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            multiplier: 4
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-gnome-hooked-hammer
    name: "Weapon Proficiency (Gnome Hooked Hammer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: gnome-hooked-hammer
---

# Gnome Hooked Hammer

_Exotic two-handed melee weapon (double, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d6 (Small 1d6/1d4)
- **Critical** x3/x4
- **Type** Bludgeoning and piercing
- **Cost** 20 gp
- **Weight** 6 lb.

^stats

A gnome hooked hammer is a double weapon. You can fight with it as if fighting with two weapons, but if you do, you incur all the normal attack penalties associated with fighting with two weapons, just as if you were using a one-handed weapon and a light weapon. The hammer’s blunt head is a bludgeoning weapon that deals 1d6 points of damage (crit x3). Its hook is a piercing weapon that deals 1d4 points of damage (crit x4). You can use either head as the primary weapon. The other head is the offhand weapon. A creature wielding a gnome hooked hammer in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.

You can use a gnome hooked hammer to make trip attacks. If you are tripped during your own trip attempt, you can drop the gnome hooked hammer to avoid being tripped.

Gnomes treat gnome hooked hammers as martial weapons.

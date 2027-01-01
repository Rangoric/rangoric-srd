---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, tiger hook"
proficiency: "exotic"
category: "one-handed"
cost-gp: 15
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Piercing or slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tiger-hook-sword
    base: breaks-as-one-handed-blade
    name: "Tiger Hook Sword"
    tags: [item, weapon, held, exotic, one-handed, melee, trip, disarm, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: tiger-hook-sword-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: tiger-hook-sword-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-tiger-hook-sword
    name: "Weapon Proficiency (Tiger Hook Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: tiger-hook-sword
---

# Tiger Hook Sword

_Exotic one-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Piercing or slashing
- **Cost** 15 gp
- **Weight** 3 lb.

^stats

(_Hu Gou_): In appearance, the tiger hook resembles a slender, all-metal sword with a heavily forward-hooked tip and a sharp, crescent-shaped handguard. Instead of a pommel, a tiger hook has a sharp spike. A wielder can make trip and disarm attacks with a tiger hook, receiving a +2 circumstance bonus on [[rangoric-srd/combat/Combat Maneuvers|combat maneuver checks]] when doing either. If tripped during a trip attempt, the wielder can drop the weapon to avoid being tripped. The swords can also be linked together by their hooks and spun, essentially doubling their reach. A skilled martial artist typically uses tiger hooks to disarm or trip up his enemies while he uses his feet, elbows and head to inflict damage upon them. The tiger hook is normally used in pairs, and so are built of lighter metal than most swords, making them easier to wield together. These swords are considered to be light off-hand weapons.

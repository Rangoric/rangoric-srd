---
srd-type: "weapon"
section: "Equipment"
table-name: "Hook, nine teeth"
proficiency: "exotic"
category: "two-handed"
cost-gp: 18
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 3
damage-type: "Piercing or slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: nine-teeth-hook
    base: breaks-as-two-handed-metal-hafted
    name: "Nine Teeth Hook"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, disarm, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 1800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: nine-teeth-hook-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: nine-teeth-hook-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-nine-teeth-hook
    name: "Weapon Proficiency (Nine Teeth Hook)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: nine-teeth-hook
---

# Nine Teeth Hook

_Exotic two-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing or slashing
- **Cost** 18 gp
- **Weight** 3 lb.

^stats

(_Jiu Zi Gou_): Vaguely similar to the more common tiger hook, the nine teeth hook is a long metal rod with a sharpened end and features a backward-pointing hook. A large metal guard, edged with nine large teeth-like serrations, protects the weapon’s handle. One can also make trip and disarm attacks with a nine teeth hook, and if tripped during the trip attempt, one can drop it to avoid being tripped. Nine teeth hooks are typically used in pairs.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].

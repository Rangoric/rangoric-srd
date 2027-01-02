---
srd-type: "weapon"
section: "Equipment"
table-name: "Tailblade"
proficiency: "martial"
category: "light"
cost-gp: 11
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 0.5
damage-type: "Slashing"
status: draft
pi-review: 2026-11-24
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tailblade
    base: breaks-as-light-blade
    name: "Tailblade"
    tags: [item, weapon, tail, martial, light-weapon, melee, weapon-group/light-blades]
    prerequisites: # to put on: anyone can carry it
      - query: query-has-tail
        minimum: 1
    applies-when-query: query-ratfolk-with-tail # anyone else can wear it but not attack with it
    settable-values: [size]
    weight: 5
    cost: 1100
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: tailblade-attack
            base: worn-natural-attack # monsters/Monster Types, Sybtypes, and Special Abilities
            name: "Tail Attack"
            tags: [natural-weapon/other, tailblade-attack]
            die-count: 1
            die-sides: 3
            damage-types: [slashing]
            effects:
              - on: Proficient # with the item, not its kind: for one who counts as a ratfolk too
                type: base
                magnitude: 1
                for: tailblade
      - id: actions
        name: "Actions"
        cards: [action-natural-attack, action-natural-attack-of-opportunity, action-natural-stand-still, action-natural-charge, action-natural-restricted-charge]
  - id: weapon-proficiency-tailblade
    name: "Weapon Proficiency (Tailblade)"
    short-name: "Tailblade"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: tailblade
---

# Tailblade

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Slashing
- **Cost** 11 gp
- **Weight** 1/2 lb.

^stats

A tailblade is a small, sharp knife designed to be strapped to the tip of a wielder's tail. It takes a full action to strap on or remove a tailblade. The wearer can loosely attach the tailblade (without strapping it securely in place) as a move action, but using a loosely attached tailblade gives the wielder a –4 penalty on all attack rolls made with the weapon, and other creatures get a +4 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] combat maneuver checks to disarm the tailblade. A [[rangoric-srd/ancestries/Ratfolk|ratfolk]] wielding a tailblade can make a tail attack, adding its Strength modifier to the tailblade's damage. Ratfolk are considered proficient with such attacks and can apply feats or effects appropriate to natural attacks to tail attacks made with a tailblade. If used as part of a full attack action, attacks with a tailblade are considered secondary attacks.

---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: serpent-domain
    name: "Serpent Domain"
    tags: [option-type/domain, druid-domain, domain/serpent, unique]
    decks:
      - id: serpent-domain-powers
        name: "Granted Powers"
        cards: [serpent-domain-slither]
      - id: serpent-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/venom-immunity
            value: query-domain-power-6
  - id: serpent-domain-slither
    name: "Slither"
    tags: [domain-power, action]
    action-type: free
    target: self
    scalars:
      - id: uses-spent
        max: query-serpent-domain-slither-uses
    recoil:
      - spend: uses-spent
      - add-card: slithering
        deck: buffs
  - id: query-serpent-domain-slither-uses # 3 + the Wisdom modifier
    name: "Slither Uses"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - add: 3
      - at-least: 0
  - id: slithering # its bonus on CMB and Escape Artist to escape a grapple, and squeezing, wait for the grapple
    name: "Slithering"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    on: AC
    type: dodge
    magnitude: 2
    for-tags: provoked-by-movement
  - id: serpent-domain-venom-immunity
    name: "Venom Immunity"
    tags: [domain-power, domain-power/venom-immunity]
    on: Poison Immunity
    type: base
    magnitude: 1
    conditional-when-query: query-domain-level # all poisons; from 6th level, only those of snakes, reptiles and the reptilian
    conditional-minimum: 12
---

# Serpent Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You serve ancient serpentine mysteries whose coils still encircle the world.

**Slither (Ex)**: As a free action, you can distend and stretch your body to fit easily through narrow spaces for 1 round. You can move freely through a tight space that would normally require a creature of your size to squeeze through. While slithering, you gain a +2 dodge bonus to Armor Class against attacks of opportunity provoked by your movement and a +2 bonus on CMB and on Escape Artist checks made to escape from a grapple. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Venom Immunity (Ex)**: At 6th level, you gain immunity to poisons from snakes, reptiles, and creatures with the reptilian subtype. At 12th level, you gain immunity to all poisons. This replaces venom immunity.

## Domain Spells

| Level | Spell                                                                           | Brief Description                                        |
| ----- | ------------------------------------------------------------------------------- | -------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Charm Animal\|Charm Animal]]                              | Makes one animal your friend.                            |
| 2nd   | [[rangoric-srd/spells/Animal Trance\|Animal Trance]]                            | Fascinates 2d6 HD of animals.                            |
| 3rd   | [[rangoric-srd/spells/Poison\|Poison]]                                          | Touch deals 1d10 Con damage, repeats in 1 min.           |
| 4th   | [[rangoric-srd/spells/Strong Jaw\|Strong Jaw]]                                  | Natural attacks damage as two sizes bigger.              |
| 5th   | [[rangoric-srd/spells/Snake Staff\|Snake Staff]] (M)                            | Transforms wood into snakes to fight for you.            |
| 6th   | [[rangoric-srd/spells/Charm Monster\|Charm Monster]]                            | Makes monster believe it is your ally.                   |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]] (reptiles and snakes only) | One ally/level polymorphs into chosen animal.            |
| 8th   | [[rangoric-srd/spells/Scintillating Pattern\|Scintillating Pattern]] (M)        | Twisting colors confuse, stun, or render unconscious.    |
| 9th   | [[rangoric-srd/spells/Crushing Hand\|Crushing Hand]] (M)                        | Large hand provides cover, pushes, or crushes your foes. |

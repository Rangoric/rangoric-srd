---
srd-type: "shield"
section: "Equipment"
table-name: "Buckler"
category: "shield"
cost-gp: 5
armor-bonus: 1
check-penalty: -1
spell-failure: 5
weight-lb: 5
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/buckler.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: buckler
    base: breaks-as-buckler
    name: "Buckler"
    tags: [item, shield, arms, buckler, material/metal]
    settable-values: [size]
    weight: 50
    cost: 500
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
      - on: Attack # the shield arm helping wield a weapon
        type: penalty
        magnitude: -1
        for-query: query-buckler-arm-attack
  - id: shield-proficiency-buckler
    name: "Bucklers"
    tags: [proficiency]
    on: Shield Proficiency
    type: base
    magnitude: 1
    conditional-when-tags: buckler
  - id: query-buckler-arm-attack # 1 for an attack its arm makes or helps with, but not with a bow or crossbow
    name: "Buckler Arm Attack"
    tags: [query]
    steps:
      - count-subject-tags: weapon-group/bows
      - count-subject-tags: weapon-group/crossbows
      - add-query: query-free-buckler-hand # Unhindering Shield: free for wielding weapons
      - at-most: 1
      - multiply: -1
      - add-query: query-weapon-uses-off-hand
      - at-least: 0
  - id: query-buckler-hand-not-free # 1 while a buckler is on the arm and Unhindering Shield doesn't free its hand: a weapon its arm wields takes the -1
    name: "Buckler Hand Not Free"
    tags: [query]
    steps:
      - count-cards-by-tags: [buckler, arms]
      - at-most: 1
      - subtract-query: query-free-buckler-hand
      - at-least: 0
  - id: shield-hand-used # the rest of the round after the shield's hand used a weapon, or bashed or threw: no shield bonus to AC
    name: "Shield Hand Used"
    tags: [penalty, unique]
    on: AC
    limit: query-shield
    to: 0
    scalars:
      - id: rounds
        start: 1
    each-round:
      - count-down: rounds
  - id: query-weapon-shield-hand-loses-ac # 1 for an attack or a bash that costs the shield's AC for the round
    name: "Shield Hand Loses AC"
    tags: [query]
    steps:
      - count-cards-by-tags: [buckler, arms]
      - subtract-query: query-free-buckler-hand # Unhindering Shield keeps it
      - at-least: 0
      - count-cards-by-template: contoured-shield
      - at-most: 1
      - multiply-query: query-weapon-shield-hand-wields
      - add-query: query-weapon-shield-bash-loses-ac # Improved Shield Bash keeps it
      - at-most: 1
  - id: query-weapon-shield-hand-wields # 1 while the shield's hand wields the attack's weapon: holding it, helping hold it in two hands, or attacking with a weapon fitted to a buckler
    name: "Shield Hand Wields"
    tags: [query]
    steps:
      - add-query: query-weapon-uses-off-hand
      - add-query: query-weapon-shield-hand-weapon
      - at-most: 1
  - id: query-weapon-uses-off-hand # 1 for any attack with a held weapon that is in the shield's hand or held in two hands; an unarmed strike, armor spikes or a shield's own weapon is held in no hand
    name: "Uses the Off Hand"
    tags: [query]
    steps:
      - count-subject-tags: held
      - count-subject-tags: worn-on-hand
      - multiply-query: query-weapon-in-shield-hand
      - add-query: query-weapon-held-two-handed
      - at-most: 1
  - id: query-weapon-in-shield-hand # 1 for every off-hand attack, and for an attack with a weapon that says it is in the shield's hand (in-shield-hand: 1); after Shield's Hand Traded, one that doesn't say so. A turn's primary attack beside another held weapon is 0: the off-hand weapon is then the one in that hand
    name: "In the Shield's Hand"
    tags: [query]
    steps: # the first five: the weapon says so, or the hand is traded, but not both
      - add-query: query-card-by-id
        query-params:
          id: shield-hand-traded
      - multiply: -2
      - multiply-query: query-weapon-says-shield-hand
      - add-query: query-card-by-id
        query-params:
          id: shield-hand-traded
      - add-query: query-weapon-says-shield-hand
      - subtract-query: query-weapon-beside-off-hand-weapon
      - at-least: 0
      - add-query: query-weapon-off-hand
      - at-most: 1
  - id: query-weapon-says-shield-hand # 1 for an attack with a weapon that says it is in the shield's hand
    name: "Says It Is in the Shield's Hand"
    tags: [query]
    steps:
      - add-subject: in-shield-hand
      - at-least: 0
      - at-most: 1
  - id: query-weapon-beside-off-hand-weapon # 1 for a primary attack on the turn of a two-weapon round while another held weapon is there to be the off-hand one, or was; 0 when the off-hand attack is one no hand makes (Off-Hand Kick or Armor Spikes, combat/Combat Special Attacks)
    name: "Beside an Off-Hand Weapon"
    tags: [query]
    steps:
      - count-cards-by-tags: [weapon, held]
      - add-query: query-worn-weapons-free # equipment/Equipment Weapons
      - subtract: 1 # the attack's own
      - at-least: 0
      - add-query: query-card-by-id
        query-params:
          id: shield-hand-traded
      - at-most: 1
      - multiply-query: query-weapon-two-weapon-primary
      - subtract-query: query-weapon-has-tag # an attack of opportunity isn't part of the turn
        query-params:
          tag: attack-of-opportunity
      - subtract-query: query-weapon-no-hand-round
      - at-least: 0
  - id: query-weapon-trades-shield-hand # 1 for an attack that shows the weapon that doesn't say so is in the shield's hand this round: a primary one with the weapon that says it is, beside the off-hand one, or an off-hand one with a held weapon that doesn't
    name: "Trades the Shield's Hand"
    tags: [query]
    steps:
      - count-subject-tags: held
      - count-subject-tags: worn-on-hand
      - multiply-query: query-weapon-off-hand
      - subtract-query: query-weapon-held-two-handed # a double weapon's other end: both hands hold it
      - subtract-query: query-weapon-says-shield-hand
      - at-least: 0
      - add-query: query-weapon-says-beside-off-hand
      - at-most: 1
  - id: query-weapon-says-beside-off-hand # 1 for a primary attack beside the off-hand weapon with one that says it is in the shield's hand
    name: "Says the Shield's Hand Beside an Off-Hand Weapon"
    tags: [query]
    steps:
      - add-query: query-weapon-beside-off-hand-weapon
      - multiply-query: query-weapon-says-shield-hand
  - id: query-weapon-in-each-hand-beside-shield # 1 for a character with a weapon in each hand, one of them the hand of a buckler or contoured shield that charges for it; a weapon in two hands beside a glove is not that
    name: "A Weapon in Each Hand Beside a Shield"
    tags: [query]
    steps: # twice the weapons less the hands they take: 2 for one in each hand
      - count-uses-by-tags: [weapon, held]
      - multiply: -1
      - count-cards-by-tags: [weapon, held]
      - count-cards-by-tags: [weapon, held]
      - add-query: query-worn-weapons-free # each one weapon on one hand
      - subtract: 1
      - at-least: 0
      - at-most: 1
      - multiply-query: query-shield-hand-charges
  - id: query-shield-hand-charges # 1 while a contoured shield is on the arm, or a buckler whose hand Unhindering Shield doesn't free
    name: "Shield Hand Charges"
    tags: [query]
    steps:
      - count-cards-by-template: contoured-shield
      - add-query: query-buckler-hand-not-free
      - at-most: 1
  - id: shield-hand-traded # until the fighter's next round: the weapon that says it is in the shield's hand made a primary attack, or one that doesn't say so the off-hand attack, so the other one is in that hand
    name: "Shield's Hand Traded"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-weapon-shield-hand-weapon # 1 for an attack the buckler's hand makes with a weapon (Buckler-Blade, Buckler Gun, Battle Gauntlet, Tekko-Kagi): its hand wields it, it is no bash
    name: "Shield Hand Weapon"
    tags: [query]
    steps:
      - count-subject-tags: shield-hand
---

# Buckler

_Shield_

![[rangoric-art/pictures/buckler.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –1
- **Arcane Spell Failure** 5%
- **Cost** 5 gp
- **Weight** 5 lb.

^stats

This small metal shield is worn strapped to your forearm. You can use a bow or crossbow without penalty while carrying it. You can also use your shield arm to wield a weapon (whether you are using an off-hand weapon or using your off hand to help wield a two-handed weapon), but you take a –1 penalty on attack rolls while doing so. This penalty stacks with those that may apply for fighting with your off hand and for fighting with two weapons. In any case, if you use a weapon in your off hand, you don’t get the buckler’s AC bonus for the rest of the round.

You can’t bash someone with a buckler.

---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Life"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-channel
    base: channel-positive-energy
    name: "Channel (Revelation)"
    tags: [option-type/revelation, channel-energy-kind/oracle, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-mystery
        count: 1
    scalars:
      - id: uses-spent
        max: query-oracle-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [revelation-channel-heal, revelation-channel-harm]
  - id: revelation-channel-heal
    name: "Channel Positive Energy: Heal the Living"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-oracle-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: revelation-channel
  - id: revelation-channel-harm
    name: "Channel Positive Energy: Harm Undead"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-oracle-channel-dice
        die-sides: 6
        damage-types: positive-energy
      - id: will
        attack-defense: query-will
        attack-query: query-oracle-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: revelation-channel
  - id: query-oracle-channel-uses
    name: "Oracle Channel Energy Uses"
    tags: [query]
    steps:
      - add: 1
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-oracle-channel-dice
    name: "Oracle Channel Energy Dice"
    tags: [query]
    steps:
      - add-query: query-oracle-level
      - add: 1
      - divide: 2
  - id: query-oracle-channel-attack
    name: "Oracle Channel Energy Attack"
    tags: [query]
    steps:
      - add-query: query-oracle-level
      - divide: 2
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Attack
        sum-of: [untyped]
---

# Channel

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Life Mystery|life]] mystery._

You can channel positive energy like a cleric (see [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|channel energy]]), using your oracle level as your effective cleric level when determining the amount of damage healed (or caused to undead) and the DC. You can use this ability a number of times per day equal to 1 + your Charisma modifier.

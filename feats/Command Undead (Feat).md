---
srd-type: "feat"
section: "Feats"
prerequisites: "Channel negative energy class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "As a standard action, you can use one of your uses of channel negative energy to enslave undead within 30 feet."
cssclasses: [srd-card, srd-feat]
cards:
  - id: command-undead-feat
    name: "Command Undead"
    tags: [arcane-school-choice/power-over-undead, feat, unique]
    prerequisites:
      - query: query-channel-negative-energy
        minimum: 1
        as-of: levels
---

# Command Undead (Feat)

_Feat_

- **Prerequisites** [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|Channel negative energy]] class feature

Using foul powers of necromancy, you can command undead creatures, making them into your servants.

**Benefit**: As a standard action, you can use one of your uses of channel negative energy to enslave undead within 30 feet. The channel attacks the Will of each undead, its attack bonus 1/2 your effective cleric level + your Charisma modifier, and a miss negates the effect. Undead it hits fall under your control, obeying your commands to the best of their ability, as if under the effects of _[[rangoric-srd/spells/Control Undead|control undead]]_. The channel attacks intelligent undead again each day, and a miss frees them from your command. You can control any number of undead, so long as their total Hit Dice do not exceed your effective cleric level. If you use channel energy in this way, it has no other effect (it does not heal or harm nearby creatures). If an undead creature is under the control of another creature, you must make an opposed Charisma check whenever your orders conflict.

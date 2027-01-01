---
srd-type: "feat"
section: "Feats"
prerequisites: "Channel positive energy class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "You can, as a standard action, use one of your uses of channel positive energy to cause all undead within 30 feet of you to flee, as if panicked."
cssclasses: [srd-card, srd-feat]
cards:
  - id: turn-undead
    name: "Turn Undead"
    tags: [arcane-school-choice/power-over-undead, feat, unique]
    prerequisites:
      - query: query-channel-positive-energy
        minimum: 1
        as-of: levels
---

# Turn Undead

_Feat_

- **Prerequisites** [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|Channel positive energy]] class feature

Calling upon higher powers, you cause undead to flee from the might of your unleashed divine energy.

**Benefit**: You can, as a standard action, use one of your uses of channel positive energy to cause all undead within 30 feet of you to flee, as if [[rangoric-srd/rules/conditions/Panicked (Condition)|panicked]]. The channel attacks the Will of each undead, its attack bonus 1/2 your effective cleric level + your Charisma modifier, and a miss negates the effect. Undead it hits flee for 1 minute. The channel attacks intelligent undead again each round, and a miss ends the effect. If you use channel energy in this way, it has no other effect (it does not heal or harm nearby creatures).

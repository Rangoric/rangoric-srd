---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Weapon Finesse, shifter claws class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "Whenever you use Weapon Finesse to make a melee attack with your claws or a natural attack augmented by your claws, and you use your Dexterity bonus on attack rolls and your Strength modifier on damage rolls, you also add half your shifter level to the damage."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shifters-edge
    name: "Shifter's Edge"
    tags: [feat, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: weapon-finesse
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: shifter-claws
        minimum: 1
        as-of: levels
    effects:
      - override: query-weapon-shifters-edge-damage
        for-query: query-weapon-of-shifter-claws
  - id: query-weapon-shifters-edge-damage # Strength to damage, plus half her shifter level, on an attack Weapon Finesse makes
    name: "Damage (Shifter's Edge)"
    tags: [query]
    overrides: query-weapon-strength-damage
    prerequisites:
      - query: query-weapon-finesse-gain
        minimum: 0
    steps:
      - add-query: query-strength-modifier
      - subtract-query: query-weapon-off-hand-strength
      - add-query: query-weapon-two-handed-strength
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-power-attack-damage # feats/Power Attack
      - add-query: query-shifters-edge-half-level
  - id: query-shifters-edge-half-level
    name: "Half Shifter Level"
    tags: [query]
    steps:
      - add-query: query-shifter-level
      - divide: 2
---

# Shifter's Edge

_Feat_

- **Prerequisites** Dex 13, [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]], [[rangoric-srd/classes/Shifter#^shifter-claws|shifter claws]] class feature

You use your shapechanging powers to make your natural attacks especially lethal.

**Benefit**: Whenever you use [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]] to make a melee attack with your [[rangoric-srd/classes/Shifter#^shifter-claws|claws]] or a natural attack augmented by your claws, and you use your Dexterity bonus on attack rolls and your Strength modifier on damage rolls, you also add half your shifter level to the damage.

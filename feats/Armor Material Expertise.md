---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +6 or fighter level 4th, armor training class feature."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "When wearing armor made of one of the materials listed below, you can use the listed ability twice per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: armor-material-expertise
    name: "Armor Material Expertise"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-armor-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
      - query: query-armor-mastery-training
        minimum: 1
        as-of: levels
---

# Armor Material Expertise

_Fighter bonus, armor mastery feat_

- **Prerequisites** Base attack bonus +6 or fighter level 4th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature

You tap into the potential of your armor’s special material.

**Benefit**: When wearing armor made of one of the [[rangoric-srd/equipment/Special Materials|materials]] listed below, you can use the listed ability twice per day.

_Adamantine_: As an [[rangoric-srd/combat/Immediate Action|immediate action]] after being struck by an attack, you convert half the lethal damage of the attack into nonlethal damage.

_[[rangoric-srd/equipment/Special Materials#^angelskin|Angelskin]]_: As a [[rangoric-srd/combat/Swift Action|swift action]], you shine with bright light as _[[rangoric-srd/spells/Daylight|daylight]]_ for 1 round.

_[[rangoric-srd/equipment/Special Materials#^darkleaf-cloth|Darkleaf Cloth]]_: As a swift action, you gain the [[rangoric-srd/classes/Druid#^druid-woodland-stride|woodland stride]] druid class feature for 1 minute.

_Dragonhide_: As an immediate action when you take energy damage of the same type to which the dragonhide armor is immune, you reduce the damage taken by 10 hit points.

_[[rangoric-srd/equipment/Special Materials#^elysian-bronze|Elysian Bronze]]_: As an immediate action after being struck by an attack from a magical beast or monstrous humanoid, you convert half the lethal damage of the attack into nonlethal damage.

_[[rangoric-srd/equipment/Special Materials#^fire-forged-steel|Fire-Forged Steel]] or [[rangoric-srd/equipment/Special Materials#^frost-forged-steel|Frost-Forged Steel]]_: As a swift action, any unarmed strikes, shield bashes, or attacks with a spiked gauntlet or armor spikes you make are treated as having the flaming special ability (for fire-forged steel) or the frost special ability (for frost-forged steel) for 1 minute.

_[[rangoric-srd/equipment/Special Materials#^living-steel|Living Steel]]_: As an immediate action after being struck by an attack with a metal weapon, you can use the living steel’s ability to damage metal weapons, as if the attacker had rolled a natural 1 on the attack.

_Mithral_: As an immediate action, you gain [[rangoric-srd/spells/Spell Resistance|spell resistance]] against transmutation spells equal to 5 + the armor’s enhancement bonus + your character level for 1 round.

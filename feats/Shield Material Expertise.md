---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "When wielding a shield made of one of the materials listed below, you can use the listed ability twice per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shield-material-expertise
    name: "Shield Material Expertise"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
---

# Shield Material Expertise

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th

You emphasize and exploit the potential of the special material from which your shield is made.

**Benefit**: When wielding a shield made of one of the [[rangoric-srd/equipment/Special Materials|materials]] listed below, you can use the listed ability twice per day.

_Darkwood_: As a [[rangoric-srd/combat/Combat Actions#^free-action|free action]] as part of an attack with your shield, you can drive splinters of your shield into your opponent, dealing an amount of [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]] damage equal to 1 + the shield’s enhancement bonus.

_Dragonhide_: As an [[rangoric-srd/combat/Immediate Action|immediate action]] when you take energy damage of the type to which the dragonhide shield is immune, you can reduce the amount of damage you take by 10 hit points.

_[[rangoric-srd/equipment/Special Materials#^living-steel|Living Steel]]_: As a free action as part of an attack with your shield, you can attempt a [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] combat maneuver check against a metal weapon wielded by your target. If you succeed at the attempt, the weapon gains the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition; if the weapon already has the broken condition, it is destroyed.

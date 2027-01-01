---
srd-type: "weapon"
section: "Equipment"
table-name: "Arrows, alchemical (5)"
proficiency: "martial"
category: "ammunition"
cost-gp: 50
damage-small: "1"
damage-medium: "1"
critical: "x2"
range-note: "½ distance"
weight-lb: 1
damage-type: "Bludgeoning or piercing"
quantity: 5
used-with: "bows"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: alchemical-arrows
    name: "Alchemical Arrows"
    tags: [item, weapon, ammunition, ammunition-kind/arrows]
    settable-values: [size, material, alignment]
    weight: 10
    weight-per: 5
    cost: 5000
    scalars:
      - id: quantity
        start: 5
---

# Alchemical Arrows

_Ammunition (5) for bows_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1
- **Critical** x2
- **Type** Bludgeoning or piercing
- **Range** ½ distance
- **Cost** 50 gp
- **Weight** 1 lb.

^stats

The heads of these arrows are made from a pointed glass vial. The vial is made from a thin glass designed to break upon impact. A successful ranged touch attack accomplishes this goal, as well as dealing 1 point of damage. The vial may be filled with one of a wide variety of alchemical substances. An [[rangoric-srd/skills/Alchemy|Alchemy]] check must be made with a DC of 18 to properly create an alchemical arrow. It has half the normal range increment. There is no chance to recover a missed arrow, as it breaks upon impacting anything.

**Table: Alchemical Arrows**

| Arrows   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Acid     | This highly concentrated acid delivers 1d6 points of acid damage upon impact. It continues to deliver an additional 1d4 points of damage until the target takes one full round to wipe it off. If left untreated, a typical acid can burn for 3d4 rounds before dissipating naturally.                                                                                                                                                                                                                                           |
| Adhesive | This arrow is extremely useful when combined with a rope behind pulled behind it as it flies to its target. Upon impact, the adhesive property effectively glues the arrow to its target. This adhesive can support up to 300 lbs. It requires a Strength check (DC 20) to pull it free.                                                                                                                                                                                                                                         |
| Oil      | This arrow has multiple uses. If three or more strike a single target, that target must make a [[rangoric-srd/skills/Acrobatics\|Acrobatics]] check DC 12 before doing anything that round or fall. If a thin cloth is wrapped around the vial and lit on fire, it explodes in a flash upon impact. The target takes 1d6 points of fire damage, and the flash attacks its Reflex at +5; on a hit, it is blinded for 1d3 rounds. It continues to burn for 1d4 points of damage for the next two rounds until the oil is consumed. |
| Poison   | These vials can contain a gas or contact version of any poison that is available in these forms. See [[rangoric-srd/rules/Afflictions#Poison\|Poison]] for the effects of poisons.                                                                                                                                                                                                                                                                                                                                               |

---
srd-type: "weapon"
section: "Equipment"
table-name: "Launcher, razor disk"
proficiency: "exotic"
category: "ranged"
cost-gp: 1
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
range-ft: 30
weight-lb: 2
damage-type: "Slashing"
ammunition: ["[[rangoric-srd/equipment/weapons/Razor Disks|Razor Disks]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: razor-disk-launcher
    base: breaks-as-projectile-weapon
    name: "Razor Disk Launcher"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/thrown]
    settable-values: [size]
    takes-ammunition: ammunition-kind/razor-disks
    weight: 20
    cost: 100
    die-count: 1
    die-sides: 10
    threat: 2
    range: 30
    damage-types: [slashing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-razor-disk-launcher
    name: "Weapon Proficiency (Razor Disk Launcher)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: razor-disk-launcher
---

# Razor Disk Launcher

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Slashing
- **Range** 30 ft.
- **Cost** 1 gp
- **Weight** 2 lb.

^stats

A razor disk launcher is a simple length of wood divided into four prongs by two deep slits cut at a cross along its length. The power of the weapon comes from the missiles themselves: sharp, often toothed, disks with short central axles. String is wound tightly around one end of a disk’s axle, and when properly loaded, a proficient wielder pulls the string away quickly, causing the disk to spin rapidly within the launcher. The wielder then snaps the launcher in the direction of a target, causing the spinning disk to fly toward it. Loading a disk and unwinding the string is a move equivalent action that provokes an attack of opportunity. Winding a string onto a disk requires a full round, although disks can be wound and stored ahead of time. Launching a disk without spinning it reduces the range increment to 10 feet and damage to 1d6.

---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Necromancy"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-necromantic-servant
    name: "Necromantic Servant (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: necromancy-implements
        count: 1
        as-of: levels
---

# Necromantic Servant

_A focus power of [[rangoric-srd/class-options/implement-schools/Necromancy Implements|necromancy implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to raise a single human [[rangoric-srd/monsters/skeletons/Human Warrior Skeleton|skeleton]] or human [[rangoric-srd/monsters/zombies/Zombie|zombie]] from the ground to serve you for 10 minutes per occultist level you possess or until it is destroyed, whichever comes first. This servant has a number of hit points equal to 1/2 your maximum hit point total (not adjusted for temporary hit points or other temporary increases). It also uses your base attack bonus and gains a bonus on damage rolls equal to 1/2 your occultist level. At 5th level, whenever the necromantic servant would be destroyed, if you are within medium range (100 feet + 10 feet per level) of the servant, you can expend 1 point of mental focus as an immediate action to cause the servant to return to full hit points. At 9th level, you can choose to give the servant the [[rangoric-srd/monsters/skeletons/Alternate Skeleton#Bloody Skeleton|bloody]] or [[rangoric-srd/monsters/skeletons/Alternate Skeleton#Burning Skeleton|burning]] simple template (if it’s a skeleton) or the [[rangoric-srd/monsters/zombies/Alternate Zombie#Fast Zombie|fast]] simple template (if it’s a zombie). At 13th level, when you take an immediate action to restore your servant, it splits into two servants. You can have a maximum number of servants in existence equal to 1/2 your occultist level. At 17th level, the servant gains a [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feat]] of your choice.

---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-31
tags: [core]
cards:
  - id: medicine-rank
    name: "Medicine Rank"
    tags: [skill-rank, trait-skill/caretaker]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: medicine-rank
        minimum: 1
    on: Medicine
    type: ranks
    magnitude: 1
  - id: query-skill-medicine-trained
    name: "Medicine Trained"
    tags: [query]
    steps:
      - add-value: Medicine
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-medicine-class-bonus
    name: "Medicine Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-medicine-trained
      - multiply-value: Medicine
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-medicine-ability
    name: "Medicine Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-medicine
    name: "Medicine"
    tags: [query]
    steps:
      - add-value: Medicine
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-medicine-ability
      - add-query: query-skill-medicine-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-medicine
    name: "Class Skill: Medicine"
    short-name: "Medicine"
    tags: [class-skill]
    on: Medicine
    type: class-skill
    magnitude: 1
---

# Medicine

Medicine is the trained study of the body and how to mend it: treating wounds and illness, surgery, and making remedies.

## First Aid

Medicine can take any [[rangoric-srd/actions/First Aid|First Aid]] action: stabilizing the dying, long-term care, and treating wounds, deadly wounds, poison and disease.

## Restoring Hit Points

**Check**: With a [[rangoric-srd/equipment/gear/Healer's Kit|healer’s kit]], a DC 15 check restores 1d4 hit points to a character who has lost some, up to his or her full normal total. This can be used successfully on a character only once per day. A character can’t benefit from both this and [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]] in the same day.

**Action**: Full action.

## Reviving

See the [[rangoric-srd/actions/Revive (Action)|Revive]] action.

## Surgery

See the [[rangoric-srd/actions/Perform Surgery|Perform Surgery]] action.

## Making Remedies

You make antitoxin and other remedies with Medicine instead of [[rangoric-srd/skills/Alchemy|Alchemy]], following the [[rangoric-srd/rules/Crafting|Crafting]] rules for time and raw materials and [[rangoric-srd/actions/Make an Alchemical Item|Alchemy’s]] for alchemical equipment. Antitoxin has a DC of 25. In tech settings, drugs and medicines are made the same way.

## For Every Use

**Try Again**: Yes for restoring hit points, reviving and surgery.

**Special**: Without the right kit or tools you take a –4 penalty. You can restore your own hit points with a –5 penalty, but you can’t revive yourself or operate on yourself.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the target recovers hit points and ability damage as if it had rested for a full day.

**10 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the target recovers hit points as if it had rested for a full day with long-term care.

**15 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the creature recovers hit point and ability damage as if it had rested for 3 days.

**20 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the target recovers hit point and ability damage as if it had rested for 3 days with long-term care.

## Occult Unlocks

Occult skill unlocks need the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat; see [[rangoric-srd/skills/Skills Overview#^occult-unlocks|Occult Skill Unlocks]] for who can use them and how often.

### Faith Healing

You apply esoteric principles to temporarily suspend or remove curses, diseases and ability damage.

**Items that help**: a [[rangoric-srd/equipment/gear/Portable Sweat Lodge|portable sweat lodge]], an [[rangoric-srd/magic-items/wondrous-items/Orgone Accumulator|orgone accumulator]].

**Check**: You can use faith healing once per day. The DC and effect of the Medicine check depend on the task you attempt. You can’t use faith healing on yourself.

_Restore Vitality_: You suppress [[rangoric-srd/rules/Special Abilities and Conditions#^ability-damaged|ability damage]]. You perform a 1-hour ceremony, then attempt a Medicine check against the DC of the effect that caused the ability damage. If you succeed, you suppress 1 point of ability damage for 1 hour, plus 1 more point and 1 more hour for every 5 by which your result exceeds the DC. A creature can benefit from this treatment no more than once per day.

_Suspend Affliction_: You treat one [[rangoric-srd/rules/Afflictions#Curse|curse]], [[rangoric-srd/rules/Afflictions#Disease|disease]] or [[rangoric-srd/rules/Afflictions#Poison|poison]] affecting a creature. You enter a deep trance for 1 hour while you treat the subject, then attempt your Medicine check. If you succeed, you suspend the affliction’s effects for 1 hour, plus 1 hour for every 5 by which you exceed the DC. This time doesn’t count against the effect’s duration (if any). The affliction can still be cured by other means while it’s suspended.

_Remove Affliction_: You can try to remove an affliction permanently in an 8-hour ceremony, after which you attempt a Medicine check. If your result is at least double 10 + the affliction’s attack bonus, the affliction attacks the sufferer once more with its original attack bonus, and is cast off permanently if it misses.

| Task               | DC                                          |
| ------------------ | ------------------------------------------- |
| Restore vitality   | 10 + the effect’s attack bonus              |
| Suspend affliction | 10 + the affliction’s attack bonus          |
| Remove affliction  | Double (10 + the affliction’s attack bonus) |

**Action**: Restoring vitality and suspending an affliction each take 1 hour in a quiet place. Removing an affliction permanently takes 8 hours of heavy activity.

**Try Again**: Varies. A creature can’t be the subject of faith healing more than once per day. You can’t try again to remove an affliction permanently.

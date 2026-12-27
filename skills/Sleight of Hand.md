---
srd-type: "skill"
section: "Skills"
key-ability: "Dex"
armor-check-penalty: true
status: draft
pi-review: scanned 2026-10-15
tags: [core]
cards:
  - id: sleight-of-hand-rank
    name: "Sleight of Hand Rank"
    tags: [skill-rank, trait-skill/criminal, trait-skill/vagabond-child, trait-skill/wisdom-in-the-flesh]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: sleight-of-hand-rank
        minimum: 1
    on: Sleight of Hand
    type: ranks
    magnitude: 1
  - id: query-skill-sleight-of-hand-trained
    name: "Sleight of Hand Trained"
    tags: [query]
    steps:
      - add-value: Sleight of Hand
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-sleight-of-hand-class-bonus
    name: "Sleight of Hand Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-sleight-of-hand-trained
      - multiply-value: Sleight of Hand
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-sleight-of-hand-ability
    name: "Sleight of Hand Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - multiply-query: query-skill-own-ability
        query-params:
          skill: Sleight of Hand
      - add-query: query-skill-wisdom-ability
        query-params:
          skill: Sleight of Hand
  - id: query-skill-sleight-of-hand
    name: "Sleight of Hand"
    tags: [query]
    steps:
      - add-value: Sleight of Hand
        best-of: [competence, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-sleight-of-hand-ability
      - add-query: query-skill-sleight-of-hand-class-bonus
      - add-query: query-armor-check-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-sleight-of-hand-open-locks
    name: "Sleight of Hand to open locks"
    tags: [query]
    steps:
      - add-value: [Sleight of Hand, Sleight of Hand to open locks]
        best-of: [competence, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-sleight-of-hand-ability
      - add-query: query-skill-sleight-of-hand-class-bonus
      - add-query: query-armor-check-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-sleight-of-hand
    name: "Class Skill: Sleight of Hand"
    short-name: "Sleight of Hand"
    tags: [class-skill]
    on: Sleight of Hand
    type: class-skill
    magnitude: 1
---

# Sleight of Hand

Sleight of Hand also covers picking locks; see [[#Picking Locks]]. It took in Open Lock.

**Check**: A DC 10 Sleight of Hand check lets you palm a coin-sized, unattended object. Performing a minor feat of legerdemain, such as making a coin disappear, also has a DC of 10 unless an observer is determined to note where the item went.

When you use this skill under close observation, your skill check is opposed by the observer’s [[rangoric-srd/skills/Perception|Perception]] check. The observer’s success doesn’t prevent you from performing the action, just from doing it unnoticed.

You can hide a small object (including a light weapon or an easily concealed ranged weapon, such as a dart, sling, or hand crossbow) on your body. Your Sleight of Hand check is opposed by the Perception check of anyone observing you or the [[rangoric-srd/skills/Investigation|Investigation]] check of anyone frisking you. In the latter case, the searcher gains a +4 bonus on the Investigation check, since it’s generally easier to find such an object than to hide it. A dagger is easier to hide than most light weapons, and grants you a +2 bonus on your Sleight of Hand check to conceal it. An extraordinarily small object, such as a coin, shuriken, or ring, grants you a +4 bonus on your Sleight of Hand check to conceal it, and heavy or baggy clothing (such as a cloak) grants you a +2 bonus on the check. Drawing a hidden weapon is a standard action and doesn’t provoke an attack of opportunity.

If you try to take something from another creature, you must make a DC 20 Sleight of Hand check to obtain it. The same Sleight of Hand check result is opposed by the opponent’s Perception to detect the attempt. If your result fails against it, the opponent notices the attempt, regardless of whether you got the item.

You can also use Sleight of Hand to entertain an audience as though you were using the Performance skill. In such a case, your “act” encompasses elements of legerdemain, juggling, and the like.

| Sleight of Hand DC | Task                                                                                                                                                                                                                                                                                         |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 10                 | Palm a coin-sized object, make a coin disappear                                                                                                                                                                                                                                              |
| 20                 | Lift a small object from a person                                                                                                                                                                                                                                                            |
| 50                 | Lift a sheathed weapon from another creature and hide it on the character’s person, if the weapon is no more than one size category larger than the character’s own size.                                                                                                                    |
| 80                 | Make an adjacent, willing creature or object of the character’s size or smaller “disappear” while in plain view. In fact, the willing creature or object is displaced up to 10 feet away-make a separate Stealth check to determine how well the “disappeared” creature or object is hidden. |

**Action**: Any Sleight of Hand check normally is a standard action. However, you may perform a Sleight of Hand check as a free action by taking a –20 penalty on the check.

**Try Again**: Yes, but after an initial failure, a second Sleight of Hand attempt against the same target (or while you are being watched by the same observer who noticed your previous attempt) increases the DC for the task by 10.

**Untrained**: An untrained Sleight of Hand check is simply a Dexterity check. Without actual training, you can’t succeed on any Sleight of Hand check with a DC higher than 10, except for hiding an object on your body.

## Advanced Uses

The character can lift another’s weapon and perform major feats of legerdemain.

## Picking Locks

See the [[rangoric-srd/actions/Pick a Lock|Pick a Lock]] action.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: When attempting a [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] or [[rangoric-srd/combat/Combat Maneuvers#Steal|steal]] maneuver, a successful Sleight of Hand check against your target's CMD grants a +2 circumstance bonus on your combat maneuver check.

**10 Ranks**: The penalty for attempting a Sleight of Hand check (including drawing a hidden weapon) as a move action is reduced to –10.

**15 Ranks**: You can attempt a Sleight of Hand check (including drawing a hidden weapon) as a swift action at a –20 penalty.

**20 Ranks**: You take no penalty for using Sleight of Hand as a move action (this overlaps the [[rangoric-srd/feats/Walking Sleight|Walking Sleight]] feat), and take only a –10 penalty when using it as a swift action.

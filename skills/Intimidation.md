---
srd-type: "skill"
section: "Skills"
key-ability: "Cha"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: intimidation-rank
    name: "Intimidation Rank"
    tags: [skill-rank, trait-skill/criminal, trait-skill/fiend-blood, trait-skill/influence]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: intimidation-rank
        minimum: 1
    on: Intimidation
    type: ranks
    magnitude: 1
  - id: query-skill-intimidation-trained
    name: "Intimidation Trained"
    tags: [query]
    steps:
      - add-value: Intimidation
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-intimidation-class-bonus
    name: "Intimidation Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-intimidation-trained
      - multiply-value: Intimidation
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-intimidation-ability
    name: "Intimidation Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
  - id: query-skill-intimidation
    name: "Intimidation"
    tags: [query]
    steps:
      - add-value: Intimidation
        best-of: [competence, enhancement, insight, morale, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-intimidation-ability
      - add-query: query-intimidating-prowess-strength
      - add-query: query-skill-intimidation-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-intimidation
    name: "Class Skill: Intimidation"
    short-name: "Intimidation"
    tags: [class-skill]
    on: Intimidation
    type: class-skill
    magnitude: 1
  - id: query-intimidate-dc
    name: "DC to Intimidate"
    tags: [query]
    steps:
      - add: 10
      - add-query: query-character-level
      - add-query: query-wisdom-modifier
      - add-value: DC to Intimidate
        sum-of: [untyped]
  - id: query-demoralize-dc
    name: "DC to Demoralize"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
      - multiply-value: Demoralize DC Adds Charisma
        best-of: [base]
      - add-query: query-intimidate-dc
---

# Intimidation

Intimidation covers threats and showing who's in charge. It was Intimidate.

**Check**: You can change another’s behavior with a successful check. The DC of this check is equal to 10 + the target’s Hit Dice + the target’s Wisdom modifier. If you succeed, you may treat the target as friendly, but only for the purpose of actions taken while it remains intimidated. (That is, the target retains its normal attitude, but will chat, advise, offer limited help, or advocate on your behalf while intimidated. See the [[rangoric-srd/skills/Persuasion|Persuasion]] skill for additional details.) The effect lasts as long as the target remains in your presence, and for 1d6×10 minutes afterward. Once it ends, the target treats you as unfriendly (or, if it was already unfriendly, as hostile) and may report you to the local authorities.

If you fail the check by 5 or more, the target provides you with incorrect or useless information, or otherwise frustrates your efforts.

_Demoralize Opponent_: You can also use Intimidation to weaken an opponent’s resolve in combat. The DC of this check is equal to 10 + the target’s Hit Dice + the target’s Wisdom modifier. If you succeed, the target becomes [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] for 1 round. This duration increases by 1 round for every 5 by which you beat the DC. A shaken character takes a –2 penalty on attack rolls, ability checks, and defenses. You can demoralize only an opponent within 30 feet that can clearly see and hear you. Demoralizing a creature that is already shaken from your demoralizing only extends how long it lasts; it doesn’t make the creature frightened, as other fear effects would.

**Action**: Varies. Changing another’s behavior requires 1 minute of interaction. Intimidating an opponent in combat is a standard action.

**Try Again**: Yes, but each additional attempt against the same target increases the DC by 5. This resets after 1 hour.

**Special**: You gain a +4 bonus on your Intimidation check for every size category that you are larger than your target. Conversely, you take a –4 penalty on your Intimidation check for every size category that you are smaller than your target.

Half-orcs are better at Intimidation; see the [[rangoric-srd/ancestries/Half-Orc|half-orc]].

A character immune to fear can’t be intimidated, nor can nonintelligent creatures.

## Advanced Uses

_Special_: The DC to intimidate any creature whose attitude is fanatic is increased by +20.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: If you exceed the DC to demoralize a target by at least 10, it is frightened for 1 round and shaken thereafter. It also attacks the target’s Will, with an attack bonus equal to your number of ranks in Intimidation, and a miss negates the frightened condition, but the target is still shaken, even if it has the [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-stalwart|stalwart]] ability.

**10 Ranks**: If you exceed the DC to demoralize a target by at least 10, it is panicked for 1 round or frightened for 1d4 rounds (your choice) and shaken thereafter. It also attacks the target’s Will, with an attack bonus equal to your number of ranks in Intimidation, and a miss negates the frightened or panicked condition, but the target is still shaken, even if it has the [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-stalwart|stalwart]] ability.

**15 Ranks**: If you exceed the DC to demoralize a target by at least 20, it is cowering for 1 round or panicked for 1d4 rounds (your choice) and frightened thereafter. It also attacks the target’s Will, with an attack bonus equal to your number of ranks in Intimidation, and a miss negates the cowering, panicked, and frightened conditions, but the target is still shaken, even if it has the [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-stalwart|stalwart]] ability.

**20 Ranks**: If you exceed the DC to demoralize a target by at least 20, it is cowering for 1d4 rounds and panicked thereafter. It also attacks the target’s Will, with an attack bonus equal to your number of ranks in Intimidation, and a miss negates the cowering and panicked conditions, but the target is still shaken, even if it has the [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-stalwart|stalwart]] ability.

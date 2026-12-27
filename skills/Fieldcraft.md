---
srd-type: "skill"
section: "Skills"
key-ability: "Wis"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: fieldcraft-rank
    name: "Fieldcraft Rank"
    tags: [skill-rank, trait-skill/caretaker, trait-skill/child-of-nature, trait-skill/militia-veteran]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: fieldcraft-rank
        minimum: 1
    on: Fieldcraft
    type: ranks
    magnitude: 1
  - id: query-skill-fieldcraft-trained
    name: "Fieldcraft Trained"
    tags: [query]
    steps:
      - add-value: Fieldcraft
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-fieldcraft-class-bonus
    name: "Fieldcraft Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-fieldcraft-trained
      - multiply-value: Fieldcraft
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-fieldcraft-ability
    name: "Fieldcraft Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
  - id: query-skill-fieldcraft
    name: "Fieldcraft"
    tags: [query]
    steps:
      - add-value: Fieldcraft
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-fieldcraft-ability
      - add-query: query-skill-fieldcraft-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-fieldcraft-follow-tracks
    name: "Fieldcraft to follow tracks"
    tags: [query]
    steps:
      - add-value: [Fieldcraft, Fieldcraft to follow tracks]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-fieldcraft-ability
      - add-query: query-skill-fieldcraft-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-fieldcraft
    name: "Class Skill: Fieldcraft"
    short-name: "Fieldcraft"
    tags: [class-skill]
    on: Fieldcraft
    type: class-skill
    magnitude: 1
---

# Fieldcraft

Fieldcraft covers living and working in the field: tracking, foraging and finding your way, keeping people alive, and knots and ropes. It joins Survival, Heal and Use Rope (which was Dex). Its healing uses are shared with Medicine as the First Aid actions.

## Survival

**Check**: You can keep yourself and others safe and fed in the wild. The table below gives the DCs for various tasks that require Fieldcraft checks.

Fieldcraft does not allow you to follow difficult tracks unless you are a ranger or have the [[rangoric-srd/feats/Track|Track]] feat (see the Restriction section below).

| Fieldcraft DC | Task                                                                                                                                                                                                                                                                              |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 10            | Get along in the wild. Move up to one-half your overland speed while hunting and foraging (no food or water supplies needed). You can provide food and water for one other person for every 2 points by which your check result exceeds 10.                                       |
| 15            | Gain a +2 bonus on Fortitude Defense against severe weather while moving up to one-half your overland speed, or gain a +4 bonus if you remain stationary. You may grant the same bonus to one other character for every 1 point by which your Fieldcraft check result exceeds 15. |
| Varies        | Keep from getting lost (see [[rangoric-srd/rules/Wilderness, Weather, and Environment#Getting Lost\|Getting Lost]]).                                                                                                                                                              |
| 15            | Avoid natural hazards, such as quicksand.                                                                                                                                                                                                                                         |
| 15            | Predict the weather up to 24 hours in advance. For every 5 points by which your Fieldcraft check result exceeds 15, you can predict the weather for one additional day in advance.                                                                                                |
| Varies        | Follow tracks (see the Track feat).                                                                                                                                                                                                                                               |
| 40            | Get along in the wild while moving at full speed. The character can provide food and water for one other person for every 2 points by which the check result exceeds 40.                                                                                                          |
| 60            | Severe weather’s attacks against your Fortitude always miss. The character can extend this benefit to one other character for every 2 points by which the check result exceeds 60.                                                                                                |
| 60            | Ignore overland movement penalties of terrain. The character and his or her mount can move at full overland speed regardless of terrain. The character can extend this benefit to one other character for every 5 points by which the check result exceeds 60.                    |
| 60            | Identify ancestry/kind of creature(s) by tracks (requires the Track feat).                                                                                                                                                                                                        |

**Action**: Varies. A single Fieldcraft check may represent activity over the course of hours or a full day. A Fieldcraft check made to find tracks is at least a full action, and it may take even longer.

**Try Again**: Varies. For getting along in the wild or for gaining the Fortitude Defense bonus noted in the table above, you make a Fieldcraft check once every 24 hours. The result of that check applies until the next check is made. To avoid getting lost, see [[rangoric-srd/rules/Wilderness, Weather, and Environment#Getting Lost|Getting Lost]]. To avoid natural hazards, you make a Fieldcraft check whenever the situation calls for one. Retries to avoid a specific natural hazard are not allowed. For finding tracks, you can retry a failed check after 1 hour (outdoors) or 10 minutes(indoors) of searching.

**Restriction**: Anyone can use Fieldcraft to find tracks, but following all but the easiest ones takes the [[rangoric-srd/feats/Track|Track]] feat (a ranger has it).

**Special**: If you have 2 or more ranks in Fieldcraft, you can automatically determine where true north lies in relation to yourself.

A [[rangoric-srd/classes/Ranger#^ranger-favored-enemy|ranger]] gains a bonus on Fieldcraft checks when using this skill to find or follow the tracks of a favored enemy.

### Advanced Uses

The character can ignore the effects of terrain on movement and withstand even the harshest weather. If the character is capable of tracking, he or she can identify the ancestries of creatures being tracked.

Wherever the character is, he or she can determine the direction to a location on the same plane.

| Familiarity with Location | DC  |
| ------------------------- | --- |
| Very familiar             | 40  |
| Studied carefully         | 60  |
| Seen casually             | 80  |
| Viewed once               | 100 |
| Description only          | 120 |

With a successful check, the character knows the direction to the desired location. This merely points the character in the direction of the location; it doesn’t provide him or her with information on how to get there, nor does it take into account any obstacles in the path. “Very familiar” represents a place where the character has been very often and where he or she feels at home. “Studied carefully” represents a place the character knows well, either because he or she has been there often or has used other means to study the place. “Seen casually” is a place that the character has viewed more than once, but which he or she has not studied. “Viewed once” is a place that the character has seen once, possibly using magic. “Description only” is a place whose location and appearance the character knows through someone else’s description.

## Healing

Fieldcraft can take any [[rangoric-srd/actions/First Aid|First Aid]] action: stabilizing the dying, long-term care, treating wounds, deadly wounds, poison and disease, and at high ranks quickening a patient’s recovery. [[rangoric-srd/skills/Medicine|Medicine]] can take them too, and has uses of its own.

## Ropes

**Check**: Most tasks with a rope are relatively simple. The DCs for various tasks utilizing this skill are summarized on the table below.

| Fieldcraft DC | Task                                                                             |
| ------------- | -------------------------------------------------------------------------------- |
| 10            | Tie a firm knot                                                                  |
| 10 (1)        | Secure a grappling hook                                                          |
| 15            | Tie a special knot, such as one that slips, slides slowly, or loosens with a tug |
| 15            | Tie a rope around yourself one-handed                                            |
| 15            | Splice two ropes together                                                        |
| Varies        | Bind a character                                                                 |
| 50            | Quick splicing                                                                   |
| 60            | Tie unique knot                                                                  |
| 80            | Animate held rope                                                                |

1 _Add 2 to the DC for every 10 feet the hook is thrown; see below._

_Secure a Grappling Hook_: Securing a grappling hook requires a Fieldcraft check (DC 10, +2 for every 10 feet of distance the grappling hook is thrown, to a maximum DC of 20 at 50 feet). Failure by 4 or less indicates that the hook fails to catch and falls, allowing you to try again. Failure by 5 or more indicates that the grappling hook initially holds, but comes loose after 1d4 rounds of supporting weight. This check is made secretly, so that you don’t know whether the rope will hold your weight.

_Bind a Character_: When you bind another character with a rope, any Escape Artist check that the bound character makes is opposed by your Fieldcraft check. You get a +10 bonus on this check because it is easier to bind someone than to escape from bonds. You don’t even make your Fieldcraft check until someone tries to escape.

**Action**: Varies. Throwing a grappling hook is a standard action that provokes an attack of opportunity. Tying a knot, tying a special knot, or tying a rope around yourself one-handed is a full action that provokes an attack of opportunity. Splicing two ropes together takes 5 minutes. Binding a character takes 1 minute.

**Special**: A [[rangoric-srd/equipment/gear/Rope, Silk|silk rope]] helps with Fieldcraft checks, and so does casting [[rangoric-srd/spells/Animate Rope|animate rope]] on the rope you use. These bonuses stack.

### Advanced Uses

The character can splice ropes together quickly, tie unique knots, and even animate a rope he or she holds.

_Quick Splicing_: The character can splice two ropes together as a move-equivalent action.

_Tie Unique Knot_: The character can tie a knot that only he or she knows how to untie. This doesn’t affect any Escape Artist checks made to escape these bindings.

_Animate Held Rope_: The character can command any rope he or she holds as if it had the animate rope spell cast upon it (except that using the skill in this way doesn’t grant any bonus on Fieldcraft checks made with the animated rope). Each command requires a separate Fieldcraft check. Because the effect isn’t magical, it can’t be dispelled.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

### Survival

**5 Ranks**: You reduce all nonlethal damage you take from heat, cold, starvation, or thirst by 1 point for every 5 ranks you possess in Fieldcraft.

**10 Ranks**: You can track creatures that leave no tracks, including flying and swimming creatures and creatures using trackless step or _pass without trace,_ taking a –20 penalty on your Fieldcraft check.

**15 Ranks**: Once per day, you can spend 1 hour and attempt a DC 30 Fieldcraft check. Success grants you cold resistance or fire resistance 5 for 24 hours. You can share this with one ally for every 5 by which you exceeded the check.

**20 Ranks**: You take only a –10 penalty when tracking creatures that leave no tracks.

### Healing

**5 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the target recovers hit points and ability damage as if it had rested for a full day.

**10 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the target recovers hit points as if it had rested for a full day with long-term care.

**15 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the creature recovers hit point and ability damage as if it had rested for 3 days.

**20 Ranks**: When you [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], the target recovers hit point and ability damage as if it had rested for 3 days with long-term care.

## Occult Unlocks

Occult skill unlocks need the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat; see [[rangoric-srd/skills/Skills Overview#^occult-unlocks|Occult Skill Unlocks]] for who can use them and how often.

### Dowsing

You channel mysterious forces in the nearby environment to locate hidden resources.

**Items that help**: a [[rangoric-srd/equipment/gear/Dowsing Rod|dowsing rod]], a [[rangoric-srd/magic-items/wondrous-items/Sensory Deprivation Hood|sensory deprivation hood]], a [[rangoric-srd/magic-items/rods/Witching Rod|witching rod]].

**Check**: Once per day, you can follow a [[rangoric-srd/equipment/gear/Dowsing Rod|dowsing rod]]’s movements to locate a particular kind of place. Each attempt takes 10 minutes of intense concentration, after which you attempt a Fieldcraft check against the DC on the table below. The most distant thing you can detect by dowsing is 400 feet + 40 feet per rank you have in Fieldcraft. The rod’s directions last for up to 10 minutes. You choose one target each time you dowse, and on a successful check you learn the following.

_Find Water_: The dowsing rod points toward the largest source of fresh water within range, including aquifers, lakes, ponds and springs.

_Grave Dowsing_: The dowsing rod points toward the largest burial site, cairn or tomb within range.

_Locate Metal and Gems_: You concentrate on a specific metal or mineral. On a successful check, the dowsing rod points to the largest quantity of it within range.

| Dowsing Target | DC  |
| -------------- | --- |
| Water          | 15  |
| Grave          | 20  |
| Mineral        | 25  |

**Action**: Dowsing takes 10 minutes to begin. Its results last for 10 minutes afterward.

**Try Again**: Yes. You can dowse from the same place more than once, but still only once per day.

---
srd-type: "skill"
section: "Skills"
key-ability: "Dex"
armor-check-penalty: true
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: acrobatics-rank
    name: "Acrobatics Rank"
    tags: [skill-rank, trait-skill/wisdom-in-the-flesh]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: acrobatics-rank
        minimum: 1
    on: Acrobatics
    type: ranks
    magnitude: 1
  - id: query-skill-acrobatics-trained
    name: "Acrobatics Trained"
    tags: [query]
    steps:
      - add-value: Acrobatics
        sum-of: [ranks]
      - at-most: 1
  - id: query-acrobatics-fighting-defensively # 1 with 2 or more ranks in Acrobatics: the third point of dodge fighting defensively gives, and total defense's 2 more (a rank is a half, rounded down at the end)
    name: "Acrobatics, Fighting Defensively and Total Defense"
    tags: [query]
    steps:
      - add-value: Acrobatics
        sum-of: [ranks]
      - divide: 2
      - at-most: 1
  - id: query-skill-acrobatics-class-bonus
    name: "Acrobatics Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-acrobatics-trained
      - multiply-value: Acrobatics
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-acrobatics-ability
    name: "Acrobatics Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - multiply-query: query-skill-own-ability
        query-params:
          skill: Acrobatics
      - add-query: query-skill-wisdom-ability
        query-params:
          skill: Acrobatics
  - id: query-skill-acrobatics
    name: "Acrobatics"
    tags: [query]
    steps:
      - add-value: Acrobatics
        best-of: [competence, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-acrobatics-ability
      - add-query: query-skill-acrobatics-class-bonus
      - add-query: query-skill-armor-check-penalty
        query-params:
          ignored: Acrobatics Armor Check Penalty Ignored
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-acrobatics-balance
    name: "Acrobatics to balance"
    tags: [query]
    steps:
      - add-value: [Acrobatics, Acrobatics to balance]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-acrobatics-ability
      - add-query: query-skill-acrobatics-class-bonus
      - add-query: query-skill-armor-check-penalty
        query-params:
          ignored: Acrobatics Armor Check Penalty Ignored
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-acrobatics-tumble # a check to tumble: Acrobatics, less 2 for each different foe already avoided this turn (Tumbled Past a Foe)
    name: "Acrobatics to tumble"
    tags: [query]
    steps:
      - add-value: [Acrobatics, Acrobatics to tumble]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, dodge, untyped, penalty]
      - add-query: query-skill-acrobatics-ability
      - add-query: query-skill-acrobatics-class-bonus
      - add-query: query-skill-armor-check-penalty
        query-params:
          ignored: Acrobatics Armor Check Penalty Ignored
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-tumble-through-dc # asked of the foe: "Opponent's CMD + 5", less 2 for a foe the tumbler has already avoided (Avoided by Tumbling), who isn't an additional opponent
    name: "Tumble Through DC"
    tags: [query]
    steps:
      - add-query: query-cmd
      - add: 5
      - add-value: Tumble DC
        sum-of: [penalty]
  - id: query-tumble-cost # feet of movement each foot through the foe's space takes with an action tagged tumble-cost: 2, "at one-half speed"; the rest of the move costs what it normally does
    name: "Tumbling Cost"
    tags: [query]
    steps:
      - add: 2
  - id: action-tumble-through
    name: "Tumble Through"
    tags: [action, through-target, tumble-cost, passes-without-provoking, provokes-on-miss]
    # Part of a move, so it has no action type of its own: the game offers it when a move's path meets a foe, one check
    # for each foe. A hit takes him through the foe's space, each foot there costing query-tumble-cost feet of the move
    # (tumble-cost), and stops that foe's attacks of opportunity on the way (passes-without-provoking); a miss ends the
    # move before that space, and the foe gets an attack of opportunity (provokes-on-miss).
    target: other # a foe, never himself
    actor-prerequisites:
      - query: query-slowed # not while armor or a load slows him
        maximum: 0
      - query: query-overloaded
        maximum: 0
      - query: query-card-by-id # tumbling while prone is a full action of its own
        query-params:
          id: prone
        maximum: 0
    do:
      - id: tumble
        attack-defense: query-tumble-through-dc
        attack-query: query-skill-acrobatics-tumble
    apply:
      - add-card: avoided-by-tumbling
        deck: penalties
        on-hit: tumble
    recoil:
      - add-card: tumbled-past
        deck: penalties
        on-added: avoided-by-tumbling # a foe who already holds one adds nothing: only "each additional opponent" counts
  - id: tumbled-past # on the tumbler, one for each different foe avoided: "The DC increases by 2 for each additional opponent avoided in 1 round"
    name: "Tumbled Past a Foe"
    tags: [penalty]
    on: Acrobatics to tumble # the DC's +2, taken off the check
    type: penalty
    magnitude: -2
    scalars:
      - id: duration-remaining
        start: 0 # until the end of his turn
    ends-at: turn-end
    each-round:
      - count-down: duration-remaining
  - id: avoided-by-tumbling # on the foe avoided, until the end of the tumbler's turn: tumbling by it again adds nothing to the DC
    name: "Avoided by Tumbling"
    tags: [penalty, unique]
    on: Tumble DC # gives back the 2 its own Tumbled Past a Foe takes off the check
    type: penalty
    magnitude: -2
    scalars:
      - id: duration-remaining
        start: 0
    ends-at: turn-end
    each-round:
      - count-down: duration-remaining
  - id: query-skill-acrobatics-fly
    name: "Acrobatics to fly"
    tags: [query]
    steps:
      - add-value: [Acrobatics, Acrobatics to fly]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-acrobatics-ability
      - add-query: query-skill-acrobatics-class-bonus
      - add-query: query-skill-armor-check-penalty
        query-params:
          ignored: Acrobatics Armor Check Penalty Ignored
      - add-query: query-acrobatics-fly-maneuverability
      - add-query: query-acrobatics-fly-size
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-acrobatics-fly-natural-20
    name: "Acrobatics to fly Natural 20"
    tags: [query]
    steps:
      - add-value: Acrobatics to fly Natural 20
        best-of: [base]
      - at-most: 1
  - id: query-acrobatics-fly-maneuverability
    name: "Flying Maneuverability Modifier"
    tags: [query]
    steps:
      - add-value: Fly Maneuverability
        best-of: [base]
  - id: query-acrobatics-fly-size
    name: "Flying Size Modifier"
    tags: [query]
    steps:
      - add-query: query-size-steps
      - multiply: -2
  - id: query-acrobatics-unlock-tier # 0 without Acrobatics's unlocks, else 1 to 4 for 5, 10, 15 and 20 ranks
    name: "Acrobatics Unlock Tier"
    tags: [query]
    steps:
      - add-query: query-skill-unlock-tier
        query-params:
          rank: acrobatics-rank
      - multiply-value: Acrobatics
        best-of: [skill-unlocks]
  - id: query-acrobatics-unlock-lands-on-feet # 20 ranks: never prone at the end of a fall
    name: "Acrobatics Unlock: Lands on Its Feet"
    tags: [query]
    steps:
      - add-query: query-acrobatics-unlock-tier
      - divide: 4
  - id: flying # while the character flies; the game adds it and takes it off, since a fly speed doesn't say it
    name: "Flying"
    tags: [buff, unique]
  - id: class-skill-acrobatics
    name: "Class Skill: Acrobatics"
    short-name: "Acrobatics"
    tags: [class-skill]
    on: Acrobatics
    type: class-skill
    magnitude: 1
---

# Acrobatics

Acrobatics covers keeping your footing, moving through and around foes, and landing well. It joins Balance and Tumble. Tumbling no longer needs training: anyone can try it.

## Balancing

**Check**: You can walk on a precarious surface. A successful check lets you move at half your speed along the surface for 1 round. A failure by 4 or less means you can’t move for 1 round. A failure by 5 or more means you fall. The difficulty varies with the surface, as follows:

| Surface             | DC Modifier (1) |
| ------------------- | --------------- |
| Lightly obstructed  | +2              |
| Severely obstructed | +5              |
| Lightly slippery    | +2              |
| Severely slippery   | +5              |
| Sloped or angled    | +2              |

1 _Add the appropriate modifier to the Acrobatics DC of a narrow surface.  
These modifiers stack._

**Narrow Surface Modifiers**

| Narrow Surface          | Acrobatics DC (1) | Difficult Surface      | Acrobatics DC (1) |
| ----------------------- | ----------------- | ---------------------- | ----------------- |
| 7–12 inches wide        | 10                | Uneven flagstone       | 10 (2)            |
| 2–6 inches wide         | 15                | Hewn stone floor       | 10 (2)            |
| Less than 2 inches wide | 20                | Sloped or angled floor | 10 (2)            |
| Less than 1 inch wide   | 40                |                        |                   |
| Hair-thin               | 60                |                        |                   |
| Liquid (3)              | 90                |                        |                   |
| Cloud                   | 120               |                        |                   |

1 _Add modifiers from Narrow Surface Modifiers, below, as appropriate._

2 _Only if running or charging. Failure by 4 or less means the character can’t run or [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]],  
but may otherwise act normally._

3 _Includes any other surface that couldn’t support the character’s weight, such as a fragile branch._

_Being Attacked while Balancing_: You are considered [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] while balancing, since you can’t move to avoid a blow, and thus you lose your Dexterity bonus to AC (if any). If you have 2 or more ranks in Acrobatics, you aren’t considered flat-footed while balancing. If you take damage while balancing, you must make another Acrobatics check against the same DC to remain standing.

_Accelerated Movement_: You can try to walk across a precarious surface more quickly than normal. If you accept a –5 penalty, you can move your full speed as a move action. (Moving twice your speed in a round requires two Acrobatics checks, one for each move action used.) You may also accept this penalty in order to [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]] across a precarious surface; charging requires one Acrobatics check for each multiple of your speed (or fraction thereof) that you charge.

**Action**: None. An Acrobatics check doesn’t require an action; it is made as part of another action or as a reaction to a situation.

## Tumbling

You can’t use Acrobatics to move past or through foes if your speed is reduced by carrying a [[rangoric-srd/rules/Carrying, Movement, and Exploration#Carrying Capacity|medium or heavy load]] or wearing [[rangoric-srd/equipment/Equipment Armor|medium or heavy armor]]. If an ability allows you to move at full speed under such conditions, you can use Acrobatics to move past or through foes.

**Check**: You can land softly when you fall or tumble past opponents. You can also tumble to entertain an audience (as though using the Performance skill). The DCs for various tasks involving the Acrobatics skill are given on the table below.

| Acrobatics DC                                                                        | Task                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 15                                                                                   | Treat a fall as if it were 10 feet shorter than it really is when determining damage.                                                                                                                                                                                                                                                                                                                                                          |
| Opponent’s [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense\|CMD]]     | Acrobatics at one-half speed as part of normal movement, provoking no attacks of opportunity while doing so. Failure means you provoke attacks of opportunity normally. Check separately for each opponent you move past, in the order in which you pass them (player’s choice of order in case of a tie). The DC increases by 2 for each additional opponent avoided in 1 round.                                                              |
| Opponent’s [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense\|CMD]] + 5 | Acrobatics at one-half speed through an area occupied by an enemy (over, under, or around the opponent) as part of normal movement, provoking no attacks of opportunity while doing so. Failure means you stop before entering the enemy-occupied area, lose the move action, and provoke an attack of opportunity from that enemy. Check separately for each opponent. The DC increases by 2 for each additional opponent avoided in 1 round. |
| 30                                                                                   | Treat a fall as if it were 20 feet shorter when determining damage (the [[rangoric-srd/feats/Cat's Fall\|Cat's Fall]] feat gives this on the DC 15 check).                                                                                                                                                                                                                                                                                     |
| 35                                                                                   | Free stand.                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 45                                                                                   | Treat a fall as if it were 30 feet shorter when determining damage.                                                                                                                                                                                                                                                                                                                                                                            |
| 50                                                                                   | Athletics vertical surface.                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 60                                                                                   | Treat a fall as if it were 40 feet shorter when determining damage.                                                                                                                                                                                                                                                                                                                                                                            |
| 100                                                                                  | Ignore falling damage.                                                                                                                                                                                                                                                                                                                                                                                                                         |

Obstructed or otherwise treacherous surfaces, such as natural cavern floors or undergrowth, are tough to tumble through. The DC for any Acrobatics check made to tumble into such a square is modified as indicated below.

| Surface Is . . .                                                            | DC Modifier |
| --------------------------------------------------------------------------- | ----------- |
| Lightly obstructed (scree, light rubble, shallow bog (1), undergrowth)      | +2          |
| Severely obstructed (natural cavern floor, dense rubble, dense undergrowth) | +5          |
| Lightly slippery (wet floor)                                                | +2          |
| Severely slippery (ice sheet)                                               | +5          |
| Sloped or angled                                                            | +2          |

1 _Tumbling is impossible in a deep bog._

_Accelerated Tumbling_: You try to tumble past or through enemies more quickly than normal. By increasing the DC of the check by 10, you can move at your full speed instead of one-half your speed.

_Tumbling while Prone_: You can tumble past or through enemies while [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]], but doing so takes a full action to move 5 feet, and the DC increases by 5.

**Action**: Not applicable. Tumbling is part of movement, so an Acrobatics check is part of a move action.

**Try Again**: Usually no. An audience, once it has judged a tumbler as an uninteresting performer, is not receptive to repeat performances. You can try to reduce damage from a fall as an instant reaction only once per fall.

**Special**: If you have 2 or more ranks in Acrobatics, you gain a +3 dodge bonus to AC when fighting defensively instead of the usual +2 dodge bonus to AC.

If you have 2 or more ranks in Acrobatics, you gain a +6 dodge bonus to AC when executing the total defense standard action instead of the usual +4 dodge bonus to AC.

### Advanced Uses

The character can fall from great heights without taking damage, move greater distances with an adjustment, or “climb” vertical surfaces with a series of bounces.

_Free Stand_: The character can stand up from prone as a free action (instead of as a move-equivalent action).

_Athletics Vertical Surface_: The character can climb up to 20 feet (as part of normal movement) by jumping and bouncing off walls, trees, or similar vertical surfaces. The character must have at least two vertical surfaces to bounce off, and the two must be within 10 feet of each other.

_Ignore Falling Damage_: The character can fall from any height and take no damage.

_Special_: A character with 22 or more ranks in Acrobatics gains a +5 dodge bonus when executing the fight defensively standard or full action, instead of a +2 bonus (or the +3 bonus from having 2 or more ranks). Increase this dodge bonus by +1 for every 10 additional ranks above 25 the character has. A character with 22 or more ranks in Acrobatics gains a +10 dodge bonus to AC when executing the total defense standard action, instead of a +4 bonus (or the +6 bonus from having 2 or more ranks). Increase this dodge bonus by +2 for every 10 additional ranks above 25 the character has.

## Flying

**Check**: Ordinary flying needs no check; see [[rangoric-srd/rules/Carrying, Movement, and Exploration#Tactical Aerial Movement|Tactical Aerial Movement]] for what a flying creature can do freely. Anything beyond that takes an Acrobatics check.

| Flying Maneuver                                          | DC  |
| -------------------------------------------------------- | --- |
| Move less than half speed and stay in the air            | 10  |
| Hover                                                    | 15  |
| Turn more than 45 degrees by spending 5 feet of movement | 15  |
| Turn 180 degrees by spending 10 feet of movement         | 20  |
| Fly up at more than a 45-degree angle                    | 20  |

_Attacked While Flying_: You aren’t flat-footed while flying. If you fly with wings and take damage, make a DC 10 check or lose 10 feet of altitude. This drop doesn’t provoke attacks of opportunity or count against your movement.

_Collision_: If you fly with wings and hit an object your size or larger, make a DC 25 check or plummet to the ground, taking falling damage.

_Avoiding Falling Damage_: If you’re falling and can fly, a DC 10 check negates the falling damage. You can’t make this check if you’re falling because of a failed flying check or a collision.

_High Wind_: Wind gives a penalty on flying checks: strong –2, severe –4, windstorm –8, hurricane –12, tornado –16. Being checked or blown away by wind is covered under [[rangoric-srd/rules/Wilderness, Weather, and Environment|wind effects]].

**Maneuverability and Size**: A creature with a natural fly speed adds a modifier for its maneuverability: clumsy –8, poor –4, average +0, good +4, perfect +8. A creature with no listed maneuverability counts as average. Size also counts: Fine +8, Diminutive +6, Tiny +4, Small +2, Medium +0, Large –2, Huge –4, Gargantuan –6, Colossal –8.

**Action**: None. A flying check is made as part of another action or in response to something that happens.

**Try Again**: Varies. You can try the same maneuver in later rounds. If you fly with wings and fail a check by 5 or more, you plummet to the ground, taking falling damage.

**Special**: A creature with a fly speed treats Acrobatics as a class skill.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

### Acrobatics

**5 Ranks**: You can move at normal speed through a threatened square without provoking an attack of opportunity by increasing the DC of the check by 5 (instead of by 10). You aren't denied your Dexterity bonus when attempting Acrobatics checks with DCs of 20 or lower.

**10 Ranks**: You can attempt an Acrobatics check at a –10 penalty and use the result as your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] against [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] maneuvers. You can also use 10 + your Acrobatics bonus, at a –10 penalty, in place of your Reflex Defense against falling. You must choose to use this ability before the trip attempt or the attack is rolled. With a successful DC 20 Acrobatics check, you treat an unintentional fall as 10 feet shorter plus 10 feet for every 10 by which you exceed the DC, and treat an intentional fall as 10 feet shorter for every 10 by which you exceed the DC.

**15 Ranks**: You do not provoke attacks of opportunity when standing up from prone.

**20 Ranks**: You never fall prone at the end of a fall as long as you remain conscious.

### Flying

**5 Ranks**: A successful DC 20 Acrobatics check allows you to make a 45-degree turn without sacrificing movement.

**10 Ranks**: A successful DC 30 Acrobatics check allows you to ascend at a 45-degree angle at full speed. You treat falls after midair collisions as 10 feet shorter with a successful DC 10 Acrobatics check, plus 10 feet for every 10 points by which you exceed the DC.

**15 Ranks**: A successful DC 30 Acrobatics check allows you to make a 90-degree turn without sacrificing movement, or a 180-degree turn by sacrificing 5 feet of movement. You are considered one size category larger when determining wind effects on flying checks.

**20 Ranks**: A successful DC 35 Acrobatics check allows you to fly straight up at full speed. You are considered two size categories larger when determining wind effects on flying checks.

---
srd-type: "skill"
section: "Skills"
key-ability: "Str"
armor-check-penalty: true
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: athletics-rank
    name: "Athletics Rank"
    tags: [skill-rank, trait-skill/wisdom-in-the-flesh]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: athletics-rank
        minimum: 1
    on: Athletics
    type: ranks
    magnitude: 1
  - id: query-skill-athletics-trained
    name: "Athletics Trained"
    tags: [query]
    steps:
      - add-value: Athletics
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-athletics-class-bonus
    name: "Athletics Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-athletics-trained
      - multiply-value: Athletics
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-athletics-ability
    name: "Athletics Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - multiply-query: query-skill-own-ability
        query-params:
          skill: Athletics
      - add-query: query-skill-wisdom-ability
        query-params:
          skill: Athletics
  - id: query-skill-athletics
    name: "Athletics"
    tags: [query]
    steps:
      - add-value: Athletics
        best-of: [competence, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-athletics-ability
      - add-query: query-skill-athletics-class-bonus
      - add-query: query-armor-check-penalty
      - add-query: query-armor-check-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-athletics-climb
    name: "Athletics to climb"
    tags: [query]
    steps:
      - add-value: [Athletics, Athletics to climb]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-athletics-ability
      - add-query: query-skill-athletics-class-bonus
      - add-query: query-athletics-climb-jump-armor-check-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-athletics-jump
    name: "Athletics to jump"
    tags: [query]
    steps:
      - add-value: [Athletics, Athletics to jump]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-athletics-ability
      - add-query: query-skill-athletics-class-bonus
      - add-query: query-athletics-climb-jump-armor-check-penalty
      - add-query: query-athletics-jump-speed-modifier
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-athletics-jump-running-start
    name: "Athletics to jump after a running start"
    tags: [query]
    steps:
      - add-value: [Athletics, Athletics to jump, Athletics to jump after a running start]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-athletics-ability
      - add-query: query-skill-athletics-class-bonus
      - add-query: query-athletics-climb-jump-armor-check-penalty
      - add-query: query-athletics-jump-speed-modifier
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-athletics-swim
    name: "Athletics to swim"
    tags: [query]
    steps:
      - add-value: [Athletics, Athletics to swim]
        best-of: [competence, enhancement, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-athletics-ability
      - add-query: query-skill-athletics-class-bonus
      - add-query: query-athletics-swim-armor-check-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-athletics-swim-natural-20
    name: "Athletics to swim Natural 20"
    tags: [query]
    steps:
      - add-value: Athletics to swim Natural 20
        best-of: [base]
      - at-most: 1
  - id: query-athletics-climb-jump-armor-check-penalty
    name: "Athletics Armor Check Penalty to Climb or Jump"
    tags: [query]
    steps:
      - add-query: query-athletics-climb-jump-body-armor-check-penalty
      - add-query: query-athletics-climb-jump-load-past-armor # the worse figure of the suit's and the load's
      - add-query: query-shield-check-penalty
      - add-query: query-shield-check-penalty
  - id: query-athletics-climb-jump-body-armor-check-penalty # the suit's part, doubled or its own figure
    name: "Athletics Body Armor Check Penalty to Climb or Jump"
    tags: [query]
    steps:
      - add-query: query-body-armor-check-penalty
      - multiply: 2
      - multiply-query: query-armor-keeps-climb-jump-penalty
      - add-query: query-armor-climb-jump-penalty
  - id: query-athletics-climb-jump-load-past-armor # twice the load's penalty, past the suit's part, else 0
    name: "Athletics Load Check Penalty to Climb or Jump Past Armor"
    tags: [query]
    steps:
      - add-query: query-load-check-penalty
      - multiply: 2
      - subtract-query: query-athletics-climb-jump-body-armor-check-penalty
      - at-most: 0
  - id: query-athletics-swim-armor-check-penalty
    name: "Athletics Armor Check Penalty to Swim"
    tags: [query]
    steps:
      - add-query: query-athletics-swim-body-armor-check-penalty
      - add-query: query-athletics-swim-load-past-armor # the worse figure of the suit's and the load's
      - add-query: query-shield-check-penalty
      - add-query: query-shield-check-penalty
  - id: query-athletics-swim-body-armor-check-penalty # the suit's part, doubled
    name: "Athletics Body Armor Check Penalty to Swim"
    tags: [query]
    steps:
      - add-query: query-body-armor-check-penalty
      - multiply: 2
      - multiply-query: query-armor-keeps-swim-penalty
  - id: query-athletics-swim-load-past-armor # twice the load's penalty, past the suit's part, else 0
    name: "Athletics Load Check Penalty to Swim Past Armor"
    tags: [query]
    steps:
      - add-query: query-load-check-penalty
      - multiply: 2
      - subtract-query: query-athletics-swim-body-armor-check-penalty
      - at-most: 0
  - id: query-athletics-jump-speed-tens-over
    name: "Speed Over 30 ft. (Tens)"
    tags: [query]
    steps:
      - add-query: query-speed
      - subtract: 30
      - at-least: 0
      - divide: 10
  - id: query-athletics-jump-speed-tens-under
    name: "Speed Under 30 ft. (Tens)"
    tags: [query]
    steps:
      - add: 30
      - subtract-query: query-speed
      - at-least: 0
      - divide: 10
  - id: query-athletics-jump-speed-modifier
    name: "Jump Speed Modifier"
    tags: [query]
    steps:
      - add-query: query-athletics-jump-speed-tens-over
      - multiply: 2
      - subtract-query: query-athletics-jump-speed-tens-under
      - subtract-query: query-athletics-jump-speed-tens-under
      - subtract-query: query-athletics-jump-speed-tens-under
      - multiply: 2
  - id: query-athletics-always-running-start
    name: "Always Running Start"
    tags: [query]
    steps:
      - add-value: Always Running Start
        best-of: [base]
      - at-most: 1
  - id: swimming # while the character swims; the game adds it and takes it off, since a swim speed doesn't say it
    name: "Swimming"
    tags: [buff, unique]
  - id: class-skill-athletics
    name: "Class Skill: Athletics"
    short-name: "Athletics"
    tags: [class-skill]
    on: Athletics
    type: class-skill
    magnitude: 1
---

# Athletics

Athletics covers climbing, jumping and swimming. It joins Climb, Jump and Swim. A climb or swim speed, and your land speed for jumping, change only that activity; see each section.

## Climbing

**Check**: With a successful Athletics check, you can advance up, down, or across a slope, a wall, or some other steep incline (or even a ceiling with handholds) at one-quarter your normal speed. A slope is considered to be any incline at an angle measuring less than 60 degrees; a wall is any incline at an angle measuring 60 degrees or more.

An Athletics check that fails by 4 or less means that you make no progress, and one that fails by 5 or more means that you fall from whatever height you have already attained.

A [[rangoric-srd/equipment/gear/Climber's Kit|climber’s kit]] helps with Athletics checks.

The DC of the check depends on the conditions of the climb. Compare the task with those on the following table to determine an appropriate DC.

| Athletics DC | Example Surface or Activity                                                                                                                                                                               |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0            | A slope too steep to walk up, or a knotted rope with a wall to brace against.                                                                                                                             |
| 5            | A rope with a wall to brace against, or a knotted rope, or a rope affected by the rope trick spell.                                                                                                       |
| 10           | A surface with ledges to hold on to and stand on, such as a very rough wall or a ship’s rigging.                                                                                                          |
| 15           | Any surface with adequate handholds and footholds (natural or artificial), such as a very rough natural rock surface or a tree, or an unknotted rope, or pulling yourself up when dangling by your hands. |
| 20           | An uneven surface with some narrow handholds and footholds, such as a typical wall in a dungeon or ruins.                                                                                                 |
| 25           | A rough surface, such as a natural rock wall or a brick wall.                                                                                                                                             |
| 25           | An overhang or ceiling with handholds but no footholds.                                                                                                                                                   |
| 70           | A perfectly smooth, flat, vertical surface.                                                                                                                                                               |
| 100          | A perfectly smooth, flat overhang or ceiling.                                                                                                                                                             |

| Athletics DC Modifier (1) | Example Surface or Activity                                                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| –10                       | Climbing a chimney (artificial or natural) or other location where you can brace against two opposite walls (reduces DC by 10). |
| –5                        | Climbing a corner where you can brace against perpendicular walls (reduces DC by 5).                                            |
| +5                        | Surface is slippery (increases DC by 5).                                                                                        |

1 _These modifiers are cumulative; use any that apply._

You need both hands free to climb, but you may cling to a wall with one hand while you cast a spell or take some other action that requires only one hand. While climbing, you can’t move to avoid a blow, so you lose your Dexterity bonus to AC (if any). You also can’t use a shield while climbing.

Any time you take damage while climbing, make an Athletics check against the DC of the slope or wall. Failure means you fall from your current height and sustain the appropriate falling damage.

_Accelerated Climbing_: You try to climb more quickly than normal. By accepting a –5 penalty, you can move half your speed (instead of one-quarter your speed).

_Making Your Own Handholds and Footholds_: You can make your own handholds and footholds by pounding pitons into a wall. Doing so takes 1 minute per piton, and one piton is needed per 3 feet of distance. As with any surface that offers handholds and footholds, a wall with pitons in it has a DC of 15. In the same way, a climber with a handaxe or similar implement can cut handholds in an ice wall.

_Catching Yourself When Falling_: It’s practically impossible to catch yourself on a wall while falling. Make an Athletics check (DC = wall’s DC + 20) to do so. It’s much easier to catch yourself on a slope (DC = slope’s DC + 10).

_Catching a Falling Character While Climbing_: If someone climbing above you or adjacent to you falls, you can attempt to catch the falling character if he or she is within your reach. Doing so requires a successful melee touch attack against the falling character (though he or she can voluntarily forego any Dexterity bonus to AC if desired). If you hit, you must immediately attempt an Athletics check (DC = wall’s DC + 10). Success indicates that you catch the falling character, but his or her total weight, including equipment, cannot exceed your heavy load limit or you automatically fall. If you fail your Athletics check by 4 or less, you fail to stop the character’s fall but don’t lose your grip on the wall. If you fail by 5 or more, you fail to stop the character’s fall and begin falling as well.

**Action**: Climbing is part of movement, so it’s generally part of a move action (and may be combined with other types of movement in a move action). Each move action that includes any climbing requires a separate Athletics check. Catching yourself or another falling character doesn’t take an action.

**Special**: You can use a rope to haul a character upward (or lower a character) through sheer strength. You can lift double your maximum load in this manner.

Halflings are better at climbing; see the [[rangoric-srd/ancestries/Halfling|halfling]].

The master of a [[rangoric-srd/class-options/familiars/Familiars|lizard familiar]] gains a bonus on Athletics checks.

A creature with a climb speed is better at climbing and always climbs carefully; see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]].

### Advanced Uses

_Rapid Climbing_: A character can climb his or her speed as a move-equivalent action, or double his or her speed as a full action (requiring two Athletics checks), but the character takes a -20 penalty on his or her check.

_Special_: The [[rangoric-srd/epic/feats/Legendary Climber|Legendary Climber]] feat removes the penalties for accelerated and rapid climbing.

## Jumping

**Check**: The DC and the distance you can cover vary according to the type of jump you are attempting (see below).

Your Athletics check is modified by your speed. If your speed is 30 feet then no modifier based on speed applies to the check. If your speed is less than 30 feet, you take a –6 penalty for every 10 feet of speed less than 30 feet. If your speed is greater than 30 feet, you gain a +4 bonus for every 10 feet beyond 30 feet.

All Athletics DCs given here assume that you get a running start, which requires that you move at least 20 feet in a straight line before attempting the jump. If you do not get a running start, the DC for the jump is doubled.

Distance moved by jumping is counted against your normal maximum movement in a round.

If you have ranks in Athletics and you succeed on an Athletics check, you land on your feet (when appropriate). If you attempt an Athletics check untrained, you land [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]] unless you beat the DC by 5 or more.

_Long Athletics_: A long jump is a horizontal jump, made across a gap like a chasm or stream. At the midpoint of the jump, you attain a vertical height equal to one-quarter of the horizontal distance. The DC for the jump is equal to the distance jumped (in feet).

If your check succeeds, you land on your feet at the far end. If you fail the check by less than 5, you don’t clear the distance, but you can try to grab the far edge of the gap: the GM rolls an attack at +5 against your Reflex Defense, and on a miss you grab it. You end your movement grasping the far edge. If that leaves you dangling over a chasm or gap, getting up requires a move action and a DC 15 Athletics check.

| Long Athletics Distance | Athletics DC (1) |
| ----------------------- | ---------------- |
| 5 feet                  | 5                |
| 10 feet                 | 10               |
| 15 feet                 | 15               |
| 20 feet                 | 20               |
| 25 feet                 | 25               |
| 30 feet                 | 30               |

1 _Requires a 20-foot running start. Without a running start, double the DC._

_High Athletics_: A high jump is a vertical leap made to reach a ledge high above or to grasp something overhead. The DC is equal to 4 times the distance to be cleared.

If you jumped up to grab something, a successful check indicates that you reached the desired height. If you wish to pull yourself up, you can do so with a move action and a DC 15 Athletics check. If you fail the Athletics check, you do not reach the height, and you land on your feet in the same spot from which you jumped. As with a long jump, the DC is doubled if you do not get a running start of at least 20 feet.

| High Athletics Distance (1) | Athletics DC (2) |
| --------------------------- | ---------------- |
| 1 foot                      | 4                |
| 2 feet                      | 8                |
| 3 feet                      | 12               |
| 4 feet                      | 16               |
| 5 feet                      | 20               |
| 6 feet                      | 24               |
| 7 feet                      | 28               |
| 8 feet                      | 32               |

1 _Not including vertical reach; see below._

2 _Requires a 20-foot running start. Without a running start, double the DC._

Obviously, the difficulty of reaching a given height varies according to the size of the character or creature. The maximum vertical reach (height the creature can reach without jumping) for an average creature of a given size is shown on the table below. (As a Medium creature, a typical human can reach 8 feet without jumping.) Quadrupedal creatures don’t have the same vertical reach as a bipedal creature; treat them as being one size category smaller.

| Creature Size | Vertical Reach |
| ------------- | -------------- |
| Colossal      | 128 ft.        |
| Gargantuan    | 64 ft.         |
| Huge          | 32 ft.         |
| Large         | 16 ft.         |
| Medium        | 8 ft.          |
| Small         | 4 ft.          |
| Tiny          | 2 ft.          |
| Diminutive    | 1 ft.          |
| Fine          | 1/2 ft.        |

_Hop Up_: You can jump up onto an object as tall as your waist, such as a table or small boulder, with a DC 10 Athletics check. Doing so counts as 10 feet of movement, so if your speed is 30 feet, you could move 20 feet, then hop up onto a counter. You do not need to get a running start to hop up, so the DC is not doubled if you do not get a running start.

_Jumping Down_: If you intentionally jump from a height, you take less damage than you would if you just fell. The DC to jump down from a height is 15. You do not have to get a running start to jump down, so the DC is not doubled if you do not get a running start.

If you succeed on the check, you take falling damage as if you had dropped 10 fewer feet than you actually did.

**Action**: None. An Athletics check is included in your movement, so it is part of a move action. If you run out of movement mid-jump, your next action (either on this turn or, if necessary, on your next turn) must be a move action to complete the jump.

**Special**: Effects that increase your movement also increase your jumping distance, since your check is modified by your speed.

The [[rangoric-srd/feats/Run|Run]] feat gives a bonus on Athletics checks for any jumps made after a running start.

Halflings are better at jumping; see the [[rangoric-srd/ancestries/Halfling|halfling]].

## Swimming

**Check**: Make an Athletics check once per round while you are in the water. Success means you may swim at up to one-half your speed (as a full action) or at one-quarter your speed (as a move action). If you fail by 4 or less, you make no progress through the water. If you fail by 5 or more, you go underwater.

If you are underwater, either because you failed an Athletics check or because you are swimming underwater intentionally, you must [[rangoric-srd/rules/Wilderness, Weather, and Environment#^hold-breath|hold your breath]]. If you fail the Constitution check to keep holding your breath, you begin to [[rangoric-srd/rules/Wilderness, Weather, and Environment#Drowning|drown]].

The DC for the Athletics check depends on the water, as given on the table below.

| Water                   | Athletics DC |
| ----------------------- | ------------ |
| Calm water              | 10           |
| Rough water             | 15           |
| Stormy water            | 20 (1)       |
| Swimming up a waterfall | 80           |

1 _You can’t take 10 on an Athletics check in stormy water,  
even if you aren’t otherwise being threatened or distracted._

Each hour that you swim, you must make a DC 20 Athletics check or take 1d6 points of nonlethal damage from fatigue.

**Action**: A successful Athletics check allows you to swim one-quarter of your speed as a move action or one-half your speed as a full action.

**Special**: Athletics checks are subject to double the normal armor check penalty and encumbrance penalty.

The [[rangoric-srd/feats/Endurance|Endurance]] feat gives a bonus on Athletics checks made to avoid taking nonlethal damage from fatigue.

A creature with a swim speed moves through water without making Athletics checks to swim and is better at the checks it does make; see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]].

### Advanced Uses

The character can swim up vertical surfaces, or swim much faster than normal.

_Athletics up Waterfall_: This use of the skill allows a character to swim an angled or vertical surface, as long as he or she remains completely or mostly immersed in water. Other examples might include swimming up a whirlpool or an incredibly large wave.

| Circumstance   | Check Modifier |
| -------------- | -------------- |
| Speed swimming | -20            |

_Speed Swimming_: By taking a -20 penalty on the check, a character can swim his or her speed as a move-equivalent action, or double his or her speed as a full action.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

### Climbing

**5 Ranks**: You are no longer denied your Dexterity bonus when climbing (this overlaps the [[rangoric-srd/feats/Monkey Moves|Monkey Moves]] feat).

**10 Ranks**: You gain a natural climb speed (but not the +8 ancestry bonus on Athletics checks to climb) of 10 feet, but only on surfaces with a climbing DC of 20 or lower.

**15 Ranks**: You gain a natural climb speed (but not the +8 ancestry bonus on Athletics checks to climb) equal to your base speed on surfaces with a climbing DC of 20 or lower, and of 10 feet on all other surfaces.

**20 Ranks**: You gain a natural climb speed equal to your base speed on all surfaces. If you have both hands free, you gain a +8 ancestry bonus on Athletics checks to climb.

### Jumping

**20 Ranks**: You double the result of any Athletics check when jumping.

### Swimming

**5 Ranks**: You gain a swim speed of 10 feet, but only in water with a swimming DC of 15 or lower.

**10 Ranks**: You gain a swim speed (though you do not gain the +8 ancestry bonus on Athletics checks to swim) equal to your base speed in water with a swimming DC of 15 or lower, or 10 feet in all other water.

**15 Ranks**: You ignore the penalties for using slashing or bludgeoning weapons underwater, as _freedom of movement._

**20 Ranks**: You gain a swim speed equal to your base speed in all water. If you have both hands free, you gain a +8 ancestry bonus on Athletics checks to swim.

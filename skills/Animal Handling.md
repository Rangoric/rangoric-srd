---
srd-type: "skill"
section: "Skills"
key-ability: "Cha"
status: draft
pi-review: 2026-10-22
tags: [flavor]
cards:
  - id: animal-handling-rank
    name: "Animal Handling Rank"
    tags: [skill-rank, flavor, trait-skill/militia-veteran, trait-skill/savanna-child]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: animal-handling-rank
        minimum: 1
    on: Animal Handling
    type: ranks
    magnitude: 1
  - id: query-skill-animal-handling-trained
    name: "Animal Handling Trained"
    tags: [query]
    steps:
      - add-value: Animal Handling
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-animal-handling-class-bonus
    name: "Animal Handling Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-animal-handling-trained
      - multiply: 3
  - id: query-skill-animal-handling-ability
    name: "Animal Handling Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
  - id: query-skill-animal-handling
    name: "Animal Handling"
    tags: [query]
    steps:
      - add-value: Animal Handling
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-animal-handling-ability
      - add-query: query-skill-animal-handling-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-animal-handling-animal-companion
    name: "Animal Handling with an animal companion"
    tags: [query]
    steps:
      - add-value: [Animal Handling, Animal Handling with an animal companion]
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-animal-handling-ability
      - add-query: query-skill-animal-handling-class-bonus
      - add-query: query-animal-companion-link-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-animal-handling
    name: "Class Skill: Animal Handling"
    tags: [flavor-class-skill]
    on: Animal Handling
    type: flavor-class-skill
    magnitude: 2
---

# Animal Handling

Animal Handling covers training, caring for and riding animals. It joins Handle Animal and Ride.

## Handling Animals

**Check**: The DC depends on what you are trying to do.

| Task                                  | Animal Handling DC |
| ------------------------------------- | ------------------ |
| Handle an animal                      | 10                 |
| “Push” an animal                      | 25                 |
| Teach an animal a trick               | 15 or 20 (1)       |
| Train an animal for a general purpose | 15 or 20 (1)       |
| Rear a wild animal                    | 15 + HD of animal  |

1 _See the specific trick or purpose below._

| General Purpose | DC  | General Purpose | DC  |
| --------------- | --- | --------------- | --- |
| Combat riding   | 20  | Hunting         | 20  |
| Fighting        | 20  | Performance     | 15  |
| Guarding        | 20  | Riding          | 15  |
| Heavy labor     | 15  |                 |     |

_Handle an Animal_: This task involves commanding an animal to perform a task or trick that it knows. If the animal is wounded or has taken any nonlethal damage or ability score damage, the DC increases by 2. If your check succeeds, the animal performs the task or trick on its next action.

_“Push” an Animal_: To push an animal means to get it to perform a task or trick that it doesn’t know but is physically capable of performing. This category also covers making an animal perform a forced march or forcing it to hustle for more than 1 hour between sleep cycles. If the animal is wounded or has taken any nonlethal damage or ability score damage, the DC increases by 2. If your check succeeds, the animal performs the task or trick on its next action.

_Teach an Animal a Trick_: You can teach an animal a specific trick with one week of work and a successful Animal Handling check against the indicated DC. An animal with an Intelligence score of 1 can learn a maximum of three tricks, while an animal with an Intelligence score of 2 can learn a maximum of six tricks. Possible tricks (and their associated DCs) include, but are not necessarily limited to, the following.

Attack (DC 20): The animal attacks apparent enemies. You may point to a particular creature that you wish the animal to attack, and it will comply if able. Normally, an animal will attack only humanoids, monstrous humanoids, giants, or other animals. Teaching an animal to attack all creatures (including such unnatural creatures as undead and aberrations) counts as two tricks.

Come (DC 15): The animal comes to you, even if it normally would not do so.

Defend (DC 20): The animal defends you (or is ready to defend you if no threat is present), even without any command being given. Alternatively, you can command the animal to defend a specific other character.

Down (DC 15): The animal breaks off from combat or otherwise backs down. An animal that doesn’t know this trick continues to fight until it must flee (due to injury, a fear effect, or the like) or its opponent is defeated.

Fetch (DC 15): The animal goes and gets something. If you do not point out a specific item, the animal fetches some random object.

Guard (DC 20): The animal stays in place and prevents others from approaching.

Heel (DC 15): The animal follows you closely, even to places where it normally wouldn’t go.

Performance (DC 15): The animal performs a variety of simple tricks, such as sitting up, rolling over, roaring or barking, and so on.

Seek (DC 15): The animal moves into an area and looks around for anything that is obviously alive or animate.

Stay (DC 15): The animal stays in place, waiting for you to return. It does not challenge other creatures that come by,

though it still defends itself if it needs to.

Track (DC 20): The animal tracks the scent presented to it. (This requires the animal to have the scent ability)

Work (DC 15): The animal pulls or pushes a medium or heavy load.

_Train an Animal for a Purpose_: Rather than teaching an animal individual tricks, you can simply train it for a general purpose. Essentially, an animal’s purpose represents a preselected set of known tricks that fit into a common scheme, such as guarding or heavy labor. The animal must meet all the normal prerequisites for all tricks included in the training package. If the package includes more than three tricks, the animal must have an Intelligence score of 2.

An animal can be trained for only one general purpose, though if the creature is capable of learning additional tricks (above and beyond those included in its general purpose), it may do so. Training an animal for a purpose requires fewer checks than teaching individual tricks does, but no less time.

Combat Riding (DC 20): An animal trained to bear a rider into combat knows the tricks attack, come, defend, down, guard, and heel. Training an animal for combat riding takes six weeks. You may also “upgrade” an animal trained for riding to one trained for combat riding by spending three weeks and making a successful DC 20 Animal Handling check. The new general purpose and tricks completely replace the animal’s previous purpose and any tricks it once knew. Warhorses and riding dogs are already trained to bear riders into combat, and they don’t require any additional training for this purpose.

Fighting (DC 20): An animal trained to engage in combat knows the tricks attack, down, and stay. Training an animal for fighting takes three weeks.

Guarding (DC 20): An animal trained to guard knows the tricks attack, defend, down, and guard. Training an animal for guarding takes four weeks.

Heavy Labor (DC 15): An animal trained for heavy labor knows the tricks come and work. Training an animal for heavy labor takes two weeks.

Hunting (DC 20): An animal trained for hunting knows the tricks attack, down, fetch, heel, seek, and track. Training an animal for hunting takes six weeks.

Performance (DC 15): An animal trained for performance knows the tricks come, fetch, heel, perform, and stay. Training an animal for performance takes five weeks.

Riding (DC 15): An animal trained to bear a rider knows the tricks come, heel, and stay. Training an animal for riding takes three weeks.

_Rear a Wild Animal_: To rear an animal means to raise a wild creature from infancy so that it becomes domesticated. A handler can rear as many as three creatures of the same kind at once. A successfully domesticated animal can be taught tricks at the same time it’s being raised, or it can be taught as a domesticated animal later.

**Action**: Varies. Handling an animal is a move action, while pushing an animal is a full action. (A druid or ranger handles and pushes her animal companion faster; see the druid’s [[rangoric-srd/classes/Druid#^animal-companion-link|link]] with her animal companion.) For tasks with specific time frames noted above, you must spend half this time (at the rate of 3 hours per day per animal being handled) working toward completion of the task before you attempt the Animal Handling check. If the check fails, your attempt to teach, rear, or train the animal fails and you need not complete the teaching, rearing, or training time. If the check succeeds, you must invest the remainder of the time to complete the teaching, rearing, or training. If the time is interrupted or the task is not followed through to completion, the attempt to teach, rear, or train the animal automatically fails.

**Try Again**: Yes, except for rearing an animal.

**Special**: You can use this skill on a creature with an Intelligence score of 1 or 2 that is not an animal, but the DC of any such check increases by 5. Such creatures have the same limit on tricks known as animals do.

A druid’s or ranger’s animal companion is easier to handle and knows bonus tricks; see the druid’s [[rangoric-srd/classes/Druid#^animal-companion-link|link]] with her animal companion.

**Untrained**: If you have no ranks in Animal Handling, you can use a Charisma check to handle and push domestic animals, but you can’t teach, rear, or train animals. A druid or ranger with no ranks in Animal Handling can use a Charisma check to handle and push her animal companion, but she can’t teach, rear, or train other nondomestic animals.

### Advanced Uses

The character can handle creatures other than animals, and can teach or train in much less time than normally required.

|                      |          |                          |
| -------------------- | -------- | ------------------------ |
| Task                 | Time     | DC                       |
| Rear magical beast   | 1 year   | 30 + HD of magical beast |
| Train magical beast  | 2 months | 40 + HD of magical beast |
| Rear vermin          | 6 months | 35 + HD of vermin        |
| Train vermin         | 2 months | 50 + HD of vermin        |
| Rear other creature  | Varies   | 40 + HD of creature      |
| Train other creature | 2 months | 60 + HD of creature      |

| Reduce Teaching/Training to . . . | DC Modifier |
| --------------------------------- | ----------- |
| 1 month                           | +25         |
| 1 day                             | +50         |
| 1 hour                            | +75         |
| 1 minute                          | +100        |

_Reduce Teaching/Training_: Normally, teaching or training a creature requires two months of time. A character can accelerate the process of teaching or training a creature, reducing the time required to the listed time, by adding the DC modifier to the base DC for teaching or training the creature. A character can’t reduce the required time to less than 1 minute.

## Riding

You can use your Dexterity modifier instead of your Charisma modifier on riding checks.

If you attempt to ride a creature that is ill suited as a mount, you take a –5 penalty on your Animal Handling checks.

**Check**: Typical riding actions don’t require checks. You can saddle, mount, ride, and dismount from a mount without a problem.

The following tasks do require checks.

| Task                | Animal Handling DC | Task                                                                    | Animal Handling DC |
| ------------------- | ------------------ | ----------------------------------------------------------------------- | ------------------ |
| Guide with knees    | 5                  | Leap                                                                    | 15                 |
| Stay in saddle      | 5                  | Spur mount                                                              | 15                 |
| Fight with warhorse | 10                 | Control mount in battle                                                 | 20                 |
| Cover               | 15                 | [[rangoric-srd/actions/Fast Mount or Dismount\|Fast mount or dismount]] | 20 (1)             |
| Soft fall           | 15                 |                                                                         |                    |
| Stand on mount      | 40                 | Attack from cover                                                       | 60                 |
| Unconscious control | 50                 |                                                                         |                    |

1 _Armor check penalty applies._

_Guide with Knees_: You can react instantly to guide your mount with your knees so that you can use both hands in combat. Make your Animal Handling check at the start of your turn. If you fail, you can use only one hand this round because you need to use the other to control your mount.

_Stay in Saddle_: You can react instantly to try to avoid falling when your mount rears or bolts unexpectedly or when you take damage. This usage does not take an action.

_Fight with Warhorse_: If you direct your war-trained mount to attack in battle, you can still make your own attack or attacks normally. This usage is a free action.

_Cover_: You can react instantly to drop down and hang alongside your mount, using it as cover. You can’t attack or cast spells while using your mount as cover. If you fail your Animal Handling check, you don’t get the cover benefit. This usage does not take an action.

_Soft Fall_: You can react instantly to try to take no damage when you fall off a mount—when it is killed or when it falls, for example. If you fail your Animal Handling check, you take 1d6 points of falling damage. This usage does not take an action.

_Leap_: You can get your mount to leap obstacles as part of its movement. Use your Animal Handling modifier or the mount’s [[rangoric-srd/skills/Athletics|Athletics]] modifier, whichever is lower, to see how far the creature can jump. If you fail your Animal Handling check, you fall off the mount when it leaps and take the appropriate falling damage (at least 1d6 points). This usage does not take an action, but is part of the mount’s movement.

_Spur Mount_: You can spur your mount to greater speed with a move action. A successful Animal Handling check increases the mount’s speed by 10 feet for 1 round but deals 1 point of damage to the creature. You can use this ability every round, but each consecutive round of additional speed deals twice as much damage to the mount as the previous round (2 points, 4 points, 8 points, and so on).

_Control Mount in Battle_: As a move action, you can attempt to control a light horse, pony, heavy horse, or other mount not trained for combat riding while in battle. If you fail the Animal Handling check, you can do nothing else in that round. You do not need to roll for warhorses or warponies.

_Fast Mount or Dismount_: See the [[rangoric-srd/actions/Fast Mount or Dismount|Fast Mount or Dismount]] action.

**Action**: Varies. Mounting or dismounting normally is a move action. Other checks are a move action, a free action, or no action at all, as noted above.

**Special**: If you are riding bareback, you take a –5 penalty on Animal Handling checks.

A [[rangoric-srd/equipment/gear/Saddle, Military|military saddle]] helps with Animal Handling checks related to staying in the saddle.

The Animal Handling skill is a prerequisite for the feats [[rangoric-srd/feats/Mounted Archery|Mounted Archery]], [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Ride-By Attack|Ride-By Attack]], [[rangoric-srd/feats/Spirited Charge|Spirited Charge]], [[rangoric-srd/feats/Trample|Trample]].

### Advanced Uses

The character can stand upon his or her mount in combat.

_Stand on Mount_: This allows the character to stand on his or her mount’s back even during movement or combat. The character takes no penalties to actions while doing so.

_Unconscious Control_: As a free action, the character can attempt to control a light horse, pony, or heavy horse while in combat. If the character fails, he or she controls the mount as a move-equivalent action. A character does not need to roll for warhorses or warponies.

_Attack from Cover_: The character can react instantly to drop down and hang alongside his or her mount, using it as one-half cover. The character can attack and cast spells while using his or her mount as cover without penalty. If the character fails, he or she doesn’t get the cover benefit.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

### Handling Animals

**5 Ranks**: Creatures you have trained gain a +2 bonus on Will Defense when adjacent to you.

**10 Ranks**: Creatures you have trained gain a +2 bonus on Will Defense whenever you are within 30 feet and clearly visible. You can teach a trick in 1 day by increasing the DC by 20.

**15 Ranks**: You can train an animal to understand your speech (as speak with animals) with 1 week of effort and a successful DC 30 Animal Handling check. Its actions are still limited by its Intelligence. You can teach a trick in 1 day (increasing the DC by 10) or 1 hour (increasing the DC by 20).

**20 Ranks**: You can make your speech understandable to any animal for 24 hours with a successful DC 30 Animal Handling check (DC 40 for magical beasts or vermin). You can teach a trick in 1 day, 1 hour (increasing the DC by 10), or 1 minute (increasing the DC by 20).

### Riding

**5 Ranks**: Your mount gains a +2 bonus on Fortitude Defense or Constitution checks to avoid becoming fatigued or exhausted. This bonus increases by 1 for every 5 ranks beyond 5 you possess in Animal Handling.

**10 Ranks**: When you spur your mount, its speed is increased by 20 feet, and it gains a +2 bonus on Reflex Defense and a +2 dodge bonus to AC.

**15 Ranks**: When an opponent targets you or your mount with a bull rush, drag, overrun, reposition, or trip [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]] while you are mounted, you can substitute the result of an Animal Handling check in place of your (or your mount's) CMD.

**20 Ranks**: When you spur your mount, its speed is increased by 30 feet, and it gains a +4 bonus on Reflex Defense and a +4 dodge bonus to AC.

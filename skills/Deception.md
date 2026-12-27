---
srd-type: "skill"
section: "Skills"
key-ability: "Cha"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: deception-rank
    name: "Deception Rank"
    tags: [skill-rank, trait-skill/fiend-blood]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: deception-rank
        minimum: 1
    on: Deception
    type: ranks
    magnitude: 1
  - id: query-skill-deception-trained
    name: "Deception Trained"
    tags: [query]
    steps:
      - add-value: Deception
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-deception-class-bonus
    name: "Deception Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-deception-trained
      - multiply-value: Deception
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-deception-ability
    name: "Deception Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
  - id: query-skill-deception
    name: "Deception"
    tags: [query]
    steps:
      - add-value: Deception
        best-of: [competence, enhancement, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-deception-ability
      - add-query: query-skill-deception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-deception
    name: "Class Skill: Deception"
    short-name: "Deception"
    tags: [class-skill]
    on: Deception
    type: class-skill
    magnitude: 1
---

# Deception

Deception covers lying, misleading and feinting. It was Bluff.

**Check**: A Deception check is opposed by the target’s [[rangoric-srd/skills/Sense Motive|Sense Motive]] check. See the accompanying table for examples of different kinds of bluffs and the modifier to the target’s Sense Motive check for each one.

Favorable and unfavorable circumstances weigh heavily on the outcome of a bluff. Two circumstances can weigh against you: The bluff is hard to believe, or the action that the target is asked to take goes against its self-interest, nature, personality, orders, or the like. If it’s important, you can distinguish between a bluff that fails because the target doesn’t believe it and one that fails because it just asks too much of the target. For instance, if the target gets a +10 bonus on its Sense Motive check because the bluff demands something risky, and the Sense Motive check succeeds by 10 or less, then the target didn’t so much see through the bluff as prove reluctant to go along with it. A target that succeeds by 11 or more has seen through the bluff.

A successful Deception check indicates that the target reacts as you wish, at least for a short time (usually 1 round or less) or believes something that you want it to believe. Deception, however, is not a suggestion spell.

A bluff requires interaction between you and the target. Creatures unaware of you cannot be bluffed.

_Feinting in Combat_: You can also use Deception to mislead an opponent in combat, so that it can’t dodge your next attack effectively. A feint has a DC instead of an opposed Sense Motive check: the [[rangoric-srd/combat/Combat Special Attacks#Feint|feint]] rule gives the DC, the action it takes, and the creatures it’s harder or impossible to use against.

_Creating a Diversion to Hide_: You can use Deception to create a momentary diversion so you can hide; see [[rangoric-srd/skills/Stealth#^creating-a-diversion|creating a diversion to hide]] in Stealth.

_Delivering a Secret Message_: You can use Deception to get a message across to another character without others understanding it. The DC is 15 for simple messages, or 20 for complex messages, especially those that rely on getting across new information. Failure by 4 or less means you can’t get the message across. Failure by 5 or more means that some false information has been implied or inferred. Anyone listening to the exchange can make a Sense Motive check opposed by your Deception to intercept your message (see Sense Motive).

**Action**: Varies. A Deception check made as part of general interaction always takes at least 1 round (and is at least a full action), but it can take much longer if you try something elaborate. Feinting takes the action the [[rangoric-srd/combat/Combat Special Attacks#Feint|feint]] rule gives. A Deception check made to create a diversion to hide is a standard action. A Deception check made to deliver a secret message doesn’t take an action; it is part of normal communication.

**Try Again**: Varies. If you fail to deceive someone, further attempts to deceive them take a –10 penalty and may be impossible (GM’s call), but you may retry freely on Deception checks made to feint in combat. Retries are also allowed when you are trying to send a message, but you may attempt such a retry only once per round. Each retry carries the same chance of miscommunication.

**Special**: A [[rangoric-srd/classes/Ranger#^ranger-favored-enemy|ranger]] gains a bonus on Deception checks when using this skill against a favored enemy.

The master of a [[rangoric-srd/class-options/familiars/Familiars|snake familiar]] gains a bonus on Deception checks.

**Deception Examples**

| Example Circumstances                                                  | Sense Motive Modifier |
| ---------------------------------------------------------------------- | --------------------- |
| The target wants to believe you.                                       | -5                    |
| The bluff is believable and doesn’t affect the target much.            | +0                    |
| The bluff is a little hard to believe or puts the target at some risk. | +5                    |
| The bluff is hard to believe or puts the target at significant risk.   | +10                   |
| The bluff is way out there, almost too incredible to consider.         | +20                   |
| You instill a suggestion in the target (see Advanced Uses).            | +50                   |

## Advanced Uses

The character can implant a nonmagical suggestion in a target, display a false alignment, or disguise his or her surface thoughts.

| Task                      | DC  |
| ------------------------- | --- |
| Display false alignment   | 70  |
| Disguise surface thoughts | 100 |

_Instill Suggestion in Target_: This is identical to the effect of the suggestion spell, except that it is nonmagical and lasts for only 10 minutes. It can be sensed as if it were an enchantment effect (Sense Motive DC 25).

_Display False Alignment_: The character can fool alignment-sensing effects by displaying a false alignment of his or her choice. Once set, a false alignment remains as long as the character remains conscious and awake. Setting or changing a false alignment requires a full action.

_Disguise Surface Thoughts_: The character can fool spells such as detect thoughts (or similar effects) by displaying false surface thoughts. While the character can’t completely mask the presence of his or her thoughts, he or she can change his or her apparent Intelligence score (and thus the character’s apparent mental strength) by as much as 10 points and can place any thought in his or her “surface thoughts” to be read by such spells or effects. If a character attempts to use Sense Motive to detect his or her surface thoughts (see the Sense Motive skill description), this becomes an opposed check (though any result lower than 100 automatically fails).

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: The penalty to Deception a creature after a failed check is halved unless you failed by 5 or more.

**10 Ranks**: You take no penalty to Deception a creature after a failed check unless you failed by 5 or more.

**15 Ranks**: Creatures magically attempting to read your thoughts, detect your alignment, or reveal when you are lying must attempt a caster level check (DC = 11 + your ranks in Deception) or the effect reveals nothing.

**20 Ranks**: As a full action, you can make a _suggestion_ (as the spell, maximum duration 1 hour) to a creature within 30 feet (Will, attack bonus +5 + your Charisma modifier). A creature your _suggestion_ misses is immune to further uses of this effect for 24 hours, and whenever the suggested creature is specifically confronted with proof of your manipulation, the suggestion attacks it again. This is an extraordinary mind-affecting compulsion.

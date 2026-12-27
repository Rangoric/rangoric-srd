---
srd-type: "skill"
section: "Skills"
key-ability: "Wis"
status: draft
pi-review: 2026-10-18
tags: [core]
cards:
  - id: perception-rank
    name: "Perception Rank"
    tags: [skill-rank]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: perception-rank
        minimum: 1
    on: Perception
    type: ranks
    magnitude: 1
  - id: query-skill-perception-trained
    name: "Perception Trained"
    tags: [query]
    steps:
      - add-value: Perception
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-perception-class-bonus
    name: "Perception Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-perception-trained
      - multiply-value: Perception
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-perception-ability
    name: "Perception Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
  - id: query-skill-perception
    name: "Perception"
    tags: [query]
    steps:
      - add-value: Perception
        best-of: [competence, insight, skill-focus, trait, dazzled]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-see
    name: "Perception to see"
    tags: [query]
    steps:
      - add-value: [Perception, Perception to see]
        best-of: [competence, insight, skill-focus, trait, dazzled]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-hear
    name: "Perception to hear"
    tags: [query]
    steps:
      - add-value: [Perception, Perception to hear]
        best-of: [competence, insight, skill-focus, trait, dazzled]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-smell
    name: "Perception to smell"
    tags: [query]
    steps:
      - add-value: [Perception, Perception to smell]
        best-of: [competence, insight, skill-focus, trait, dazzled]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-opposed
    name: "Opposed Perception"
    tags: [query]
    steps:
      - add-value: [Perception, Opposed Perception]
        best-of: [competence, insight, skill-focus, trait, dazzled, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-see-opposed
    name: "Opposed Perception to see"
    tags: [query]
    steps:
      - add-value: [Perception, Perception to see, Opposed Perception]
        best-of: [competence, insight, skill-focus, trait, dazzled, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-hear-opposed
    name: "Opposed Perception to hear"
    tags: [query]
    steps:
      - add-value: [Perception, Perception to hear, Opposed Perception]
        best-of: [competence, insight, skill-focus, trait, dazzled, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-perception-ability
      - add-query: query-skill-perception-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-perception-corporeal-bonus # a bonus, not a check: a game adds it to whichever Perception check it asks for (seeing, hearing, smelling, opposed or not) when the creature isn't incorporeal
    name: "Perception Bonus to Notice a Corporeal Creature"
    tags: [query]
    steps:
      - add-value: Perception to notice a corporeal creature
        sum-of: [ancestry, circumstance, untyped, penalty] # only types that add up: a best-of type here couldn't be weighed against the check's own
  - id: class-skill-perception
    name: "Class Skill: Perception"
    short-name: "Perception"
    tags: [class-skill]
    on: Perception
    type: class-skill
    magnitude: 1
---

# Perception

Perception replaces Spot and Listen: it covers noticing things by sight, by hearing and by smell. Finding concealed or secret doors, traps and other small details is still [[rangoric-srd/skills/Investigation|Investigation]], though passive Perception can notice that an area holds a trap (see [[rangoric-srd/rules/Traps|Traps]]).

**Check**: Perception is used primarily to notice characters or creatures who are trying not to be noticed. A creature trying not to be seen or heard makes a [[rangoric-srd/skills/Stealth|Stealth]] check opposed by your Perception; if you spend your action looking for it, you make the check instead, opposed by its Stealth. One Perception against one Stealth covers both. Sometimes a creature isn’t intentionally hiding but is still difficult to see or hear, so a successful Perception check is necessary to notice it.

Perception can also make you aware of an [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] creature near you, though you can’t actually see it.

Perception is also used to detect someone in disguise (see the [[rangoric-srd/skills/Imitation|Imitation]] skill), and to read lips when you can’t hear or understand what someone is saying.

Perception checks may be called for to determine the distance at which an encounter begins.

_Hearing_: To hear a noise, your Perception check is made against a DC that reflects how quiet the noise is, or your Perception opposes the Stealth check of someone trying to be quiet.

| Perception DC | Sound                                                                                       |
| ------------- | ------------------------------------------------------------------------------------------- |
| –10           | A battle                                                                                    |
| 0             | People talking (1)                                                                          |
| 5             | A person in medium armor walking at a slow pace (10 ft./round) trying not to make any noise |
| 10            | An unarmored person walking at a slow pace (15 ft./round) trying not to make any noise      |
| 15            | A 1st-level rogue using Stealth to sneak past the listener                                  |
| 15            | People whispering (1)                                                                       |
| 19            | A cat stalking                                                                              |
| 30            | An owl gliding in for a kill                                                                |

1 _If you beat the DC by 10 or more, you can make out what’s being said, assuming that you understand the language._

In the case of people trying to be quiet, the DCs given on the table could be replaced by Stealth checks, in which case the indicated DC would be their average check result.

_Smell_: You can notice a creature or thing by its smell if the smell is strong enough to reach you; the GM sets the DC. You learn that the smell is there, not where it comes from. A creature with the [[rangoric-srd/monsters/abilities/Scent|scent]] ability uses that ability instead.

_Modifiers_: These apply to every Perception check, by sight, by hearing or by smell, unless noted.

| Condition                        | Penalty |
| -------------------------------- | ------- |
| Per 10 feet of distance          | –1      |
| Distracted (not being observant) | –5      |
| Through a door (hearing)         | –5      |
| Through a stone wall (hearing)   | –15     |
| Asleep (hearing)                 | –10     |

_Read Lips_: To understand what someone is saying by reading lips, you must be within 30 feet of the speaker, be able to see him or her speak, and understand the speaker’s language. (This use of the skill is language-dependent.) The base DC is 15, but it increases for complex speech or an inarticulate speaker. You must maintain a line of sight to the lips being read.

If your Perception check succeeds, you can understand the general content of a minute’s worth of speaking, but you usually still miss certain details. If the check fails by 4 or less, you can’t read the speaker’s lips. If the check fails by 5 or more, you draw some incorrect conclusion about the speech. The check is rolled secretly in this case, so that you don’t know whether you succeeded or missed by 5.

**Action**: Varies. Every time you have a chance to notice something in a reactive manner (such as when someone makes a noise or you move into a new area), you make a [[rangoric-srd/skills/Skills Overview#^passive-checks|passive]] Perception check without using an action. Trying to notice something you failed to see or hear previously is a move action, and you roll. To read lips, you must concentrate for a full minute before making a Perception check, and you can’t perform any other action (other than moving at up to half speed) during this minute.

**Try Again**: Yes. You can try to notice something that you failed to see or hear previously at no penalty. You can attempt to read lips once per minute.

**Special**: When several characters are listening to the same thing, a single 1d20 roll can be used for all the individuals’ Perception checks.

Being [[rangoric-srd/rules/Special Abilities and Conditions#^fascinated|fascinated]] makes Perception checks made as reactions harder.

A [[rangoric-srd/classes/Ranger#^ranger-favored-enemy|ranger]] gains a bonus on Perception checks when using this skill against a favored enemy.

Some ancestries are better at noticing things; see the [[rangoric-srd/ancestries/PC Ancestries|ancestry]] for its ancestry bonuses.

The masters of some [[rangoric-srd/class-options/familiars/Familiars|familiars]] gain a bonus on Perception checks.

A sleeping character may make Perception checks to hear things (with the asleep penalty above). A successful check awakens the sleeper.

## Advanced Uses

The character can pinpoint the location of an invisible creature, or detect an illusion with a visual or auditory component.

| Task            | DC  |
| --------------- | --- |
| Defeat illusion | 80  |

_Invisible Creatures_: A high enough Perception check can reveal an [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] creature and even pinpoint where it is; the DCs are with invisibility.

_Defeat Illusion_: The character can automatically detect any illusion with a visual or auditory component for what it truly is. It needs no attack against the character’s Will, and the character doesn’t have to interact with the illusion (but he or she must be able to see it or hear its auditory component).

_Using Perception to Read Lips_

| Task                                       | DC Modifier |
| ------------------------------------------ | ----------- |
| Read lips while moving at up to full speed | +20         |
| Pronounce unfamiliar language              | +20         |

_Pronounce Unfamiliar Language_: This use of the skill allows a character to repeat the speech of an observed creature, potentially allowing a comrade to translate the speech. It doesn’t grant the character any ability to understand the language spoken.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: You remain alert to sounds even in your sleep, and the normal DC increase to Perception checks when you are sleeping is halved. The distance modifier on the DC of Perception checks you attempt is reduced to +1 per 20 feet.

**10 Ranks**: The distance modifier on the DC of Perception checks you attempt is reduced to +1 per 30 feet (this overlaps the [[rangoric-srd/feats/Eagle-Eyed|Eagle-Eyed]] feat). In addition, you gain a +5 bonus on Perception checks to notice or locate an invisible creature or object.

**15 Ranks**: You remain alert to sounds even in your sleep, and the normal DC increase to Perception checks when you are sleeping doesn't apply to you (this overlaps the [[rangoric-srd/feats/One Eye Open|One Eye Open]] feat). The distance modifier on the DC of your Perception checks is reduced to +1 per 40 feet.

**20 Ranks**: You gain a +10 bonus on Perception checks to notice invisible creatures or objects. The distance modifier on the DC of Perception checks you attempt is reduced to +1 per 60 feet.

## Occult Unlocks

Occult skill unlocks need the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat; see [[rangoric-srd/skills/Skills Overview#^occult-unlocks|Occult Skill Unlocks]] for who can use them and how often.

### Read Aura

Your psychic sensitivity lets you read the psychic and magical [[rangoric-srd/rules/Auras|auras]] of creatures and objects.

**Items that help**: [[rangoric-srd/equipment/gear/Aura Goggles|aura goggles]], a [[rangoric-srd/equipment/gear/Prismatic Crystal|prismatic crystal]].

**Check**: Once per day, you can examine the natural aura of a creature or object to discern its alignment, emotions, health or magic. This takes 10 minutes of concentration, after which you attempt a Perception check. Each time, you pick one of the four auras to read: alignment, emotion, health or magic. The check’s result applies only to that aura. You must stay within 30 feet of the subject for the whole reading. Objects usually have only magic auras, though some also have alignment auras (and intelligent items have emotion auras). You can try to read a kind of aura an object doesn’t have, but you learn nothing. The DC depends on the aura, as shown on the table.

_Read Alignment Aura_: You learn the subject’s alignment and the aura’s strength. An alignment aura’s strength depends on the creature’s Hit Dice or the item’s caster level, as described in _[[rangoric-srd/spells/Detect Evil|detect evil]]_.

_Read Emotion Aura_: The colors within the subject’s aura reveal its emotional state. If you succeed, you learn its disposition and its attitude toward every creature within 30 feet of it. For a number of rounds equal to the amount by which you exceeded the DC, you gain a +2 circumstance bonus on Deception, Persuasion, Intimidation and Sense Motive checks against it.

_Read Health Aura_: Watching the flow of vital force, you assess a creature’s physical condition. You learn whether it is unharmed or wounded, whether it is poisoned or diseased, and whether it is [[rangoric-srd/rules/Special Abilities and Conditions#^confused|confused]], [[rangoric-srd/rules/Special Abilities and Conditions#^disabled|disabled]], [[rangoric-srd/rules/Special Abilities and Conditions#^dying|dying]], [[rangoric-srd/rules/Special Abilities and Conditions#^nauseated|nauseated]], [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]], [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]], [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]] or [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|unconscious]]. You also learn how many points it has in its [[rangoric-srd/rules/Ki Pool|ki pool]], [[rangoric-srd/classes/Gunslinger#^gunslinger-grit|grit]] or a similar resource.

_Read Magic Aura_: You learn the number and power of all magical auras on a creature or object (see _[[rangoric-srd/spells/Detect Magic|detect magic]]_ for a magic aura’s power). If you succeed, you can attempt [[rangoric-srd/skills/Mysticism|Mysticism]] checks to learn the auras’ schools or identify a magic item’s properties, as normal. If the item is affected by _[[rangoric-srd/spells/Magic Aura|magic aura]]_ or a similar spell, you notice it and learn the item’s actual properties if your result exceeds the DC by 5 or more. If the spell is of a higher level (such as _[[rangoric-srd/spells/Aura Alteration (Spell)|aura alteration]]_), this threshold increases by 2 for every spell level above 1st.

| Task                | DC                                          |
| ------------------- | ------------------------------------------- |
| Read alignment aura | 15 + creature’s HD or item’s caster level   |
| Read emotion aura   | 20 + creature’s HD or item’s caster level\* |
| Read health aura    | 15 + creature’s HD                          |
| Read magic aura     | 20 + creature’s HD or item’s caster level   |

\* Intelligent items only.

**Action**: Reading an aura takes 10 minutes of study.

**Try Again**: Yes. You can read a creature’s or object’s aura more than once, whether the same aura or a different one, but you can still attempt only one check to read an aura per day.

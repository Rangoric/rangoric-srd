---
srd-type: "overview"
section: "Skills"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-skill-point-intelligence-modifier
    name: "Intelligence Modifier (Skill Points)"
    tags: [query]
    steps:
      - add-value: Intelligence
        best-of: [base]
        sum-of: [ancestry, untyped]
      - divide: 2
      - subtract: 5
  - id: skill-points-2
    name: "Skill Points (2 + Int)"
    decks:
      - id: skills
        name: "Skill Ranks"
        capacity:
          - tag: skill-rank
            value: query-skill-points-2
            as-of: levels
  - id: query-skill-points-2
    name: "Skill Points (2 + Int)"
    tags: [query]
    steps:
      - add: 2
      - add-query: query-skill-point-intelligence-modifier
      - at-least: 1
  - id: query-skill-rank-room
    name: "Skill Rank Room"
    tags: [query]
    params: [rank]
    steps:
      - count-cards-by-template: $rank
      - multiply: -1
      - add-query: query-character-level
  - id: query-skill-ranks # ranks in one skill, the value its rank cards write
    name: "Skill Ranks"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        sum-of: [ranks]
  - id: query-skill-ranks-at-least # 1 with at least `ranks` ranks in the skill, else 0
    name: "Skill Ranks at Least"
    tags: [query]
    params: [skill, ranks]
    steps:
      - add-query: query-skill-ranks
        query-params:
          skill: $skill
      - divide: $ranks
      - at-most: 1
  - id: query-class-skill # asked about a skill's rank card, with its `on` as `skill`: 1 for a class skill, ranks or not
    name: "Class Skill"
    tags: [query]
    params: [skill]
    steps:
      - count-subject-tags: flavor # a Flavor skill is always a class skill
      - add-value: $skill
        best-of: [class-skill]
      - at-most: 1
  - id: query-skill-own-ability # 1 while a skill uses its own ability, 0 while a card puts another in its place
    name: "Skill's Own Ability"
    tags: [query]
    params: [skill]
    steps:
      - add: 1
      - subtract-value: $skill
        best-of: [uses-wisdom]
      - at-least: 0
  - id: query-skill-wisdom-ability # the Wisdom modifier while a card puts Wisdom in place of the skill's own ability, else 0
    name: "Wisdom in Place of the Skill's Ability"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        best-of: [uses-wisdom]
      - multiply-query: query-wisdom-modifier
  - id: skill-points-4
    name: "Skill Points (4 + Int)"
    decks:
      - id: skills
        name: "Skill Ranks"
        capacity:
          - tag: skill-rank
            value: query-skill-points-4
            as-of: levels
  - id: query-skill-points-4
    name: "Skill Points (4 + Int)"
    tags: [query]
    steps:
      - add: 4
      - add-query: query-skill-point-intelligence-modifier
      - at-least: 1
  - id: skill-points-6
    name: "Skill Points (6 + Int)"
    decks:
      - id: skills
        name: "Skill Ranks"
        capacity:
          - tag: skill-rank
            value: query-skill-points-6
            as-of: levels
  - id: query-skill-points-6
    name: "Skill Points (6 + Int)"
    tags: [query]
    steps:
      - add: 6
      - add-query: query-skill-point-intelligence-modifier
      - at-least: 1
  - id: skill-points-8
    name: "Skill Points (8 + Int)"
    decks:
      - id: skills
        name: "Skill Ranks"
        capacity:
          - tag: skill-rank
            value: query-skill-points-8
            as-of: levels
  - id: query-skill-points-8
    name: "Skill Points (8 + Int)"
    tags: [query]
    steps:
      - add: 8
      - add-query: query-skill-point-intelligence-modifier
      - at-least: 1
  - id: skill-unlocks
    name: "Skill Unlocks"
    tags: [skill-unlocks, unique]
    pick-tags: [skill-rank]
    prerequisites:
      - query: query-skill-without-unlocks
        about: pick
        maximum: 0
      - query: query-skill-unlocks
        about: pick
        maximum: 0
    effects:
      - on: pick # read by the skill's own unlock queries
        type: skill-unlocks
        magnitude: 1
      - on: Skill Unlocks
        type: base
        magnitude: 1
        for: pick
  - id: query-skill-without-unlocks
    name: "Skill Without Unlocks"
    tags: [query]
    steps:
      - count-subject-tags: no-skill-unlocks
  - id: query-skill-unlocks # 1 when the character has the unlocks of the skill asked about, 0 for a skill with none
    name: "Skill Unlocks"
    tags: [query]
    steps:
      - add-value: Skill Unlocks
        best-of: [base]
      - subtract-query: query-skill-without-unlocks
      - at-least: 0
  - id: query-skill-unlock-tier
    name: "Skill Unlock Tier"
    tags: [query]
    params: [rank]
    steps:
      - count-cards-by-template: $rank
      - divide: 5
      - at-most: 4
  - id: query-skill-acrobatics-take-10-under-stress
    name: "Acrobatics Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Acrobatics Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-alchemy-take-10-under-stress
    name: "Alchemy Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Alchemy Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-animal-handling-take-10-under-stress
    name: "Animal Handling Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Animal Handling Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-appraise-take-10-under-stress
    name: "Appraise Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Appraise Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-arcana-take-10-under-stress
    name: "Arcana Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Arcana Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-athletics-take-10-under-stress
    name: "Athletics Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Athletics Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-background-take-10-under-stress
    name: "Background Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Background Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-computers-take-10-under-stress
    name: "Computers Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Computers Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-deception-take-10-under-stress
    name: "Deception Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Deception Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-dungeoneering-take-10-under-stress
    name: "Dungeoneering Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Dungeoneering Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-emulation-take-10-under-stress
    name: "Emulation Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Emulation Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-engineering-take-10-under-stress
    name: "Engineering Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Engineering Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-escape-artist-take-10-under-stress
    name: "Escape Artist Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Escape Artist Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-fieldcraft-take-10-under-stress
    name: "Fieldcraft Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Fieldcraft Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-imitation-take-10-under-stress
    name: "Imitation Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Imitation Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-intimidation-take-10-under-stress
    name: "Intimidation Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Intimidation Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-investigation-take-10-under-stress
    name: "Investigation Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Investigation Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-linguistics-take-10-under-stress
    name: "Linguistics Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Linguistics Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-medicine-take-10-under-stress
    name: "Medicine Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Medicine Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-meditation-take-10-under-stress
    name: "Meditation Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Meditation Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-mysticism-take-10-under-stress
    name: "Mysticism Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Mysticism Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-nature-take-10-under-stress
    name: "Nature Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Nature Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-perception-take-10-under-stress
    name: "Perception Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Perception Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-performance-take-10-under-stress
    name: "Performance Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Performance Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-persuasion-take-10-under-stress
    name: "Persuasion Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Persuasion Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-piloting-take-10-under-stress
    name: "Piloting Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Piloting Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-psionics-take-10-under-stress
    name: "Psionics Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Psionics Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-psychic-take-10-under-stress
    name: "Psychic Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Psychic Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-sense-motive-take-10-under-stress
    name: "Sense Motive Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Sense Motive Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-sleight-of-hand-take-10-under-stress
    name: "Sleight of Hand Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Sleight of Hand Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-society-take-10-under-stress
    name: "Society Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Society Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-stealth-take-10-under-stress
    name: "Stealth Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Stealth Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-tactics-take-10-under-stress
    name: "Tactics Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Tactics Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-theology-take-10-under-stress
    name: "Theology Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Theology Take 10 Under Stress, Knowledge Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-athletics-climb-take-10-under-stress
    name: "Athletics to climb Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Athletics Take 10 Under Stress, Athletics to climb Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-skill-athletics-swim-take-10-under-stress
    name: "Athletics to swim Take 10 Under Stress"
    tags: [query]
    steps:
      - add-value: [Athletics Take 10 Under Stress, Athletics to swim Take 10 Under Stress, Take 10 Under Stress]
        best-of: [base]
      - at-most: 1
  - id: query-take-10-where-not-allowed
    name: "Take 10 Where Not Allowed"
    tags: [query]
    steps:
      - add-value: Take 10 Where Not Allowed
        best-of: [base]
      - at-most: 1
  - id: query-knowledge-take-20-where-not-allowed
    name: "Knowledge Take 20 Where Not Allowed"
    tags: [query]
    steps:
      - add-value: Knowledge Take 20 Where Not Allowed
        best-of: [base]
      - at-most: 1
  - id: query-strength-check # a Strength check's bonus (Ability Checks): the Strength modifier, less negative levels and the shaken and sickened penalties
    name: "Strength Check"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-constitution-check # a Constitution check's bonus (Ability Checks): the Constitution modifier, less negative levels and the shaken and sickened penalties
    name: "Constitution Check"
    tags: [query]
    steps:
      - add-query: query-constitution-modifier
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
---

## Skills

### Skills Summary

**Skill Points**: Each level, including 1st, your class gives you a number of skill points, usually a set number plus your Intelligence modifier (always at least 1). You spend them when you gain the level; you can’t save them for later. ^skill-points

**Ranks**: Each skill point you spend gets you 1 rank (a +1 bonus on checks with that skill) in any skill. The most ranks you can have in a skill is your character level (for a monster, its Hit Dice). Many skills can be used even if you have no ranks in them; this is called making an untrained skill check. ^max-ranks

**Class Skills**: The skills on your class’s skill list are your class skills. If you have at least 1 rank in a class skill, you get a +3 bonus on checks with it. A skill that’s a class skill for any of your classes gets the bonus. ^class-skills

**Core and Flavor Skills**: Every skill is either a Core skill or a Flavor skill; its [[rangoric-srd/Tag Register|tag]] says which. Core skills are the ones an adventurer uses most days, and they are often tested against other people’s skills. ^core-and-flavor

**Flavor Skills**: Flavor skills are important for a character: they define things outside the skills someone would have and use most as an adventurer. Each character, regardless of class, gets 1 bonus Flavor skill point at each level, including 1st, to put into these, and can focus it on one or spread it over many. Class skill points can be spent on Flavor skills too. Flavor skills can be used untrained, and they are always class skills. A creature gets 1 Flavor skill point for each Hit Die, ancestry or class, as long as it has an Int score; Animals and Vermin take only lore subjects of [[rangoric-srd/skills/Background#Lore|Background]]. A monster’s stat block spends them only on Flavor skills it already has, and lists the rest as Unassigned Flavor Skill Points. The Flavor skills are [[rangoric-srd/skills/Animal Handling|Animal Handling]], [[rangoric-srd/skills/Appraise|Appraise]], [[rangoric-srd/skills/Background|Background]], [[rangoric-srd/skills/Linguistics|Linguistics]] and [[rangoric-srd/skills/Performance|Performance]]. A feature that grants a Flavor skill as a class skill gives a +2 bonus on that skill instead; these bonuses don't stack with each other. ^flavor-skills

**Skill Unlocks**: Reaching 5, 10, 15 and 20 ranks in a skill can unlock new abilities with it, listed in the Unlocks section of the skill’s note. The Knowledge skills share one set, in [[rangoric-srd/skills/Knowledge|Knowledge]]. You get a skill’s unlocks only through the [[rangoric-srd/feats/Signature Skill|Signature Skill]] feat or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]. Once you have them, you gain each tier’s unlock as soon as you have enough ranks. Something that lets you use another number in place of your ranks in a skill, such as your base attack bonus, changes only your skill modifier: it doesn’t count as ranks for unlocks or for rank prerequisites. ^skill-unlocks

**Occult Skill Unlocks**: Eight skills also have an occult skill unlock, an esoteric use listed in the Occult Unlocks section of the skill’s note: automatic writing ([[rangoric-srd/skills/Linguistics#Automatic Writing|Linguistics]]), dowsing ([[rangoric-srd/skills/Fieldcraft#Dowsing|Fieldcraft]]), faith healing ([[rangoric-srd/skills/Medicine#Faith Healing|Medicine]]), hypnotism ([[rangoric-srd/skills/Persuasion#Hypnotism|Persuasion]]), phrenology ([[rangoric-srd/skills/Arcana#Phrenology|Arcana]]), prognostication ([[rangoric-srd/skills/Sense Motive#Prognostication|Sense Motive]]), psychometry ([[rangoric-srd/skills/Appraise#Psychometry|Appraise]]) and read aura ([[rangoric-srd/skills/Perception#Read Aura|Perception]]). You can use them only if you can cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or have the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat, and only in a skill you’re trained in, even one that can normally be used untrained. They aren’t skill unlocks: they don’t come through Signature Skill. You can’t take 10 on an occult skill unlock. Each takes intense concentration and strenuous effort, so you can use each one only once per day (or once per week, as its entry says), and the limit covers all its uses: if you use hypnotism to implant a suggestion, you can’t also use it to recall a memory that day. ^occult-unlocks

**Using Skills**: To make a skill check, roll:

**1d20 + skill modifier (Skill modifier = skill rank + ability modifier + class skill bonus + miscellaneous modifiers)**

This roll works just like an attack roll— the higher the roll, the better. Either you’re trying to match or exceed a certain Difficulty Class (DC), or you’re trying to beat another character’s check result.

**Ability Modifier**: The ability modifier used in a skill check is the modifier for the skill’s key ability (the ability associated with the skill’s use). The key ability of each skill is noted in its description.

**Miscellaneous Modifiers**: Miscellaneous modifiers include ancestry bonuses, armor check penalties, and bonuses provided by feats, among others.

### Using Skills

When your character uses a skill, you make a skill check to see how well he or she does. The higher the result of the skill check, the better. Based on the circumstances, your result must match or beat a particular number (a DC or the result of an opposed skill check) for the check to be successful. The harder the task, the higher the number you need to roll.

Circumstances can affect your check. A character who is free to work without distractions can make a careful attempt and avoid simple mistakes. A character who has lots of time can try over and over again, thereby assuring the best outcome. If others help, the character may succeed where otherwise he or she would fail.

Even near-magical uses of skills are exceptional abilities (unless noted otherwise), so they function normally within areas of antimagic.

##### Skill Checks

A skill check takes into account a character’s training (skill rank), natural talent (ability modifier), and luck (the die roll). It may also take into account his or her ancestry’s knack for doing certain things (ancestry bonus) or what armor he or she is wearing (armor check penalty), or a certain feat the character possesses, among other things.

To make a skill check, roll 1d20 and add your character’s skill modifier for that skill. The skill modifier incorporates the character’s ranks in that skill and the ability modifier for that skill’s key ability, plus any other miscellaneous modifiers that may apply, including ancestry bonuses and armor check penalties. The higher the result, the better. Unlike with attack rolls against Armor Class, a natural roll of 20 on the d20 is not an automatic success, and a natural roll of 1 is not an automatic failure.

###### Difficulty Class

Some checks are made against a Difficulty Class (DC). The DC is a number (set using the skill rules as a guideline) that you must score as a result on your skill check in order to succeed.

**Table: Difficulty Class Examples**

| Difficulty (DC)        | Example (Skill Used)                                                                                                 |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Very easy (0)          | Notice something large in plain sight ([[rangoric-srd/skills/Perception\|Perception]])                               |
| Easy (5)               | Climb a knotted rope ([[rangoric-srd/skills/Athletics\|Athletics]])                                                  |
| Average (10)           | Hear an approaching guard ([[rangoric-srd/skills/Perception\|Perception]])                                           |
| Tough (15)             | Rig a wagon wheel to fall off ([[rangoric-srd/skills/Engineering\|Engineering]])                                     |
| Challenging (20)       | Swim in stormy water ([[rangoric-srd/skills/Athletics\|Athletics]])                                                  |
| Formidable (25)        | Open an average lock ([[rangoric-srd/skills/Sleight of Hand\|Sleight of Hand]])                                      |
| Heroic (30)            | Leap across a 30-foot chasm ([[rangoric-srd/skills/Athletics\|Athletics]])                                           |
| Nearly impossible (40) | Track a squad of orcs across hard ground after 24 hours of rainfall ([[rangoric-srd/skills/Fieldcraft\|Fieldcraft]]) |

###### Opposed Checks

An opposed check is a check whose success or failure is determined by comparing the check result to another character’s check result. In an opposed check, only the side that acts rolls. The other side doesn’t roll: it uses a passive result (see Passive Checks, below). The side that acts is the one trying to do something to the other or get past it, such as lying to it, sneaking past it, picking its pocket or slipping its bonds; where a rule says that one creature makes a check opposed by another’s, the creature making the check is the one acting. A side that spends its own action looking, such as a guard searching for an intruder, is the one acting instead, and rolls against 10 + the other side’s bonus. The roller succeeds if its result meets or beats the other side’s, and fails if it is lower. One check can be opposed by several creatures, such as one Stealth check against everyone who might notice you: it is compared with each of them.

When both sides act at once, such as two diplomats pleading opposite cases or two controllers giving one creature conflicting orders, both roll. The higher result succeeds, while the lower result fails. In case of a tie, the higher skill modifier wins. If these scores are the same, roll again to break the tie.

Opposed ability checks and opposed caster level checks work the same way.

**Table: Example Opposed Checks**

| Task                       | Skill (Key Ability)                                            | Opposing Skill (Key Ability)                               |
| -------------------------- | -------------------------------------------------------------- | ---------------------------------------------------------- |
| Con someone                | [[rangoric-srd/skills/Deception\|Deception]] (Cha)             | [[rangoric-srd/skills/Sense Motive\|Sense Motive]] (Wis)   |
| Pretend to be someone else | [[rangoric-srd/skills/Imitation\|Imitation]] (Int)             | [[rangoric-srd/skills/Perception\|Perception]] (Wis)       |
| Create a false map         | [[rangoric-srd/skills/Imitation\|Imitation]] (Int)             | [[rangoric-srd/skills/Investigation\|Investigation]] (Int) |
| Hide from someone          | [[rangoric-srd/skills/Stealth\|Stealth]] (Dex)                 | Perception (Wis)                                           |
| Make a bully back down     | [[rangoric-srd/skills/Intimidation\|Intimidation]] (Cha)       | None (a fixed DC; see Intimidation)                        |
| Sneak up on someone        | [[rangoric-srd/skills/Stealth\|Stealth]] (Dex)                 | [[rangoric-srd/skills/Perception\|Perception]] (Wis)       |
| Steal a coin pouch         | [[rangoric-srd/skills/Sleight of Hand\|Sleight of Hand]] (Dex) | Perception (Wis)                                           |
| Tie a prisoner securely    | [[rangoric-srd/skills/Fieldcraft\|Fieldcraft]] (Wis)           | [[rangoric-srd/skills/Escape Artist\|Escape Artist]] (Dex) |

###### Trying Again

In general, you can try a skill check again if you fail, and you can keep trying indefinitely. Some skills, however, have consequences of failure that must be taken into account. A few skills are virtually useless once a check has failed on an attempt to accomplish a particular task. For most skills, when a character has succeeded once at a given task, additional successes are meaningless.

###### Untrained Skill Checks

Generally, if your character attempts to use a skill he or she does not possess, you make a skill check as normal. The skill modifier doesn’t have a skill rank added in because the character has no ranks in the skill. Any other applicable modifiers, such as the modifier for the skill’s key ability, are applied to the check.

Some actions can be used only by someone who is trained in the skill.

###### Favorable and Unfavorable Conditions

Some situations may make a skill easier or harder to use, resulting in a bonus or penalty to the skill modifier for a skill check or a change to the DC of the skill check.

The chance of success can be altered in four ways to take into account exceptional circumstances.

1.  Give the skill user a +2 circumstance bonus to represent conditions that improve performance, such as having the perfect tool for the job, getting help from another character (see Combining Skill Attempts), or possessing unusually accurate information.
2.  Give the skill user a –2 circumstance penalty to represent conditions that hamper performance, such as being forced to use improvised tools or having misleading information.
3.  Reduce the DC by 2 to represent circumstances that make the task easier, such as having a friendly audience or doing work that can be subpar.
4.  Increase the DC by 2 to represent circumstances that make the task harder, such as having an uncooperative audience or doing work that must be flawless.

Conditions that affect your character’s ability to perform the skill change the skill modifier. Conditions that modify how well the character has to perform the skill to succeed change the DC. A bonus to the skill modifier and a reduction in the check’s DC have the same result: They create a better chance of success. But they represent different circumstances, and sometimes that difference is important.

###### Time and Skill Checks

Using a skill might take a round, take no time, or take several rounds or even longer. Most skill uses are standard actions, move actions, or full actions. Types of actions define how long activities take to perform within the framework of a combat round (6 seconds) and how movement is treated with respect to the activity. Some skill checks are instant and represent reactions to an event, or are included as part of an action. These skill checks are not actions. Other skill checks represent part of movement.

###### Checks without Rolls

A skill check represents an attempt to accomplish some goal, usually while under some sort of time pressure or distraction. Sometimes, though, a character can use a skill under more favorable conditions and eliminate the luck factor.

**Taking 10**: When your character is not being threatened or distracted, you may choose to take 10. Instead of rolling 1d20 for the skill check, calculate your result as if you had rolled a 10. For many routine tasks, taking 10 makes them automatically successful. Distractions or threats (such as combat) make it impossible for a character to take 10. In most cases, taking 10 is purely a safety measure—you know (or expect) that an average roll will succeed but fear that a poor roll might fail, so you elect to settle for the average roll (a 10). Taking 10 is especially useful in situations where a particularly high roll wouldn’t help. Two kinds of result use 10 + the bonus without anyone choosing to take 10: the side of an opposed check that doesn’t act (see Opposed Checks, above) and a passive check (below).

**Taking 20**: When you have plenty of time (generally 2 minutes for a skill that can normally be checked in 1 round, one full action, or one standard action), you are faced with no threats or distractions, and the skill being attempted carries no penalties for failure, you can take 20. In other words, eventually you will get a 20 on 1d20 if you roll enough times. Instead of rolling 1d20 for the skill check, just calculate your result as if you had rolled a 20. Taking 20 means you are trying until you get it right, and it assumes that you fail many times before succeeding. Taking 20 takes twenty times as long as making a single check would take. Since taking 20 assumes that the character will fail many times before succeeding, if you did attempt to take 20 on a skill that carries penalties for failure, your character would automatically incur those penalties before he or she could complete the task. Common “take 20” skills include Escape Artist, Sleight of Hand, and Investigation.

**Passive Checks**: When something happening around you could be noticed but isn’t part of what you’re doing, such as a poorly hidden enemy or a noise in the next room, you don’t roll: your result is 10 + your bonus, even when you are threatened or distracted. This is a passive check. Spending an action on it, such as a move action to look for something, means you are trying to do better, and you roll instead. An ability that lets you check for something as if you were actively looking, such as an elf’s keen senses, still gives you the passive check first; if the passive check fails to notice it, you roll as well. The side of an opposed check that doesn’t act uses a passive result in the same way. A creature that can’t take 10 on any check, such as one within reach of a [[rangoric-srd/feats/Disruptive Companion|disruptive companion]] or one with [[rangoric-srd/rules/afflictions/Schizophrenia (Insanity)|schizophrenia]], rolls instead of using a passive result. ^passive-checks

**Ability Checks and Caster Level Checks**: The normal take 10 and take 20 rules apply for ability checks. Neither rule applies to caster level checks.

##### Combining Skill Attempts

When more than one character tries the same skill at the same time and for the same purpose, their efforts may overlap.

###### Individual Events

Often, several characters attempt some action and each succeeds or fails independently. The result of one character’s Athletics check does not influence the results of other characters Athletics check.

###### Aid Another

You can help another character achieve success on his or her skill check by making the same kind of skill check in a cooperative effort. If you roll a 10 or higher on your check, the character you are helping gets a +2 bonus to his or her check, as per the rule for favorable conditions. (You can’t take 10 on a skill check to aid another.) In many cases, a character’s help won’t be beneficial, or only a limited number of characters can help at once.

In cases where the skill restricts who can achieve certain results you can’t aid another to grant a bonus to a task that your character couldn’t achieve alone.

##### Ability Checks

Sometimes a character tries to do something to which no specific skill really applies. In these cases, you make an ability check. An ability check is a roll of 1d20 plus the appropriate ability modifier. Essentially, you’re making an untrained skill check.

In some cases, an action is a straight test of one’s ability with no luck involved. Just as you wouldn’t make a height check to see who is taller, you don’t make a Strength check to see who is stronger.

### Skill Descriptions

This section describes each skill, including common uses and typical modifiers. Characters can sometimes use skills for purposes other than those noted here.

Here is the format for skill descriptions.

##### Skill Name

The skill name line includes (in addition to the name of the skill) the following information.

**Key Ability**: The abbreviation of the ability whose modifier applies to the skill check.

**Trained Only**: A skill is never trained only as a whole. An action can be marked trained only; then you need at least 1 rank in the skill you use for it. Every other use can be used untrained (with a rank of 0). If any special notes apply to trained or untrained use, they are covered in the Untrained section (see below).

**Armor Check Penalty**: If this notation is included in the skill name line, an armor check penalty applies (when appropriate) to checks using this skill. If this entry is absent, an armor check penalty does not apply.

The skill name line is followed by a general description of what using the skill represents. After the description are a few other types of information:

**Check**: What a character (“you” in the skill description) can do with a successful skill check and the check’s DC.

**Action**: The type of action using the skill requires, or the amount of time required for a check.

**Try Again**: Any conditions that apply to successive attempts to use the skill successfully. If the skill doesn’t allow you to attempt the same task more than once, or if failure carries an inherent penalty (such as with the [[rangoric-srd/skills/Athletics|Athletics]] skill), you can’t take 20. If this paragraph is omitted, the skill can be retried without any inherent penalty, other than the additional time required.

**Special**: Any extra facts that apply to the skill, such as special effects deriving from its use or bonuses that certain characters receive because of class, feat choices, or ancestry.

**Restriction**: The full utility of certain skills is restricted to characters of certain classes or characters who possess certain feats. This entry indicates whether any such restrictions exist for the skill.

**Untrained**: This entry indicates what a character without at least 1 rank in the skill can do with it. If this entry doesn’t appear, it means that the skill functions normally for untrained characters (if it can be used untrained) or that an untrained character can’t attempt the skill’s trained-only actions.

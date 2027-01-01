---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-08
kind: "Class"
image: "[[rangoric-art/pictures/class-cavalier.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: cavalier-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-4, cavalier-level-point]
  - id: cavalier-bonus-feat
    name: "Cavalier Bonus Feat"
    capacity:
      - tag: fighter-bonus
        value: 1
  - id: cavalier-tactician-feat
    name: "Tactician Feat"
    capacity:
      - tag: teamwork
        value: 1
cards:
  - id: cavalier-level-0
    name: "Cavalier"
    tags: [class-level, class-level/cavalier, level-slot, abstract, unique]
    decks: [cavalier-features]
  - id: cavalier-level-1
    base: cavalier-level-0
    name: "Cavalier 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 0
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [fortitude-good-bonus, cavalier-challenge-1, cavalier-mount, cavalier-tactician]
      - id: cavalier-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-deception, class-skill-intimidation, class-skill-persuasion, class-skill-sense-motive]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
      - order
      - cavalier-tactician-feat
  - id: cavalier-level-2
    base: cavalier-level-0
    name: "Cavalier 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 1
        as-of: levels
    decks:
      - order-ability-2
  - id: cavalier-level-3
    base: cavalier-level-0
    name: "Cavalier 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 2
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-cavaliers-charge]
  - id: cavalier-level-4
    base: cavalier-level-0
    name: "Cavalier 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 3
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-challenge-2, cavalier-expert-trainer]
  - id: cavalier-level-5
    base: cavalier-level-0
    name: "Cavalier 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 4
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-banner]
  - id: cavalier-level-6
    base: cavalier-level-0
    name: "Cavalier 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 5
        as-of: levels
    decks:
      - cavalier-bonus-feat
  - id: cavalier-level-7
    base: cavalier-level-0
    name: "Cavalier 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 6
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-challenge-3]
  - id: cavalier-level-8
    base: cavalier-level-0
    name: "Cavalier 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 7
        as-of: levels
    decks:
      - order-ability-8
  - id: cavalier-level-9
    base: cavalier-level-0
    name: "Cavalier 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 8
        as-of: levels
    decks:
      - cavalier-tactician-feat
      - id: cavalier-features
        cards: [cavalier-greater-tactician]
  - id: cavalier-level-10
    base: cavalier-level-0
    name: "Cavalier 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 9
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-challenge-4]
  - id: cavalier-level-11
    base: cavalier-level-0
    name: "Cavalier 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 10
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-mighty-charge]
  - id: cavalier-level-12
    base: cavalier-level-0
    name: "Cavalier 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 11
        as-of: levels
    decks:
      - cavalier-bonus-feat
      - id: cavalier-features
        cards: [cavalier-demanding-challenge]
  - id: cavalier-level-13
    base: cavalier-level-0
    name: "Cavalier 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 12
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-challenge-5]
  - id: cavalier-level-14
    base: cavalier-level-0
    name: "Cavalier 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 13
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-greater-banner]
  - id: cavalier-level-15
    base: cavalier-level-0
    name: "Cavalier 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 14
        as-of: levels
    decks:
      - order-ability-15
  - id: cavalier-level-16
    base: cavalier-level-0
    name: "Cavalier 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 15
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-challenge-6]
  - id: cavalier-level-17
    base: cavalier-level-0
    name: "Cavalier 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 16
        as-of: levels
    decks:
      - cavalier-tactician-feat
      - id: cavalier-features
        cards: [cavalier-master-tactician]
  - id: cavalier-level-18
    base: cavalier-level-0
    name: "Cavalier 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 17
        as-of: levels
    decks:
      - cavalier-bonus-feat
  - id: cavalier-level-19
    base: cavalier-level-0
    name: "Cavalier 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 18
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-challenge-7]
  - id: cavalier-level-20
    base: cavalier-level-0
    name: "Cavalier 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cavalier
        maximum: 19
        as-of: levels
    decks:
      - id: cavalier-features
        cards: [cavalier-supreme-charge]
  - id: cavalier-level-point
    name: "Cavalier Level +1"
    on: Cavalier Level
    type: levels
    magnitude: 1
  - id: query-cavalier-level
    name: "Cavalier Level"
    tags: [query]
    steps:
      - add-value: Cavalier Level
        sum-of: [levels]
  - id: cavalier-challenge-1
    name: "Challenge 1/day"
  - id: cavalier-challenge-2
    name: "Challenge 2/day"
  - id: cavalier-challenge-3
    name: "Challenge 3/day"
  - id: cavalier-challenge-4
    name: "Challenge 4/day"
  - id: cavalier-challenge-5
    name: "Challenge 5/day"
  - id: cavalier-challenge-6
    name: "Challenge 6/day"
  - id: cavalier-challenge-7
    name: "Challenge 7/day"
  - id: cavalier-mount
    name: "Mount"
    on: Animal Companion Link
    type: base
    magnitude: 1
  - id: cavalier-tactician
    name: "Tactician"
  - id: cavalier-cavaliers-charge
    name: "Cavalier's Charge"
  - id: cavalier-expert-trainer
    name: "Expert Trainer"
  - id: cavalier-banner
    name: "Banner"
  - id: cavalier-greater-tactician
    name: "Greater Tactician"
  - id: cavalier-mighty-charge
    name: "Mighty Charge"
  - id: cavalier-demanding-challenge
    name: "Demanding Challenge"
  - id: cavalier-greater-banner
    name: "Greater Banner"
  - id: cavalier-master-tactician
    name: "Master Tactician"
  - id: cavalier-supreme-charge
    name: "Supreme Charge"
---

# Cavalier

_Class_

![[rangoric-art/pictures/class-cavalier.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 4 + Int
- **Alignment** Any

While many warriors strive to perfect their art, spending all of their time honing their skill at martial arms, others spend as much effort dedicating themselves to a cause. These warriors, known as cavaliers, swear themselves to a purpose, serving it above all else. Cavaliers are skilled at fighting from horseback, and are often found charging across a battlefield, with the symbol of their order trailing on a long, fluttering banner. The cavalier’s true power comes from the conviction of his ideals, the oaths that he swears, and the challenges he makes.

**Role**: Cavaliers tend to marshal forces on the battlefield, using their mounted talents and challenges to control the flow of the fight. Outside of battle, cavaliers can be found advancing their cause through diplomacy and, if needed, subterfuge. The cavalier is no stranger to courtly intrigue and can hold his own in even the most delicate of social situations.

## Class Skills

The cavalier’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis). His [[rangoric-srd/class-options/orders/Orders|order]] adds more.

**Table: The Cavalier** ^table-the-cavalier

| Level | Special                                  |
| ----- | ---------------------------------------- |
| 1st   | Challenge 1/day, mount, order, tactician |
| 2nd   | Order ability                            |
| 3rd   | Cavalier's charge                        |
| 4th   | Challenge 2/day, expert trainer          |
| 5th   | Banner                                   |
| 6th   | Bonus feat                               |
| 7th   | Challenge 3/day                          |
| 8th   | Order ability                            |
| 9th   | Greater tactician                        |
| 10th  | Challenge 4/day                          |
| 11th  | Mighty charge                            |
| 12th  | Bonus feat, demanding challenge          |
| 13th  | Challenge 5/day                          |
| 14th  | Greater banner                           |
| 15th  | Order ability                            |
| 16th  | Challenge 6/day                          |
| 17th  | Master tactician                         |
| 18th  | Bonus feat                               |
| 19th  | Challenge 7/day                          |
| 20th  | Supreme charge                           |

## Class Features

All of the following are class features of the cavalier.

**Weapon and Armor Proficiency**: Cavaliers are proficient with all simple and martial weapons, with all types of armor (heavy, light, and medium) and with shields (except tower shields).

**Challenge (Ex)**: Once per day, a cavalier can challenge a foe to combat. As a swift action, the cavalier chooses one target within sight to challenge. The cavalier's melee attacks deal extra damage whenever the attacks are made against the target of his challenge. This extra damage is equal to the cavalier's level. The cavalier can use this ability once per day at 1st level, plus one additional time per day for every three levels beyond 1st, to a maximum of seven times per day at 19th level. ^cavalier-challenge

Challenging a foe requires much of the cavalier's concentration. The cavalier takes a –2 penalty to his Armor Class, except against attacks made by the target of his challenge.

The challenge remains in effect until the target is dead or unconscious or until the combat ends. Each cavalier's challenge also includes another effect which is listed in the section describing the cavalier's order.

**Mount (Ex)**: A cavalier gains the service of a loyal and trusty steed to carry him into battle. This mount functions as a druid’s [[rangoric-srd/classes/Druid#^druid-animal-companion|animal companion]], using the cavalier's level as his effective druid level. The creature must be one that he is capable of riding and is suitable as a mount. A Medium cavalier can select a camel or a horse. A Small cavalier can select a pony or wolf, but can also select a boar or a dog if he is at least 4th level. The GM might approve other animals as suitable mounts. ^cavalier-mount

A cavalier does not take an armor check penalty on [[rangoric-srd/skills/Animal Handling|Animal Handling]] checks to ride his mount. The mount is always considered combat trained and begins play with [[rangoric-srd/feats/Armor Proficiency (Light)|Light Armor Proficiency]] as a bonus feat. A cavalier’s mount does not gain the [[rangoric-srd/classes/Druid#^animal-companion-share-spell|share spells]] special ability.

A cavalier's bond with his mount is strong, with the pair learning to anticipate each other's moods and moves. Should a cavalier's mount die, the cavalier may find another mount to serve him after 1 week of mourning. This new mount does not gain the [[rangoric-srd/classes/Druid#^animal-companion-link|link]], [[rangoric-srd/classes/Druid#^animal-companion-evasion|evasion]], [[rangoric-srd/classes/Druid#^animal-companion-devotion|devotion]], or [[rangoric-srd/classes/Druid#^animal-companion-improved-evasion|improved evasion]] special abilities until the next time the cavalier gains a level.

**Order (Ex)**: At 1st level, a cavalier must pledge himself to a specific [[rangoric-srd/class-options/orders/Orders|order]]. The order grants the cavalier a number of bonuses, class skills, and special abilities. In addition, each order includes a number of edicts that the cavalier must follow. If he violates any of these edicts, he loses the benefits from his order's challenge ability for 24 hours. The violation of an edict is subject to GM interpretation. ^cavalier-order

A cavalier cannot change his order without undertaking a lengthy process to dedicate himself to a new cause. When this choice is made, he immediately loses all of the benefits from his old order. He must then follow the edicts of his new order for one entire level without gaining any benefits from that order. Once accomplished, he gains all of the bonuses from his new order. The orders are [[rangoric-srd/class-options/orders/Order of the Cockatrice|cockatrice]], [[rangoric-srd/class-options/orders/Order of the Dragon|dragon]], [[rangoric-srd/class-options/orders/Order of the Lion|lion]], [[rangoric-srd/class-options/orders/Order of the Shield|shield]], [[rangoric-srd/class-options/orders/Order of the Star|star]], [[rangoric-srd/class-options/orders/Order of the Sword|sword]], [[rangoric-srd/class-options/orders/Order of the Blue Rose|blue rose]], [[rangoric-srd/class-options/orders/Order of the Seal|seal]], [[rangoric-srd/class-options/orders/Order of the Tome|tome]], [[rangoric-srd/class-options/orders/Order of the Beast|beast]], [[rangoric-srd/class-options/orders/Order of the Paw|paw]], [[rangoric-srd/class-options/orders/Order of the Warrior|warrior]], [[rangoric-srd/class-options/orders/Order of the Eastern Star|eastern star]], [[rangoric-srd/class-options/orders/Order of the Shroud|shroud]], [[rangoric-srd/class-options/orders/Ronin|ronin]]; one note each (see [[rangoric-srd/class-options/orders/Orders|Orders]]). Their names might vary depending upon the campaign setting or GM’s preference.

**Tactician (Ex)**: At 1st level, a cavalier receives a [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feat]] as a bonus feat. He must meet the prerequisites for this feat. As a standard action, the cavalier can grant this feat to all allies within 30 feet who can see and hear him. Allies retain the use of this bonus feat for 3 rounds plus 1 round for every two levels the cavalier possesses. Allies do not need to meet the prerequisites of these bonus feats. The cavalier can use this ability once per day at 1st level, plus one additional time per day at 5th level and for every 5 levels thereafter. ^cavalier-tactician

The teamwork feats are the feats with the _teamwork_ [[rangoric-srd/Tag Register|tag]]; see [[rangoric-srd/feats/Feats Overview#Teamwork Feats|Teamwork Feats]] for how they work.

**Cavalier's Charge (Ex)**: At 3rd level, a cavalier learns to make more accurate charge attacks while mounted. The cavalier receives a +4 bonus on melee attack rolls on a charge while mounted (instead of the normal +2). In addition, the cavalier does not suffer any penalty to his AC after making a charge attack while mounted. ^cavalier-cavaliers-charge

**Expert Trainer (Ex)**: At 4th level, a cavalier learns to train mounts with speed and unsurpassed expertise. The cavalier receives a bonus equal to 1/2 his cavalier level whenever he uses [[rangoric-srd/skills/Animal Handling|Animal Handling]] on an animal that serves as a mount. In addition, he can reduce the time needed to teach a mount a new trick or train a mount for a general purpose to 1 day per 1 week required by increasing the DC by +5. He can also train more than one mount at once, although each mount after the first adds +2 to the DC. ^cavalier-expert-trainer

**Banner (Ex)**: At 5th level, a cavalier's banner becomes a symbol of inspiration to his allies and companions. As long as the cavalier's banner is clearly visible, all allies within 60 feet receive a +2 morale bonus on defenses against fear and a +1 morale bonus on attack rolls made as part of a charge. At 10th level, and every five levels thereafter, these bonuses increase by +1. The banner must be at least Small or larger and must be carried or displayed by the cavalier or his mount to function. ^cavalier-banner

**Bonus Feat**: At 6th level, and at every six levels thereafter, a cavalier gains a bonus feat in addition to those gained from normal advancement. These bonus feats must be selected from those listed as [[rangoric-srd/feats/Feats Fighter Bonus|combat feats]]. The cavalier must meet the prerequisites of these bonus feats. ^cavalier-bonus-feat

**Greater Tactician (Ex)**: At 9th level, the cavalier receives an additional [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feat]] as a bonus feat. He must meet the prerequisites for this feat. The cavalier can grant this feat to his allies using the tactician ability. Using the tactician ability is a swift action. ^cavalier-greater-tactician

**Mighty Charge (Ex)**: At 11th level, a cavalier learns to make devastating charge attacks while mounted. Double the threat range of any weapons wielded during a charge while mounted. This increase does not stack with other effects that increase the threat range of the weapon. In addition, the cavalier can make a free [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]], [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]], [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]], or [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuver if his charge attack is successful. This free combat maneuver does not provoke an attack of opportunity. ^cavalier-mighty-charge

**Demanding Challenge (Ex)**: At 12th level, whenever a cavalier declares a challenge, his target must pay attention to the threat he poses. As long as the target is within the threatened area of the cavalier, it takes a –2 penalty to its AC from attacks made by anyone other than the cavalier. ^cavalier-demanding-challenge

**Greater Banner (Ex)**: At 14th level, the cavalier's banner becomes a rallying call to his allies. All allies within 60 feet receive a +2 morale bonus on defenses against charm and compulsion spells and effects. In addition, while his banner is displayed, the cavalier can spend a standard action to wave the banner through the air, making any one spell or effect that is targeting allies within 60 feet attack each of them again, with its original attack bonus, and end for any ally it misses. Spells and effects that do not attack a defense are unaffected by this ability. An ally cannot benefit from this ability more than once per day. ^cavalier-greater-banner

**Master Tactician (Ex)**: At 17th level, the cavalier receives an additional [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feat]] as a bonus feat. He must meet the prerequisites for this feat. The cavalier can grant this feat to his allies using the tactician ability. Whenever the cavalier uses the tactician ability, he grants any two teamwork feats that he knows. He can select from any of his teamwork feats, not just his bonus feats. ^cavalier-master-tactician

**Supreme Charge (Ex)**: At 20th level, whenever the cavalier makes a charge attack while mounted, he deals double the normal amount of damage (or triple if using a lance). In addition, if the cavalier confirms a critical hit on a charge attack while mounted, the target is [[rangoric-srd/rules/conditions/Stunned (Condition)|stunned]] for 1d4 rounds. The charge also attacks the target's Will, its attack bonus the cavalier's base attack bonus, and on a miss the target is [[rangoric-srd/rules/conditions/Staggered (Condition)|staggered]] for 1d4 rounds instead. ^cavalier-supreme-charge

**Archetypes**: A cavalier can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The cavalier’s archetypes, with what each replaces: ^cavalier-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Cavalier]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The cavalier’s class bonuses, by ancestry: ^cavalier-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Cavalier]]

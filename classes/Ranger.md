---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: good
will: poor
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-02
decks:
  - id: ranger-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/ranger
        value: 1
cards:
  - id: ranger-spellcasting
    name: "Ranger Spellcasting"
    tags: [spellcasting, spellcasting/ranger, spellcasting-ability/wisdom, unique, abstract]
    effects:
      - on: Ranger Caster Level
        type: levels
        magnitude: 1
      - override: query-ranger-caster-level
  - id: query-ranger-caster-level
    name: "Ranger Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: Ranger Caster Level
        sum-of: [levels, untyped]
  - id: ranger-spellcasting-4
    base: ranger-spellcasting
    name: "Ranger Spellcasting 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 4
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 1
  - id: ranger-spellcasting-5
    base: ranger-spellcasting
    name: "Ranger Spellcasting 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 1
    effects:
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-6
    base: ranger-spellcasting
    name: "Ranger Spellcasting 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 2
  - id: ranger-spellcasting-7
    base: ranger-spellcasting
    name: "Ranger Spellcasting 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 3
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 2
  - id: ranger-spellcasting-8
    base: ranger-spellcasting
    name: "Ranger Spellcasting 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 4
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-9
    base: ranger-spellcasting
    name: "Ranger Spellcasting 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 5
    effects:
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-10
    base: ranger-spellcasting
    name: "Ranger Spellcasting 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 6
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 3
  - id: ranger-spellcasting-11
    base: ranger-spellcasting
    name: "Ranger Spellcasting 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 7
    effects:
      - on: Ranger Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-12
    base: ranger-spellcasting
    name: "Ranger Spellcasting 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 8
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-13
    base: ranger-spellcasting
    name: "Ranger Spellcasting 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 9
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 4
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 3
  - id: ranger-spellcasting-14
    base: ranger-spellcasting
    name: "Ranger Spellcasting 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 10
    effects:
      - on: Ranger Spells per Day (4th)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-15
    base: ranger-spellcasting
    name: "Ranger Spellcasting 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 11
    effects:
      - on: Ranger Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-16
    base: ranger-spellcasting
    name: "Ranger Spellcasting 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 12
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: ranger-spellcasting-17
    base: ranger-spellcasting
    name: "Ranger Spellcasting 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 13
    effects:
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 4
  - id: ranger-spellcasting-18
    base: ranger-spellcasting
    name: "Ranger Spellcasting 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 14
    effects:
      - on: Ranger Spells per Day (4th)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-19
    base: ranger-spellcasting
    name: "Ranger Spellcasting 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 15
    effects:
      - on: Ranger Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: ranger-spellcasting-20
    base: ranger-spellcasting
    name: "Ranger Spellcasting 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: spellcasting/ranger
        minimum: 16
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Ranger Spells per Day (4th)
        type: base
        magnitude: 3
---

## Character Classes

### Ranger

**Alignment**: Any.

**Hit Die**: d10.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude and Reflex, poor Will.

###### Class Skills

The ranger’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Skill Points at Each Level**: 6 + Int modifier.

**Table: The Ranger** ^table-the-ranger

| Level | Special                                | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th |
| ----- | -------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | 1st favored enemy, Track, wild empathy | —                   | —                   | —                   | —                   |
| 2nd   | Combat style feat                      | —                   | —                   | —                   | —                   |
| 3rd   | Endurance, 1st favored terrain         | —                   | —                   | —                   | —                   |
| 4th   | Hunter's bond                          | 0                   | —                   | —                   | —                   |
| 5th   | 2nd favored enemy                      | 1                   | —                   | —                   | —                   |
| 6th   | Combat style feat                      | 1                   | —                   | —                   | —                   |
| 7th   | Woodland stride                        | 1                   | 0                   | —                   | —                   |
| 8th   | Swift tracker, 2nd favored terrain     | 1                   | 1                   | —                   | —                   |
| 9th   | Evasion                                | 2                   | 1                   | —                   | —                   |
| 10th  | 3rd favored enemy, combat style feat   | 2                   | 1                   | 0                   | —                   |
| 11th  | Quarry                                 | 2                   | 1                   | 1                   | —                   |
| 12th  | Camouflage                             | 2                   | 2                   | 1                   | —                   |
| 13th  | 3rd favored terrain                    | 3                   | 2                   | 1                   | 0                   |
| 14th  | Combat style feat                      | 3                   | 2                   | 1                   | 1                   |
| 15th  | 4th favored enemy                      | 3                   | 2                   | 2                   | 1                   |
| 16th  | Improved evasion                       | 3                   | 3                   | 2                   | 1                   |
| 17th  | Hide in plain sight                    | 4                   | 3                   | 2                   | 1                   |
| 18th  | 4th favored terrain, combat style feat | 4                   | 3                   | 2                   | 2                   |
| 19th  | Improved quarry                        | 4                   | 3                   | 3                   | 2                   |
| 20th  | 5th favored enemy, master hunter       | 4                   | 4                   | 3                   | 3                   |

###### Class Features

All of the following are class features of the ranger.

**Weapon and Armor Proficiency**: A ranger is proficient with all simple and martial weapons, and with light armor, medium armor, and shields (except tower shields).

**Favored Enemy (Ex)**: At 1st level, a ranger may select a type of creature from among those given on Table: Ranger Favored Enemies. The ranger gains a +2 bonus on [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks when using these skills against creatures of this type. Likewise, he gets a +2 bonus on weapon attack and damage rolls against such creatures. He also gains the bonus on [[rangoric-srd/skills/Knowledge|Knowledge skill]] checks against creatures of this type, and can make Knowledge checks untrained when attempting to identify them. ^ranger-favored-enemy

At 5th level and every five levels thereafter (10th, 15th, and 20th level), the ranger may select an additional favored enemy from those given on the table. In addition, at each such interval, the bonus against any one favored enemy (including the one just selected, if so desired) increases by 2.

If the ranger chooses humanoids or outsiders as a favored enemy, he must also choose an associated subtype, as indicated on the table. (There are other subtypes of humanoid to choose from; those on the table are merely the most common.) If a specific creature falls into more than one category of favored enemy, the ranger’s bonuses do not stack; he simply uses whichever bonus is higher.

**Table: Ranger Favored Enemies** ^table-ranger-favored-enemies

| Type (Subtype)     | Type (Subtype)       | Type (Subtype)       | Type (Subtype)    |
| ------------------ | -------------------- | -------------------- | ----------------- |
| Aberration         | Humanoid (dwarf)     | Humanoid (reptilian) | Outsider (fire)   |
| Animal             | Humanoid (elf)       | Magical beast        | Outsider (good)   |
| Construct          | Humanoid (goblinoid) | Monstrous humanoid   | Outsider (lawful) |
| Dragon             | Humanoid (gnoll)     | Ooze                 | Outsider (native) |
| Elemental          | Humanoid (gnome)     | Outsider (air)       | Outsider (water)  |
| Fey                | Humanoid (halfling)  | Outsider (chaotic)   | Plant             |
| Giant              | Humanoid (human)     | Outsider (earth)     | Undead            |
| Humanoid (aquatic) | Humanoid (orc)       | Outsider (evil)      | Vermin            |

**Track**: A ranger gains [[rangoric-srd/feats/Track|Track]] as a bonus feat. He also adds half his ranger level (minimum 1) to [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks made to follow tracks. ^ranger-track

**Wild Empathy (Ex)**: A ranger can improve the attitude of an animal, as the druid’s [[rangoric-srd/classes/Druid#^druid-wild-empathy|wild empathy]] ability, adding his ranger level and his Charisma modifier to the check. ^ranger-wild-empathy

**Combat Style Feat (Ex)**: At 2nd level, a ranger must select a combat style to pursue: [[rangoric-srd/class-options/combat-styles/Archery Combat Style|archery]], [[rangoric-srd/class-options/combat-styles/Two-Weapon Combat Style|two-weapon]], [[rangoric-srd/class-options/combat-styles/Crossbow Combat Style|crossbow]], [[rangoric-srd/class-options/combat-styles/Mounted Combat Style|mounted combat]], [[rangoric-srd/class-options/combat-styles/Natural Weapon Combat Style|natural weapon]], [[rangoric-srd/class-options/combat-styles/Two-Handed Weapon Combat Style|two-handed weapon]], [[rangoric-srd/class-options/combat-styles/Weapon and Shield Combat Style|weapon and shield]], [[rangoric-srd/class-options/combat-styles/Thrown Weapon Combat Style|thrown weapon]], [[rangoric-srd/class-options/combat-styles/Deceptive Combat Style|deceptive]], [[rangoric-srd/class-options/combat-styles/Menacing Combat Style|menacing]], or [[rangoric-srd/class-options/combat-styles/Underhanded Combat Style|underhanded]] (see [[rangoric-srd/class-options/combat-styles/Combat Styles|Combat Styles]]). The ranger’s expertise manifests in the form of bonus feats at 2nd, 6th, 10th, 14th, and 18th level. He can choose feats from his selected combat style, even if he does not have the normal prerequisites. Each style adds more feats to its list at 6th and 10th level. ^ranger-combat-style

The benefits of the ranger’s chosen style feats apply only when he wears light, medium, or no armor. He loses all benefits of his combat style feats when wearing heavy armor. Once a ranger selects a combat style, it cannot be changed.

**Endurance**: A ranger gains [[rangoric-srd/feats/Endurance|Endurance]] as a bonus feat at 3rd level. ^ranger-endurance

**Favored Terrain (Ex)**: At 3rd level, a ranger may select a type of terrain from Table: Ranger Favored Terrains. The ranger gains a +2 bonus on initiative checks and [[rangoric-srd/skills/Society|Society]] (geography), [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks when he is in this terrain. A ranger traveling through his favored terrain normally leaves no trail and cannot be tracked (though he may leave a trail if he so chooses). ^ranger-favored-terrain

At 8th level and every five levels thereafter, the ranger may select an additional favored terrain. In addition, at each such interval, the skill bonus and initiative bonus in any one favored terrain (including the one just selected, if so desired), increases by +2.

If a specific terrain falls into more than one category of favored terrain, the ranger’s bonuses do not stack; he simply uses whichever bonus is higher.

**Table: Ranger Favored Terrains** ^table-ranger-favored-terrains

| Favored Terrain                              |
| -------------------------------------------- |
| Cold (ice, glaciers, snow, and tundra)       |
| Desert (sand and wastelands)                 |
| Forest (coniferous and deciduous)            |
| Jungle                                       |
| Mountain (including hills)                   |
| Plains                                       |
| Planes (pick one, other than Material Plane) |
| Swamp                                        |
| Underground (caves and dungeons)             |
| Urban (buildings, streets, and sewers)       |
| Water (above and below the surface)          |

**Hunter’s Bond (Ex)**: At 4th level, a ranger forms a bond with his hunting companions. This bond can take one of two forms. Once the form is chosen, it cannot be changed. The first is a bond to his companions. This bond allows him to spend a move action to grant half his favored enemy bonus against a single target of the appropriate type to all allies within 30 feet who can see or hear him. This bonus lasts for a number of rounds equal to the ranger’s Wisdom modifier (minimum 1). This bonus does not stack with any favored enemy bonuses possessed by his allies; they use whichever bonus is higher. ^ranger-hunters-bond

The second option is to form a close bond with an animal companion, selected from the following list: badger, camel, dire rat, dog, riding dog, eagle, hawk, horse (light or heavy), owl, pony, snake (Small or Medium viper), or wolf. If the campaign takes place wholly or partly in an aquatic environment, the following creatures may be added to the ranger’s list of options: crocodile, porpoise, Medium shark, and squid. This animal is a loyal companion that accompanies the ranger on his adventures as appropriate for its kind. A ranger’s animal companion shares his favored enemy and favored terrain bonuses. ^ranger-animal-companion

This ability functions like the [[rangoric-srd/classes/Druid|druid]] ability of the same name, except that the ranger’s effective druid level is equal to his ranger level – 3. A ranger may select from the [[rangoric-srd/class-options/animal-companions/Animal Companions#Alternative Animal Companions|alternative lists of animal companions]] just as a druid can, though again his effective druid level is his ranger level – 3. Like a druid, a ranger cannot select an alternative animal if the choice would reduce his effective druid level below 1st.

**Spells**: Beginning at 4th level, a ranger gains the ability to cast a small number of divine spells, which are drawn from the [[rangoric-srd/spells/Ranger Spell List|ranger spell list]]. A ranger must choose and prepare his spells in advance (see below).

To prepare or cast a spell, a ranger must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of a ranger’s spell is the spell level + the ranger’s Wisdom modifier.

Like other spellcasters, a ranger can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on Table: The Ranger. In addition, he receives bonus spells per day if he has a high Wisdom score. When Table: The Ranger indicates that the ranger gets 0 spells per day of a given spell level, he gains only the bonus spells he would be entitled to based on his Wisdom score for that spell level. The ranger does not have access to any domain spells or granted powers, as a cleric does.

A ranger prepares and casts spells the way a cleric does, though he cannot lose a prepared spell to cast a cure spell in its place. A ranger may prepare and cast any spell on the ranger spell list, provided that he can cast spells of that level, but he must choose which spells to prepare during his daily meditation.

Through 3rd level, a ranger has no caster level. At 4th level and higher, his caster level is equal to his ranger level – 3.

**Woodland Stride (Ex)**: Starting at 7th level, a ranger may move through any sort of undergrowth (such as natural thorns, briars, overgrown areas, and similar terrain) at his normal speed and without taking damage or suffering any other impairment. However, thorns, briars, and overgrown areas that are enchanted or magically manipulated to impede motion still affect him. ^ranger-woodland-stride

**Swift Tracker (Ex)**: Beginning at 8th level, a ranger can move at his normal speed while following tracks without taking the normal –5 penalty. He takes only a –10 penalty (instead of the normal –20) when moving at up to twice normal speed while tracking. ^ranger-swift-tracker

**Evasion (Ex)**: At 9th level, a ranger can avoid even magical and unusual attacks with great agility. If an attack against his Reflex Defense that normally deals half damage on a miss misses him, he instead takes no damage. Evasion can be used only if the ranger is wearing light armor, medium armor, or no armor. A [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] ranger does not gain the benefit of evasion. ^ranger-evasion

**Quarry (Ex)**: At 11th level, a ranger can, as a standard action, denote one target within his line of sight as his quarry. Whenever he is following the tracks of his quarry, a ranger can take 10 on his Fieldcraft checks while moving at normal speed, without penalty. In addition, he receives a +2 insight bonus on attack rolls made against his quarry, and all critical threats are automatically confirmed. A ranger can have no more than one quarry at a time and the creature’s type must correspond to one of his favored enemy types. He can dismiss this effect at any time as a free action, but he cannot select a new quarry for 24 hours. If the ranger sees proof that his quarry is dead, he can select a new quarry after waiting 1 hour. ^ranger-quarry

**Camouflage (Ex)**: A ranger of 12th level or higher can use the Stealth skill in any sort of natural terrain, and in any of his favored terrains, even if the terrain doesn’t grant cover or concealment. ^ranger-camouflage

**Improved Evasion (Ex)**: At 16th level, a ranger’s evasion improves. This ability works like evasion, except that while the ranger still takes no damage when an attack misses his Reflex Defense, he henceforth takes only half damage when it hits. A helpless ranger does not gain the benefit of improved evasion. ^ranger-improved-evasion

**Hide in Plain Sight (Ex)**: While in any sort of natural terrain, or in any of his favored terrains, a ranger of 17th level or higher can use the Stealth skill even while being observed. ^ranger-hide-in-plain-sight

**Improved Quarry (Ex)**: At 19th level, the ranger’s ability to hunt his quarry improves. He can now select a quarry as a free action, and can now take 20 while using Fieldcraft to track his quarry, while moving at normal speed without penalty. His insight bonus to attack his quarry increases to +4. If his quarry is killed or dismissed, he can select a new one after 10 minutes have passed. ^ranger-improved-quarry

**Master Hunter (Ex)**: A ranger of 20th level becomes a master hunter. He can always move at full speed while using Fieldcraft to follow tracks without penalty. He can, as a standard action, make a single attack against a favored enemy at his full attack bonus. If the attack hits, the target takes damage normally, and the ranger then attacks its Fortitude, his attack bonus 1/2 the ranger’s level + the ranger’s Wisdom modifier; on a hit it dies. A ranger can choose instead to deal an amount of nonlethal damage equal to the creature’s current hit points. A miss against its Fortitude negates this damage. A ranger can use this ability once per day against each favored enemy type he possesses, but not against the same creature more than once in a 24-hour period. ^ranger-master-hunter

**Archetypes**: A ranger can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The ranger’s archetypes, with what each replaces: ^ranger-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Ranger]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The ranger’s class bonuses, by ancestry: ^ranger-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Ranger]]

**Ranger Traps**: Some rangers set improvised traps, learned with the [[rangoric-srd/class-options/archetypes/ranger/Trapper (Archetype)|trapper]] archetype or a [[rangoric-srd/feats/Learn Ranger Trap|feat]]; the traps and how they’re set are in [[rangoric-srd/class-options/ranger-traps/Ranger Traps|Ranger Traps]]. ^ranger-traps

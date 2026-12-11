---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: poor
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-02
cards:
  - id: fighter-1
    name: "Fighter 1"
    tags: [class, class-level, level-slot]
    decks:
      - id: features
        name: "Class Features"
        cards: [fighter-hit-die, fighter-bab, fighter-fortitude-good, fighter-fortitude, fighter-reflex, fighter-will, fighter-class-skill-athletics, skill-points-2]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
  - id: fighter-hit-die
    name: "Fighter Hit Die (d10)"
    on: Hit Points
    type: hit-dice
    magnitude: 10
  - id: fighter-bab
    name: "Fighter Base Attack (full)"
    on: Base Attack
    type: quarters
    magnitude: 4
  - id: fighter-fortitude-good
    name: "Fighter Good Fortitude"
    on: Fortitude
    type: good-save
    magnitude: 2
  - id: fighter-fortitude
    name: "Fighter Fortitude (good)"
    on: Fortitude Fraction
    type: sixths
    magnitude: 3
  - id: fighter-reflex
    name: "Fighter Reflex (poor)"
    on: Reflex Fraction
    type: sixths
    magnitude: 2
  - id: fighter-will
    name: "Fighter Will (poor)"
    on: Will Fraction
    type: sixths
    magnitude: 2
  - id: fighter-class-skill-athletics
    name: "Fighter Class Skill: Athletics"
    on: Athletics Class Skill
    type: base
    magnitude: 1
---

## Character Classes

### Fighter

Some take up arms for glory, wealth, or revenge. Others do battle to prove themselves, to protect others, or because they know nothing else. Still others learn the ways of weaponcraft to hone their bodies in battle and prove their mettle in the forge of war. Lords of the battlefield, fighters are a disparate lot, training with many weapons or just one, perfecting the uses of armor, learning the fighting techniques of exotic masters, and studying the art of combat, all to shape themselves into living weapons. Far more than mere thugs, these skilled warriors reveal the true deadliness of their weapons, turning hunks of metal into arms capable of taming kingdoms, slaughtering monsters, and rousing the hearts of armies. Soldiers, knights, hunters, and artists of war, fighters are unparalleled champions, and woe to those who dare stand against them.

**Role**: Fighters excel at combat—defeating their enemies, controlling the flow of battle, and surviving such sorties themselves. While their specific weapons and methods grant them a wide variety of tactics, few can match fighters for sheer battle prowess.

**Alignment**: Any.

**Hit Die**: d10.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude, poor Reflex and Will.

###### Class Skills

The fighter’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Skill Points at Each Level**: 2 + Int modifier.

**Table: The Fighter** ^table-the-fighter

| Level | Special                    |
| ----- | -------------------------- |
| 1st   | Bonus feat                 |
| 2nd   | Bonus feat, bravery +1     |
| 3rd   | Armor training 1           |
| 4th   | Bonus feat                 |
| 5th   | Weapon training 1          |
| 6th   | Bonus feat, bravery +2     |
| 7th   | Armor training 2           |
| 8th   | Bonus feat                 |
| 9th   | Weapon training 2          |
| 10th  | Bonus feat, bravery +3     |
| 11th  | Armor training 3           |
| 12th  | Bonus feat                 |
| 13th  | Weapon training 3          |
| 14th  | Bonus feat, bravery +4     |
| 15th  | Armor training 4           |
| 16th  | Bonus feat                 |
| 17th  | Weapon training 4          |
| 18th  | Bonus feat, bravery +5     |
| 19th  | Armor mastery              |
| 20th  | Bonus feat, weapon mastery |

###### Class Features

All of the following are class features of the fighter.

**Weapon and Armor Proficiency**: A fighter is proficient with all simple and martial weapons and with all armor (heavy, medium, and light) and shields (including tower shields). ^fighter-weapon-and-armor-proficiency

**Bonus Feats**: At 1st level, a fighter gets a bonus combat-oriented feat in addition to the feat that any 1st-level character gets and the bonus feat granted to a human character. The fighter gains an additional bonus feat at 2nd level and every two fighter levels thereafter (4th, 6th, 8th, 10th, 12th, 14th, 16th, 18th, and 20th). These bonus feats must be [[rangoric-srd/feats/Feats Overview#Fighter Bonus Feats|fighter bonus feats]] (the tag _fighter-bonus_). A fighter must still meet all prerequisites for a bonus feat, including ability score and base attack bonus minimums. ^fighter-bonus-feats

These bonus feats are in addition to the feat that a character of any class gets from advancing levels. A fighter is not limited to the [[rangoric-srd/feats/Feats Fighter Bonus|list of fighter bonus feats]] when choosing these feats.

Upon reaching 4th level, and every four levels thereafter (8th, 12th, and so on), a fighter can choose to learn a new bonus feat in place of a bonus feat he has already learned. In effect, the fighter loses the bonus feat in exchange for the new one. The old feat cannot be one that was used as a prerequisite for another feat, prestige class, or other ability. A fighter can only change one feat at any given level and must choose whether or not to swap the feat at the time he gains a new bonus feat for the level.

**Bravery (Ex)**: Starting at 2nd level, a fighter gains a +1 bonus on Will Defense against fear. This bonus increases by +1 for every four levels beyond 2nd. ^fighter-bravery

**Armor Training (Ex)**: Starting at 3rd level, a fighter learns to be more maneuverable while wearing armor. Whenever he is wearing armor, he reduces the armor check penalty by 1 (to a minimum of 0) and increases the maximum Dexterity bonus allowed by his armor by 1. Every four levels thereafter (7th, 11th, and 15th), these bonuses increase by +1 each time, to a maximum –4 reduction of the armor check penalty and a +4 increase of the maximum Dexterity bonus allowed.

In addition, a fighter can also move at his normal speed while wearing medium armor. At 7th level, a fighter can move at his normal speed while wearing heavy armor. ^fighter-armor-training

Beginning at 7th level, a fighter can choose an [[rangoric-srd/class-options/advanced-armor-training/Advanced Armor Training|advanced armor training]] option instead of increasing the benefits of his armor training.

**Weapon Training (Ex)**: Starting at 5th level, a fighter can select one group of weapons from the [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|weapon groups]]. Whenever he attacks with a weapon from this group, he gains a +1 bonus on attack and damage rolls.

Every four levels thereafter (9th, 13th, and 17th), a fighter becomes further trained in another group of weapons. He gains a +1 bonus on attack and damage rolls when using a weapon from this group. In addition, the bonuses granted by previous weapon groups increase by +1 each. For example, when a fighter reaches 9th level, he receives a +1 bonus on attack and damage rolls with one weapon group and a +2 bonus on attack and damage rolls with the weapon group selected at 5th level. Bonuses granted from overlapping groups do not stack. Take the highest bonus granted for a weapon if it resides in two or more groups.

A fighter also adds this bonus to any [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]] checks made with weapons from this group. This bonus also applies to the fighter's Combat Maneuver Defense when defending against disarm and sunder attempts made against weapons from this group. ^fighter-weapon-training

Beginning at 9th level, a fighter can choose an [[rangoric-srd/class-options/advanced-weapon-training/Advanced Weapon Training|advanced weapon training]] option instead of a new weapon group.

**Armor Mastery (Ex)**: At 19th level, a fighter gains DR 5/— whenever he is wearing armor or using a shield. It is not an [[rangoric-srd/feats/Feats Overview#^armor-mastery-feats|armor mastery feat]]. ^fighter-armor-mastery

**Weapon Mastery (Ex)**: At 20th level, a fighter chooses one weapon, such as the longsword, greataxe, or longbow. Any attacks made with that weapon automatically confirm all critical threats and have their damage multiplier increased by 1 (×2 becomes ×3, for example). In addition, he cannot be disarmed while wielding a weapon of this type. It is not a [[rangoric-srd/feats/Feats Overview#^weapon-mastery-feats|weapon mastery feat]]. ^fighter-weapon-mastery

**Archetypes**: A fighter can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The fighter’s archetypes, with what each replaces: ^fighter-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Fighter]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The fighter’s class bonuses, by ancestry: ^fighter-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Fighter]]

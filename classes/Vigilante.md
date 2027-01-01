---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: good
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-10
decks:
  - id: vigilante-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-good, skill-points-6, vigilante-level-point, vigilante-avenger-base-attack]
  - id: vigilante-specialization
    name: "Vigilante Specialization"
    capacity:
      - tag: vigilante-specialization
        value: 1
  - id: vigilante-social-talent-1
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/3
        value: 0
      - tag: social-talent-level/5
        value: 0
      - tag: social-talent-level/7
        value: 0
      - tag: social-talent-level/9
        value: 0
      - tag: social-talent-level/11
        value: 0
      - tag: social-talent-level/13
        value: 0
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-3
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/5
        value: 0
      - tag: social-talent-level/7
        value: 0
      - tag: social-talent-level/9
        value: 0
      - tag: social-talent-level/11
        value: 0
      - tag: social-talent-level/13
        value: 0
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-5
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/7
        value: 0
      - tag: social-talent-level/9
        value: 0
      - tag: social-talent-level/11
        value: 0
      - tag: social-talent-level/13
        value: 0
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-7
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/9
        value: 0
      - tag: social-talent-level/11
        value: 0
      - tag: social-talent-level/13
        value: 0
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-9
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/11
        value: 0
      - tag: social-talent-level/13
        value: 0
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-11
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/13
        value: 0
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-13
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
      - tag: social-talent-level/17
        value: 0
  - id: vigilante-social-talent-17
    name: "Social Talent"
    capacity:
      - tag: option-type/social-talent
        value: 1
  - id: vigilante-talent-2
    name: "Vigilante Talent"
    capacity:
      - tag: option-type/vigilante-talent
        value: 1
      - tag: vigilante-talent-level/4
        value: 0
      - tag: vigilante-talent-level/6
        value: 0
      - tag: vigilante-talent-level/8
        value: 0
      - tag: vigilante-talent-level/10
        value: 0
      - tag: vigilante-talent-level/12
        value: 0
  - id: vigilante-talent-4
    name: "Vigilante Talent"
    capacity:
      - tag: option-type/vigilante-talent
        value: 1
      - tag: vigilante-talent-level/6
        value: 0
      - tag: vigilante-talent-level/8
        value: 0
      - tag: vigilante-talent-level/10
        value: 0
      - tag: vigilante-talent-level/12
        value: 0
  - id: vigilante-talent-6
    name: "Vigilante Talent"
    capacity:
      - tag: option-type/vigilante-talent
        value: 1
      - tag: vigilante-talent-level/8
        value: 0
      - tag: vigilante-talent-level/10
        value: 0
      - tag: vigilante-talent-level/12
        value: 0
  - id: vigilante-talent-8
    name: "Vigilante Talent"
    capacity:
      - tag: option-type/vigilante-talent
        value: 1
      - tag: vigilante-talent-level/10
        value: 0
      - tag: vigilante-talent-level/12
        value: 0
  - id: vigilante-talent-10
    name: "Vigilante Talent"
    capacity:
      - tag: option-type/vigilante-talent
        value: 1
      - tag: vigilante-talent-level/12
        value: 0
  - id: vigilante-talent-12
    name: "Vigilante Talent"
    capacity:
      - tag: option-type/vigilante-talent
        value: 1
cards:
  - id: vigilante-level-0
    name: "Vigilante"
    tags: [class-level, class-level/vigilante, level-slot, abstract, unique]
    decks: [vigilante-features]
  - id: vigilante-level-1
    base: vigilante-level-0
    name: "Vigilante 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 0
        as-of: levels
    decks:
      - id: vigilante-features
        cards: [reflex-good-bonus, will-good-bonus, vigilante-dual-identity, vigilante-seamless-guise, vigilante-hidden-strike-die]
      - id: vigilante-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-dungeoneering, class-skill-emulation, class-skill-engineering, class-skill-escape-artist, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - vigilante-specialization
      - vigilante-social-talent-1
  - id: vigilante-level-2
    base: vigilante-level-0
    name: "Vigilante 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 1
        as-of: levels
    decks:
      - vigilante-talent-2
  - id: vigilante-level-3
    base: vigilante-level-0
    name: "Vigilante 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 2
        as-of: levels
    decks:
      - vigilante-social-talent-3
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die, vigilante-unshakable]
  - id: vigilante-level-4
    base: vigilante-level-0
    name: "Vigilante 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 3
        as-of: levels
    decks:
      - vigilante-talent-4
  - id: vigilante-level-5
    base: vigilante-level-0
    name: "Vigilante 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 4
        as-of: levels
    decks:
      - vigilante-social-talent-5
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die, vigilante-startling-appearance]
  - id: vigilante-level-6
    base: vigilante-level-0
    name: "Vigilante 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 5
        as-of: levels
    decks:
      - vigilante-talent-6
  - id: vigilante-level-7
    base: vigilante-level-0
    name: "Vigilante 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 6
        as-of: levels
    decks:
      - vigilante-social-talent-7
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die]
  - id: vigilante-level-8
    base: vigilante-level-0
    name: "Vigilante 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 7
        as-of: levels
    decks:
      - vigilante-talent-8
  - id: vigilante-level-9
    base: vigilante-level-0
    name: "Vigilante 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 8
        as-of: levels
    decks:
      - vigilante-social-talent-9
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die]
  - id: vigilante-level-10
    base: vigilante-level-0
    name: "Vigilante 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 9
        as-of: levels
    decks:
      - vigilante-talent-10
  - id: vigilante-level-11
    base: vigilante-level-0
    name: "Vigilante 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 10
        as-of: levels
    decks:
      - vigilante-social-talent-11
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die, vigilante-frightening-appearance]
  - id: vigilante-level-12
    base: vigilante-level-0
    name: "Vigilante 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 11
        as-of: levels
    decks:
      - vigilante-talent-12
  - id: vigilante-level-13
    base: vigilante-level-0
    name: "Vigilante 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 12
        as-of: levels
    decks:
      - vigilante-social-talent-13
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die]
  - id: vigilante-level-14
    base: vigilante-level-0
    name: "Vigilante 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 13
        as-of: levels
    decks:
      - vigilante-talent-12
  - id: vigilante-level-15
    base: vigilante-level-0
    name: "Vigilante 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 14
        as-of: levels
    decks:
      - vigilante-social-talent-13
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die]
  - id: vigilante-level-16
    base: vigilante-level-0
    name: "Vigilante 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 15
        as-of: levels
    decks:
      - vigilante-talent-12
  - id: vigilante-level-17
    base: vigilante-level-0
    name: "Vigilante 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 16
        as-of: levels
    decks:
      - vigilante-social-talent-17
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die, vigilante-stunning-appearance]
  - id: vigilante-level-18
    base: vigilante-level-0
    name: "Vigilante 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 17
        as-of: levels
    decks:
      - vigilante-talent-12
  - id: vigilante-level-19
    base: vigilante-level-0
    name: "Vigilante 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 18
        as-of: levels
    decks:
      - vigilante-social-talent-17
      - id: vigilante-features
        cards: [vigilante-hidden-strike-die]
  - id: vigilante-level-20
    base: vigilante-level-0
    name: "Vigilante 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/vigilante
        maximum: 19
        as-of: levels
    decks:
      - vigilante-talent-12
      - id: vigilante-features
        cards: [vigilante-vengeance-strike]
  - id: vigilante-level-point
    name: "Vigilante Level +1"
    on: Vigilante Level
    type: levels
    magnitude: 1
  - id: query-vigilante-level
    name: "Vigilante Level"
    tags: [query]
    steps:
      - add-value: Vigilante Level
        sum-of: [levels]
  - id: query-not-stalker # 1 unless the character is a stalker
    name: "Not a Stalker"
    tags: [query]
    steps:
      - count-cards-by-tags: vigilante-specialization/stalker
      - multiply: -1
      - add: 1
      - at-least: 0
  - id: vigilante-avenger-base-attack
    name: "Base Attack (avenger)"
    on: Base Attack
    type: quarters
    magnitude: 1
    conditional-when-tags: vigilante-specialization/avenger
  - id: vigilante-hidden-strike-die
    name: "Hidden Strike +1d8"
    on: Sneak Attack Dice
    type: levels
    magnitude: 1
    conditional-when-tags: vigilante-specialization/stalker
  - id: vigilante-avenger
    name: "Avenger"
    tags: [vigilante-specialization, vigilante-specialization/avenger]
  - id: vigilante-stalker
    name: "Stalker"
    tags: [vigilante-specialization, vigilante-specialization/stalker]
  - id: vigilante-dual-identity
    name: "Dual Identity"
  - id: vigilante-seamless-guise
    name: "Seamless Guise"
  - id: vigilante-unshakable
    name: "Unshakable"
    effects:
      - on: DC to Intimidate
        type: untyped
        magnitude: 3
        conditional-when-query: query-vigilante-level
        conditional-minimum: 3
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 4
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 5
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 6
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 7
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 8
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 9
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 10
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 11
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 12
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 13
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 14
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 15
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 16
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 17
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 18
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 19
      - on: DC to Intimidate
        type: untyped
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 20
  - id: vigilante-startling-appearance
    name: "Startling Appearance"
  - id: vigilante-frightening-appearance
    name: "Frightening Appearance"
  - id: vigilante-stunning-appearance
    name: "Stunning Appearance"
  - id: vigilante-vengeance-strike
    name: "Vengeance Strike"
---

## Character Classes

### Vigilante

Being a renowned hero can be dangerous to your health and prosperity. Fighting against corruption and the evil that lurks within society makes you a target and, even worse, puts your friends and family in danger. For those who must maintain a social persona, being a part of the greater community while secretly fighting against powerful forces within it requires leading a double life.

By day, the vigilante maneuvers through society, dealing with other nobles or influential individuals. By night, he dons a disguise and an utterly different set of goals, taking the fight to his foes and solving problems with a blade when words will not suffice.

Game Masters should consider carefully whether or not a vigilante will make for a good fit with their campaign. The class is one that requires a degree of social aptitude and roleplaying to make full use of its potential.

Campaigns that focus more on wilderness exploration, travel, or dungeon delving and that are lighter on politics, negotiation, and manipulation might require a vigilante player to put in additional effort to make full use of his class features. Alternatively, a vigilante is uniquely suited to make for a powerful villain, hidden by day behind a mask of civility and a terror at night, free to commit terrible acts without risking discovery.

For players, the vigilante offers a unique opportunity to take on the role of a character with a hidden side, and whose life is committed to a secret agenda that he must struggle to advance in a complex world. Not every problem can be solved with a dagger in the dark, and even the most stubborn foe might become an ally with the proper bribe. For the vigilante, these tasks are both within reach as long as you learn to properly use your dual nature and hidden skills to your fullest advantage.

Life can be unfair. Think of the starving peasants forced to toil for the local baron or the common laborers tasked with building the king’s newest palace for a mere handful of copper pieces each week. There are those who see these injustices and do nothing. There are those who are willing to reap the rewards obtained through the suffering of others.

Then there are those who see inequality and find themselves driven to take action, outside the law if necessary. These vigilantes operate in plain sight, hiding behind respectable personas by day, but donning alternate guises by night to right the wrongs they see all around them.

Not all vigilantes are out to make the world a better place. Some criminals hide behind the pretense of being ordinary folk, only to become terrors in the shadows, stealing and killing to fulfill some dark agenda. In either case, the vigilante is a character of two natures—the face that everyone knows and the mask that inspires fear.

**Role**: A vigilante can take on many tasks within a group. Most are skilled at negotiating delicate social situations and courtly intrigue, but they can also serve as stealthy spies or even brutish warriors in dangerous environments.

**Alignment**: Any.

**Hit Die**: d8.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Medium (3/4 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Reflex and Will, poor Fortitude.

###### Class Skills

The vigilante’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Skill Points at Each Level**: 6 + Int modifier.

**Table: The Vigilante** ^table-the-vigilante

| Level | Hidden Strike (Stalker) | Special                                                                |
| ----- | ----------------------- | ---------------------------------------------------------------------- |
| 1st   | 1d8                     | Dual identity, seamless guise, social talent, vigilante specialization |
| 2nd   | 1d8                     | Vigilante talent                                                       |
| 3rd   | 2d8                     | Social talent, unshakable                                              |
| 4th   | 2d8                     | Vigilante talent                                                       |
| 5th   | 3d8                     | Social talent, startling appearance                                    |
| 6th   | 3d8                     | Vigilante talent                                                       |
| 7th   | 4d8                     | Social talent                                                          |
| 8th   | 4d8                     | Vigilante talent                                                       |
| 9th   | 5d8                     | Social talent                                                          |
| 10th  | 5d8                     | Vigilante talent                                                       |
| 11th  | 6d8                     | Social talent, frightening appearance                                  |
| 12th  | 6d8                     | Vigilante talent                                                       |
| 13th  | 7d8                     | Social talent                                                          |
| 14th  | 7d8                     | Vigilante talent                                                       |
| 15th  | 8d8                     | Social talent                                                          |
| 16th  | 8d8                     | Vigilante talent                                                       |
| 17th  | 9d8                     | Social talent, stunning appearance                                     |
| 18th  | 9d8                     | Vigilante talent                                                       |
| 19th  | 10d8                    | Social talent                                                          |
| 20th  | 10d8                    | Vigilante talent, vengeance strike                                     |

An avenger uses his vigilante level as his base attack bonus instead (see [[rangoric-srd/classes/Vigilante#^vigilante-specialization|vigilante specialization]]).

###### Class Features

All of the following are class features of the vigilante.

**Weapon and Armor Proficiency**: A vigilante is proficient with all simple and martial weapons, and with light armor, medium armor, and shields (except tower shields). ^vigilante-proficiency

**Dual Identity (Ex)**: A vigilante hides his true identity, allowing him to move about social circles and nobility without carrying the stigma of his ruthless actions. In effect, the vigilante has two identities: one is a polite member of society while the other is a skilled and cunning warrior. To keep up this charade, the vigilante usually has two names: his true name, used in polite company, and his vigilante name, used to strike fear in the hearts of those who oppose him. [[rangoric-srd/skills/Knowledge|Knowledge]] checks about one do not reveal information about the other, unless the vigilante’s true identity is revealed to the world at large. ^vigilante-dual-identity

The vigilante can start each day in either of his identities, referred to simply as social or vigilante. Changing from one identity to another takes 1 minute and must be done out of sight from other creatures to preserve the vigilante’s secret. Changing identities is more than just changing outfits and clothing (although that is certainly a part of it); the process often also involves applying make-up, altering his hair, and adjusting other personal effects. Furthermore, the change is as much a state of mind as of body, so items such as a [[rangoric-srd/magic-items/wondrous-items/Hat of Disguise|hat of disguise]] and similar spells and effects that change the user’s appearance do not reduce the time required to change identities. Most [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talents]] require the vigilante to be in his social identity, but a vigilante who uses [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talents]] in his social identity risks exposing his secret.

Despite being a single person, a vigilante’s dual nature allows him to have two alignments, one for each of his identities. When in an identity, he is treated as having that identity’s alignment for all spells, magic items, and abilities that rely on alignment. For the purpose of meeting a qualification for a feat, class, or any ability, he is only eligible if both of his alignments meet the requirements. A vigilante’s two alignments cannot be more than one step from each other on a single alignment axis. For example, a vigilante with a lawful neutral social identity could have a vigilante identity that is lawful good, lawful neutral, lawful evil, neutral, neutral good, or neutral evil. If a vigilante is the target of an effect that would change his alignment, it changes both of his alignments to the new alignment.

Any attempts to scry or otherwise locate the vigilante work only if the vigilante is currently in the identity the creature is attempting to locate (or if the creature knows that the two identities are the same individual). Otherwise, the spell or effect has no effect, revealing nothing but darkness, as if the target were invalid or did not exist.

**Seamless Guise (Ex)**: A vigilante knows how to behave in a way that appears perfectly proper and normal for his current identity. Should anyone suspect him of being anything other than what he appears to be while either in his social or vigilante identity, he can attempt an [[rangoric-srd/skills/Imitation|Imitation]] check with a +20 circumstance bonus to appear as his current identity, and not as his other identity. ^vigilante-seamless-guise

**Social Talent**: Starting at 1st level, and every 2 levels thereafter, a vigilante gains a social talent. Unless otherwise noted, a talent can be selected only once. Some talents require the vigilante to meet other prerequisites before they can be chosen, such as having another social talent or attaining a minimum vigilante level. Once a talent has been chosen, it cannot be changed. ^vigilante-social-talent

The social talents are below; each has its own note in [[rangoric-srd/class-options/social-talents/Social Talents|Social Talents]].

![[rangoric-srd/class-options/social-talents/Any Guise (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Beast Speech (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Case the Joint (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Celebrity Discount (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Celebrity Perks (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Double Time (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Everyman (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Feign Innocence (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Gossip Collector (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Great Renown (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Immediate Change (Social Talent)]]

![[rangoric-srd/class-options/social-talents/In Vogue (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Incredible Renown (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Instant Recognition (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Loyal Aid (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Many Guises (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Mockingbird (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Quick Change (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Renown (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Safe House (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Social Grace (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Songbird (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Subjective Truth (Social Talent)]]

![[rangoric-srd/class-options/social-talents/Triumphant Return (Social Talent)]]

**Vigilante Specialization (Ex)**: At 1st level, a vigilante must choose to be either an avenger or a stalker. ^vigilante-specialization

An **avenger** gains a base attack bonus equal to his vigilante level instead of the medium base attack bonus in his Base Attack Bonus line. He adds this value to any other base attack bonus gained from other classes or ancestry Hit Dice as normal.

A **stalker** gains an ability called **hidden strike**, which allows him to deal an extra 1d8 points of precision damage on melee attacks (or ranged attacks from within 30 feet) against foes who are unaware of his presence, who consider him an ally, or who are made [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] by [[rangoric-srd/classes/Vigilante#^vigilante-startling-appearance|startling appearance]]. This extra damage increases by 1d8 at 3rd level and every 2 vigilante levels thereafter. A stalker vigilante can also deal hidden strike damage to a target that he is flanking or that is denied its Dexterity bonus to AC, but in these cases, the damage dice are reduced to d4s. A stalker can deal hidden strike damage against targets with concealment (but not total concealment).

Hidden strike counts as sneak attack for anything that requires or changes sneak attack. It meets a sneak attack requirement with the same number of dice (hidden strike +2d8 meets sneak attack +2d6), and anything that lets you deal sneak attack damage, adds to it or prevents it works the same way with hidden strike damage. Sneak attack from another class adds its dice to hidden strike as d8s, and they work as hidden strike's dice do.

Once this choice is made, it can’t be changed. While many vigilante talents are usable by both specializations, some are unique to each specialization. A stalker vigilante can apply only one talent marked with an asterisk (\*) to a given hidden strike, and only when that hidden strike is dealt against a foe that is unaware of the stalker vigilante’s presence (or who considers him an ally), unless otherwise noted.

**Vigilante Talent**: Starting at 2nd level and every 2 levels thereafter, a vigilante gains a vigilante talent. Unless otherwise noted, a talent can be selected only once. Some talents require the vigilante to meet prerequisites before they can be chosen, such as possessing another vigilante talent, possessing a particular specialization, or attaining a minimum level. Once a talent has been selected, it can’t be changed. ^vigilante-vigilante-talent

If the vigilante uses any of these talents while in his social identity, he must succeed at an [[rangoric-srd/skills/Imitation|Imitation]] check against the [[rangoric-srd/skills/Perception|Perception]] checks of all onlookers (without the +20 circumstance bonus from [[rangoric-srd/classes/Vigilante#^vigilante-seamless-guise|seamless guise]]) or the onlookers will realize that he is more than his social identity appears to be and perhaps discover the social and vigilante identities are one and the same. If a talent attacks a defense, its attack bonus is 1/2 the vigilante’s level + the vigilante’s Charisma modifier, unless stated otherwise.

The vigilante talents are below; each has its own note in [[rangoric-srd/class-options/vigilante-talents/Vigilante Talents|Vigilante Talents]].

![[rangoric-srd/class-options/vigilante-talents/Another Day (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Armor Skin (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Blind Spot (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Chase Master (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Close the Gap (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Combat Skill (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Cunning Feint (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Environmental Weapon (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Evasive (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Expose Weaknesses (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Favored Maneuver (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Fist of the Avenger (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Foe Collision (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Heavy Training (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Hide in Plain Sight (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Inspired Vigilante (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Leave an Opening (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Lethal Grace (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Living Shield (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Mad Rush (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Mighty Ambush (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Morphic Weaponry (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Nothing Can Stop Me (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Perfect Fall (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Perfect Vulnerability (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Pull into the Shadows (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Returning Weapon (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Rogue Talent (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Rooftop Infiltrator (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Shadow's Sight (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Shadow's Speed (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Shield of Blades (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Shield of Fury (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Signature Weapon (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Silent Dispatch (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Sniper (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Stalker Sense (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Strike the Unseen (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Sucker Punch (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Sure-Footed (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Surprise Strike (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Throat Jab (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Twisting Fear (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Unexpected Strike (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Unkillable (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Up Close and Personal (Vigilante Talent)]]

![[rangoric-srd/class-options/vigilante-talents/Vital Punishment (Vigilante Talent)]]

**Unshakable (Ex)**: Starting at 3rd level, a vigilante adds his class level to the DC of any attempts to [[rangoric-srd/skills/Intimidation|intimidate]] him. ^vigilante-unshakable

**Startling Appearance (Ex)**: At 5th level, a vigilante learns to use the element of surprise to his advantage, startling foes that are unaware of his presence. Whenever a vigilante with this ability attempts an attack against a foe that is completely unaware of the vigilante’s presence (usually due to [[rangoric-srd/skills/Stealth|Stealth]] or [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisibility]]), the foe is treated as [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] for the rest of the vigilante’s turn ([[rangoric-srd/classes/Rogue#^rogue-uncanny-dodge|uncanny dodge]] or a similar ability prevents this effect unless the vigilante is at least 4 levels higher than the foe with uncanny dodge). The foe also takes a –4 penalty on attacks made against the vigilante until the start of the vigilante’s next turn. ^vigilante-startling-appearance

**Frightening Appearance (Ex)**: At 11th level, whenever a vigilante with this ability makes an attack against a foe that is unaware of the vigilante’s presence (see [[rangoric-srd/classes/Vigilante#^vigilante-startling-appearance|startling appearance]] above), the vigilante can, as a free action, attempt an [[rangoric-srd/skills/Intimidation|Intimidation]] check to demoralize the target of his attack and any enemies within 10 feet who can see the attack. This check is attempted before the attack roll against the foe is made and resolved. The vigilante rolls only one Intimidation check and applies the result to all the targets. If the check succeeds against the target of the vigilante’s attack, that foe is also [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] for 1 round, in addition to being [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] as normal, if the vigilante’s appearance also hits the foe’s Will, its attack bonus 1/2 the vigilante’s class level + his Charisma modifier. ^vigilante-frightening-appearance

Once a creature has been the target of this ability (either as the target of the attack or as a nearby creature, regardless of whether or not it was successful), it is immune to that vigilante’s frightening appearance for 24 hours. This effect is in addition to the bonuses gained from the startling appearance ability. This is a mind-affecting fear effect.

**Stunning Appearance (Ex)**: At 17th level, a vigilante can leave his foes unable to respond when he appears. Whenever a vigilante with this ability makes a successful attack against a foe that is unaware of the vigilante’s presence (see startling appearance), the vigilante’s appearance attacks the foe’s Will, its attack bonus 1/2 the vigilante’s class level + his Charisma modifier, and on a hit the foe is [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]] until the end of the vigilante’s next turn. If the creature has more HD than the vigilante’s class level, it receives a +4 circumstance bonus on its Will Defense against this attack. This ability is in addition to the effects of startling appearance and frightening appearance. Once a creature has been the target of this ability (whether the attack hits or misses), it is immune to that vigilante’s stunning appearance for 24 hours. This is a mind-affecting fear effect. ^vigilante-stunning-appearance

**Vengeance Strike (Ex)**: At 20th level, a vigilante can study a target to strike more viciously. He can spend up to 5 standard actions, which all must be in consecutive rounds. On the following round, he can make a vengeance strike against the studied creature. The target must remain unaware of the vigilante’s presence (or not see him as a threat) until the attack. For each round spent studying the target, the vigilante grants himself one of the following benefits on his vengeance strike: gain a +4 circumstance bonus on the attack roll, deal an additional 3d6 points of precision damage if he hits, or treat the attack roll as if it were 2 higher for the purposes of determining whether the attack hit or threatens a critical hit (to maximum effective roll of 20). Each round of study can be spent in a different way or the same way (they stack with each other), but each round of study must be allocated before the attack roll is made. If the vigilante is an avenger, he automatically confirms any critical hits threatened by his vengeance strike. If the vigilante is a stalker and would normally be able to add a special effect from a vigilante talent with an asterisk (\*) to this attack, he can instead add two special effects to his vengeance strike. ^vigilante-vengeance-strike

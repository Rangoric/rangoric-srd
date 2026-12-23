---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d12"
bab: full
fort: good
ref: poor
will: good
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/monsters/half-dragons/Half-Dragon|half-dragons]]"
status: draft
pi-review: 2026-11-09
decks:
  - id: half-dragon-paragon-features
    name: "Class Features"
    cards: [hit-die-d12, bab-full, fortitude-good, reflex-poor, will-good, skill-points-4]
cards:
  - id: half-dragon-paragon-level-0 # only a character with the half-dragon template (its card in the Templates deck)
    name: "Half-Dragon Paragon"
    tags: [class-level, class-level/half-dragon-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-dragon
        minimum: 1
    decks: [half-dragon-paragon-features]
  - id: half-dragon-paragon-level-1
    base: half-dragon-paragon-level-0
    name: "Half-Dragon Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-dragon-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: half-dragon-paragon-features
        cards: [fortitude-good-bonus, will-good-bonus, half-dragon-paragon-sorcerous-blood]
      - id: half-dragon-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-intimidation, class-skill-investigation, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, half-dragon-paragon-variety-class-skills]
  - id: half-dragon-paragon-level-2
    base: half-dragon-paragon-level-0
    name: "Half-Dragon Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-dragon-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/half-dragon-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: half-dragon-paragon-features
        cards: [half-dragon-paragon-natural-armor-increase]
  - id: half-dragon-paragon-level-3
    base: half-dragon-paragon-level-0
    name: "Half-Dragon Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-dragon-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/half-dragon-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: half-dragon-paragon-features
        cards: [half-dragon-paragon-breath-weapon]
  - id: half-dragon-paragon-variety-class-skills # the class skills of the half-dragon template's dragon variety
    name: "Class Skills by Dragon Variety"
    effects:
      - on: Stealth Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-black
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-black
      - on: Deception Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-blue
      - on: Stealth Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-blue
      - on: Psionics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-blue
      - on: Deception Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-brass
      - on: Persuasion Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-brass
      - on: Fieldcraft Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-brass
      - on: Imitation Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-bronze
      - on: Fieldcraft Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-bronze
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-bronze
      - on: Deception Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-copper
      - on: Stealth Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-copper
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-copper
      - on: Imitation Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-gold
      - on: Fieldcraft Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-gold
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-gold
      - on: Deception Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-green
      - on: Stealth Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-green
      - on: Deception Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-red
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-red
      - on: Deception Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-silver
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-silver
      - on: Stealth Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-white
      - on: Athletics Class Skill
        type: base
        magnitude: 1
        conditional-when-card: half-dragon-variety-white
  - id: half-dragon-paragon-sorcerous-blood # each half-dragon paragon level adds 1 to the sorcerer caster level, only while she casts as a sorcerer
    name: "Sorcerous Blood"
    effects:
      - on: Sorcerer Caster Level
        type: levels
        magnitude: 1
        conditional-when-tags: spellcasting/sorcerer
      - on: Sorcerer Caster Level
        type: levels
        magnitude: 1
        conditional-when-tags: spellcasting/sorcerer
        conditional-when-card: half-dragon-paragon-level-2
      - on: Sorcerer Caster Level
        type: levels
        magnitude: 1
        conditional-when-tags: spellcasting/sorcerer
        conditional-when-card: half-dragon-paragon-level-3
  - id: half-dragon-paragon-natural-armor-increase # the template's natural armor, 4 or each ancestry form + 4, improved by 1 (only the best natural armor counts)
    name: "Natural Armor Increase (+1)"
    effects:
      - on: AC
        type: natural-armor
        magnitude: 5
        conditional-when-card: half-dragon-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 7 # Ogre 1: +2
        conditional-when-card: ogre-level-1
      - on: AC
        type: natural-armor
        magnitude: 8 # Ogre 2: +3
        conditional-when-card: ogre-level-2
      - on: AC
        type: natural-armor
        magnitude: 9 # Ogre 3: +4
        conditional-when-card: ogre-level-3
      - on: AC
        type: natural-armor
        magnitude: 10 # Ogre 4: +5
        conditional-when-card: ogre-level-4
      - on: AC
        type: natural-armor
        magnitude: 6 # Lizardfolk: +1
        conditional-when-card: lizardfolk-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 7 # Knük: +2
        conditional-when-card: knuk-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 7 # Merfolk: +2
        conditional-when-card: merfolk-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Kobold: +1
        conditional-when-card: kobold-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Changeling: +1
        conditional-when-card: changeling-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Gnoll: +1
        conditional-when-card: gnoll-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Valco: +1
        conditional-when-card: valco-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Vogel: +1
        conditional-when-card: vogel-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Deep One Hybrid: +1
        conditional-when-card: deep-one-hybrid-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 8 # Faerie: +3
        conditional-when-card: faerie-body-snake-like
      - on: AC
        type: natural-armor
        magnitude: 7 # Faerie: +2
        conditional-when-card: faerie-skin-furred
      - on: AC
        type: natural-armor
        magnitude: 7 # Faerie: +2
        conditional-when-card: faerie-skin-leafy
      - on: AC
        type: natural-armor
        magnitude: 6 # Scarred: +1
        conditional-when-card: hobgoblin-scarred
      - on: AC
        type: natural-armor
        magnitude: 6 # Scaled Skin: +1
        conditional-when-card: tiefling-scaled-skin
      - on: AC
        type: natural-armor
        magnitude: 6 # Granite Skin: +1
        conditional-when-card: oread-granite-skin
  - id: half-dragon-paragon-breath-weapon # the template's breath weapon three times a day in place of once; once every 1d4 rounds is not carded yet
    name: "Breath Weapon (3/day)"
    on: Half-Dragon Breath Weapon Uses
    type: untyped
    magnitude: 2
---

## Character Classes

### Half-Dragon Paragon

**Ancestry**: only [[rangoric-srd/monsters/half-dragons/Half-Dragon|half-dragons]] (characters with the half-dragon template) can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Half-dragons are a diverse lot. Their dragon parents differ in attitudes and abilities depending on their kind, and the magical nature of dragons means that their other parent can be nearly anything. This diversity might seem to preclude the idea of a half-dragon paragon, but the overwhelming strength of the dragon heritage makes such paragons possible. Half-dragon paragons are defined in large part by the nature of their dragon parent, making a half-gold dragon much different from a half-red dragon — although both are gifted with extraordinary physical abilities and force of personality.

**Adventures:** Half-dragon paragons adventure for the obvious reasons of gaining wealth, power, or the other trappings of worldly success. Some are motivated to adventure to gain stature in their dragon parents' eyes or (in the case of many chromatic half-dragons) to gain the power necessary to protect themselves from their powerful dragon parents. Metallic half-dragons might be motivated to adventure to fulfill some noble quest or to undertake some journey of selfdiscovery, but chromatic half-dragons typically adventure for more selfish reasons. ^half-dragon-paragon-adventures

**Characteristics:** Half-dragons have an innate self-confidence that borders on arrogance — or crosses that border. Many individuals, of course, manage to rein in their arrogance around other ancestries. Half-dragons follow the nature of their dragon parents much more often than that of their other parent, being kind or cruel as their dragon parent would be. ^half-dragon-paragon-characteristics

**Alignment:** A half-dragon paragon generally follows the precepts and beliefs of her dragon parent, adopting the alignment and beliefs typical of that dragon parent's kind. There are those who rebel against their dragon parents and their parents' alignments, though. Instances of this behavior are more common among chromatic half-dragon paragons — but the evil dragons are often keen to destroy rebellious offspring. As a result, half-dragon paragons with unexpected alignments are rare among both metallic and chromatic varieties. ^half-dragon-paragon-alignment

**Religion:** Half-dragon paragons rarely gravitate to religion; they're simply too self-involved to study the tenets of an organized religion. Many metallic half-dragons have no trouble making common cause with good-aligned clerics, however, and those who multiclass as paladins find that their noble natures blend well with the religion behind the paladin's code. Chromatic half-dragons, however, take a different tack, and many have benefited from the adulation of cults of lesser creatures dedicated to the worship of dragons. Whether they believe in their own divinity or not, evil dragons and half-dragons have no trouble duping and using those they see as beneath themselves. ^half-dragon-paragon-religion

**Background:** Strife and tragedy haunts chromatic half-dragon paragons just as love and a powerful protective presence shelters most metallic half-dragon paragons. A half-dragon paragon masters the skills of combat and adventuring out of necessity: Chromatic half-dragons must do so to gain some measure of protection or usefulness in the eyes of their powerful and cruel parents, and metallic half-dragons must do so to ensure that they do not become a vehicle through which others can take advantage of their noble parents. ^half-dragon-paragon-background

**Ancestries:** Just as it dominates many other aspects of their lives, the innate confidence of half-dragon paragons shapes their view of other ancestries. Half-dragons have a grudging respect for any who achieve greatness or prove themselves capable. But they maintain, to one degree or another, that anything that one can accomplish could be more easily accomplished if one were a half-dragon. ^half-dragon-paragon-races

**Other Classes:** Because half-dragon paragons are blessed with substantial physical prowess, they tend to favor martial classes for multiclass options, and they have a higher regard for those who stand toe-to-toe with their enemies than for those who strike from afar. Although they admit that spellcasters can indeed grow mighty, they scoff at sorcerers, who owe their abilities to a mere trace of dragon ancestry. ^half-dragon-paragon-other-classes

##### Game Rule Information

**Table: The Half-Dragon Paragon**

| Level | Special                                                                  |
| ----- | ------------------------------------------------------------------------ |
| 1st   | [[#^half-dragon-paragon-sorcerous-blood\|Sorcerous blood]]               |
| 2nd   | [[#^half-dragon-paragon-natural-armor-increase\|Natural armor increase]] |
| 3rd   | [[#^half-dragon-paragon-breath-weapon\|Breath weapon]] 3/day             |

Half-dragon paragons have the following game statistics.

**Abilities:** Strength is important to half-dragon paragons because of its role in combat. Charisma is important because many half-dragon paragons also have minor sorcerous spellcasting ability, and Wisdom and Charisma are both important for many half-dragon paragon class skills.

**Alignment:** Any.

**Hit Die:** d12.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude and Will, poor Reflex.

###### Class Skills

The half-dragon paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis).

In addition, each half-dragon paragon gains class skills based on its parent dragon type:

**Black:** [[rangoric-srd/skills/Stealth|Stealth]] (Dex) and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**Blue:** [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Psionics (Skill)|Psionics]] (Int).

**Brass:** [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis).

**Bronze:** [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**Copper:** [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**Gold:** [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**Green:** [[rangoric-srd/skills/Deception|Deception]] (Cha) and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Red:** [[rangoric-srd/skills/Deception|Deception]] (Cha) and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**Silver:** [[rangoric-srd/skills/Deception|Deception]] (Cha) and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**White:** [[rangoric-srd/skills/Stealth|Stealth]] (Dex) and [[rangoric-srd/skills/Athletics|Athletics]] (Str).

**Skill Points at Each Level:** 4 + Int modifier.

###### Class Features

All of the following are class features of the half-dragon paragon class.

**Weapon and Armor Proficiency:** Half-dragon paragons gain no proficiency with any weapons or armor.

**Sorcerous Blood (Ex):** A character's half-dragon paragon levels stack with [[rangoric-srd/classes/Sorcerer|sorcerer]] levels for purposes of determining the caster level of arcane spells granted through sorcerer levels. For example, a 2nd-level sorcerer/3rd-level half-dragon paragon's caster level is 5th for the spells she can cast as a sorcerer. This increased caster level affects only spells that the character can cast; it does not give her access to higher-level spells or more spells per day. ^half-dragon-paragon-sorcerous-blood

**Natural Armor Increase (Ex):** At 2nd level, a half-dragon paragon's natural armor bonus improves by 1. ^half-dragon-paragon-natural-armor-increase

**Breath Weapon (Su):** At 3rd level, a half-dragon paragon can use her innate breath weapon three times per day (but only once every 1d4 rounds). ^half-dragon-paragon-breath-weapon

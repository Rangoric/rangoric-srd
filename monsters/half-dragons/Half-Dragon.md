---
srd-type: "monster"
section: "Monsters"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: half-dragon # the inherited template, in the character's Templates deck (rules/Basics); the rest of the template's lines are follow-up work
    name: "Half-Dragon"
    tags: [creature-template, unique]
    decks:
      - id: half-dragon-features
        name: "Half-Dragon"
        cards: [half-dragon-natural-armor, half-dragon-breath-weapon]
      - id: half-dragon-variety
        name: "Dragon Variety"
        capacity:
          - tag: creature-template-choice/half-dragon-variety
            value: 1
  - id: half-dragon-natural-armor # "Natural armor improves by +4": 4 over none, and each natural armor form an ancestry has, raised by 4 (only the best natural armor counts)
    name: "Natural Armor (+4)"
    effects:
      - on: AC
        type: natural-armor
        magnitude: 4
      - on: AC
        type: natural-armor
        magnitude: 6 # Ogre 1: +2
        conditional-when-card: ogre-level-1
      - on: AC
        type: natural-armor
        magnitude: 7 # Ogre 2: +3
        conditional-when-card: ogre-level-2
      - on: AC
        type: natural-armor
        magnitude: 8 # Ogre 3: +4
        conditional-when-card: ogre-level-3
      - on: AC
        type: natural-armor
        magnitude: 9 # Ogre 4: +5
        conditional-when-card: ogre-level-4
      - on: AC
        type: natural-armor
        magnitude: 5 # Lizardfolk: +1
        conditional-when-card: lizardfolk-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Knük: +2
        conditional-when-card: knuk-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 6 # Merfolk: +2
        conditional-when-card: merfolk-armor
      - on: AC
        type: natural-armor
        magnitude: 5 # Kobold: +1
        conditional-when-card: kobold-armor
      - on: AC
        type: natural-armor
        magnitude: 5 # Changeling: +1
        conditional-when-card: changeling-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 5 # Gnoll: +1
        conditional-when-card: gnoll-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 5 # Valco: +1
        conditional-when-card: valco-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 5 # Vogel: +1
        conditional-when-card: vogel-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 5 # Deep One Hybrid: +1
        conditional-when-card: deep-one-hybrid-natural-armor
      - on: AC
        type: natural-armor
        magnitude: 7 # Faerie: +3
        conditional-when-card: faerie-body-snake-like
      - on: AC
        type: natural-armor
        magnitude: 6 # Faerie: +2
        conditional-when-card: faerie-skin-furred
      - on: AC
        type: natural-armor
        magnitude: 6 # Faerie: +2
        conditional-when-card: faerie-skin-leafy
      - on: AC
        type: natural-armor
        magnitude: 5 # Scarred: +1
        conditional-when-card: hobgoblin-scarred
      - on: AC
        type: natural-armor
        magnitude: 5 # Scaled Skin: +1
        conditional-when-card: tiefling-scaled-skin
      - on: AC
        type: natural-armor
        magnitude: 5 # Granite Skin: +1
        conditional-when-card: oread-granite-skin
  - id: half-dragon-breath-weapon # holds the once-a-day use the variety's breath spends
    name: "Breath Weapon (1/day)"
    scalars:
      - id: uses-spent
        max: query-half-dragon-breath-weapon-uses
  - id: query-half-dragon-breath-weapon-uses # once a day, and any more uses other cards give (Half-Dragon Paragon's Breath Weapon)
    name: "Breath Weapon Uses"
    tags: [query]
    steps:
      - add: 1
      - add-value: Half-Dragon Breath Weapon Uses
        sum-of: [untyped]
  - id: query-half-dragon-breath-weapon-attack # 1/2 ancestry Hit Dice + Con modifier; only Constitution is added yet: a PC ancestry has 0 Hit Dice, and the ogre's (monster-level) aren't counted
    name: "Breath Weapon Attack"
    tags: [query]
    steps:
      - add-query: query-constitution-modifier
  - id: half-dragon-variety-black
    name: "Dragon Variety (Black)"
    short-name: "Black"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-acid-line]
  - id: half-dragon-variety-blue
    name: "Dragon Variety (Blue)"
    short-name: "Blue"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-electricity-line]
  - id: half-dragon-variety-green
    name: "Dragon Variety (Green)"
    short-name: "Green"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-acid-cone]
  - id: half-dragon-variety-red
    name: "Dragon Variety (Red)"
    short-name: "Red"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-fire-cone]
  - id: half-dragon-variety-white
    name: "Dragon Variety (White)"
    short-name: "White"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-cold-cone]
  - id: half-dragon-variety-brass
    name: "Dragon Variety (Brass)"
    short-name: "Brass"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-fire-line]
  - id: half-dragon-variety-bronze
    name: "Dragon Variety (Bronze)"
    short-name: "Bronze"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-electricity-line]
  - id: half-dragon-variety-copper
    name: "Dragon Variety (Copper)"
    short-name: "Copper"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-acid-line]
  - id: half-dragon-variety-gold
    name: "Dragon Variety (Gold)"
    short-name: "Gold"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-fire-cone]
  - id: half-dragon-variety-silver
    name: "Dragon Variety (Silver)"
    short-name: "Silver"
    tags: [creature-template-choice/half-dragon-variety]
    decks:
      - id: actions
        name: "Actions"
        cards: [half-dragon-breath-weapon-cold-cone]
  - id: half-dragon-breath-weapon-acid-line
    name: "Breath Weapon (60-foot line of acid)"
    tags: [action]
    action-type: standard
    target: area
    do:
      - id: dice
        roll: 6
        die-sides: 8
        damage-types: acid
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-half-dragon-breath-weapon-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: half-dragon-breath-weapon
  - id: half-dragon-breath-weapon-electricity-line
    name: "Breath Weapon (60-foot line of lightning)"
    tags: [action]
    action-type: standard
    target: area
    do:
      - id: dice
        roll: 6
        die-sides: 8
        damage-types: electricity
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-half-dragon-breath-weapon-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: half-dragon-breath-weapon
  - id: half-dragon-breath-weapon-acid-cone
    name: "Breath Weapon (30-foot cone of corrosive gas)"
    tags: [action]
    action-type: standard
    target: area
    do:
      - id: dice
        roll: 6
        die-sides: 8
        damage-types: acid
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-half-dragon-breath-weapon-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: half-dragon-breath-weapon
  - id: half-dragon-breath-weapon-fire-cone
    name: "Breath Weapon (30-foot cone of fire)"
    tags: [action]
    action-type: standard
    target: area
    do:
      - id: dice
        roll: 6
        die-sides: 8
        damage-types: fire
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-half-dragon-breath-weapon-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: half-dragon-breath-weapon
  - id: half-dragon-breath-weapon-cold-cone
    name: "Breath Weapon (30-foot cone of cold)"
    tags: [action]
    action-type: standard
    target: area
    do:
      - id: dice
        roll: 6
        die-sides: 8
        damage-types: cold
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-half-dragon-breath-weapon-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: half-dragon-breath-weapon
  - id: half-dragon-breath-weapon-fire-line
    name: "Breath Weapon (60-foot line of fire)"
    tags: [action]
    action-type: standard
    target: area
    do:
      - id: dice
        roll: 6
        die-sides: 8
        damage-types: fire
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-half-dragon-breath-weapon-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: half-dragon-breath-weapon
---

# Half-Dragon

Half-dragon creatures are always more formidable than others of their kind that do not have dragon blood, and their appearance betrays their nature—scales, elongated features, reptilian eyes, and exaggerated teeth and claws. Sometimes they have wings.

### Creating a Half-Dragon

“Half-dragon” is an inherited template that can be added to any living, corporeal creature (referred to hereafter as the base creature).

A half-dragon uses all the base creature’s statistics and special abilities except as noted here.

**Size and Type**: The creature’s type changes to [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^dragon|dragon]]. Size is unchanged. Do not recalculate base attack bonus or defenses.

**Hit Dice**: Increase base creature’s ancestry HD by one die size, to a maximum of d12. Do not increase class HD.

**Speed**: A half-dragon that is Large or larger has wings and can fly at twice its base land speed (maximum 120 ft.) with average maneuverability. A half-dragon that is Medium or smaller does not have wings.

**Armor Class**: Natural armor improves by +4.

**Attack**: A half-dragon has two claw attacks and a bite attack, and the claws are the primary natural weapon. If the base creature can use weapons, the half-dragon retains this ability. A half-dragon fighting without weapons uses a claw when making an attack action. When it has a weapon, it usually uses the weapon instead.

**Full Attack**: A half-dragon fighting without weapons uses both claws and its bite when making a full attack. If armed with a weapon, it usually uses the weapon as its primary attack and its bite as a natural secondary attack. If it has a hand free, it uses a claw as an additional natural secondary attack.

**Damage**: Half-dragons have bite and claw attacks. If the base creature does not have these attack forms, use the damage values in the table below. Otherwise, use the values below or the base creature’s damage values, whichever are greater.

| Size       | Bite Damage | Claw Damage |
| ---------- | ----------- | ----------- |
| Fine       | 1           | —           |
| Diminutive | 1d2         | 1           |
| Tiny       | 1d3         | 1d2         |
| Small      | 1d4         | 1d3         |
| Medium     | 1d6         | 1d4         |
| Large      | 1d8         | 1d6         |
| Huge       | 2d6         | 1d8         |
| Gargantuan | 3d6         | 2d6         |
| Colossal   | 4d6         | 3d6         |

**Special Attacks**: A half-dragon retains all the special attacks of the base creature and gains a [[rangoric-srd/monsters/abilities/Breath Weapon|breath weapon]] based on the dragon variety (see the table below), usable once per day. A half-dragon’s breath weapon deals 6d8 points of damage. It attacks Reflex (attack bonus 1/2 the half-dragon’s ancestry HD + the half-dragon’s Con modifier), and a miss reduces damage by half.

| Dragon Variety | Breath Weapon                        |
| -------------- | ------------------------------------ |
| Black          | 60-foot line of acid                 |
| Blue           | 60-foot line of lightning            |
| Green          | 30-foot cone of corrosive (acid) gas |
| Red            | 30-foot cone of fire                 |
| White          | 30-foot cone of cold                 |
| Brass          | 60-foot line of fire                 |
| Bronze         | 60-foot line of lightning            |
| Copper         | 60-foot line of acid                 |
| Gold           | 30-foot cone of fire                 |
| Silver         | 30-foot cone of cold                 |

**Special Qualities**: A half-dragon has all the special qualities of the base creature, plus darkvision out to 60 feet and low-light vision. A half-dragon has immunity to sleep and paralysis effects, and an additional immunity based on its dragon variety.

| Dragon Variety | Immunity    | Dragon Variety | Immunity    |
| -------------- | ----------- | -------------- | ----------- |
| Black          | Acid        | Brass          | Fire        |
| Blue           | Electricity | Bronze         | Electricity |
| Green          | Acid        | Copper         | Acid        |
| Red            | Fire        | Gold           | Fire        |
| White          | Cold        | Silver         | Cold        |

**Abilities**: Increase from the base creature as follows: Str +8, Con +2, Int +2, Cha +2.

**Skills**: A half-dragon gains skill points as a dragon and has skill points equal to (6 + Int modifier) x Hit Dice. Do not include Hit Dice from class levels in this calculation - the half-dragon gains dragon skill points only for its ancestry Hit Dice, and gains the normal amount of skill points for its class levels. Treat skills from the base creature’s list as class skills, and other skills as cross-class.

**Environment**: Same as either the base creature or the dragon variety.

**Challenge Rating**: Same as the base creature + 2 (minimum 3).

**Alignment**: Same as the dragon variety.

**Level Adjustment**: Same as base creature +3.

**Paragon Class**: a character with the half-dragon template can advance as a [[rangoric-srd/classes/Half-Dragon Paragon|half-dragon paragon]].

See also [[rangoric-srd/monsters/half-dragons/Alternate Half-Dragon|Alternate Half-Dragon]].

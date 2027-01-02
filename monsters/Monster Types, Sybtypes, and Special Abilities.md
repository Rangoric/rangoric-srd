---
srd-type: "overview"
section: "Monsters"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-living # 1 for a living creature: not undead and not a construct (creature-type tags, ^monster-tags)
    name: "Living"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/undead
      - count-cards-by-tags: creature-type/construct
      - multiply: -1
      - add: 1
      - at-least: 0
  - id: query-has-constitution # 0 for a creature with no Constitution score (^nonabilities): an undead or a construct, by its creature-type tag
    name: "Has a Constitution Score"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/undead
      - count-cards-by-tags: creature-type/construct
      - multiply: -1
      - add: 1
      - at-least: 0
  - id: query-immune-to-fortitude-attacks # 1 for a creature with no Constitution score (^nonabilities): an attack-defense step against Fortitude does nothing to it, unless the step says ignores-immunity
    name: "Immune to Attacks on Fortitude"
    tags: [query]
    steps:
      - add-query: query-has-constitution
      - multiply: -1
      - add: 1
      - at-least: 0
  - id: natural-weapon-with-own-actions # what every natural weapon shares (^natural-weapons): made for its wielder, always light; each kind writes its own `Proficient`. A card built straight on this one writes its own `actions` deck (ancestries/Faerie, the poisoned bite)
    name: "Natural Weapon"
    tags: [abstract, weapon, melee, light-weapon, natural-weapon, weapon-group/natural]
    size-query: query-size-steps
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack # a secondary attack
        type: penalty
        magnitude: -5
        for: self
        for-query: query-weapon-natural-secondary
  - id: natural-weapon # with the actions of nearly every one
    base: natural-weapon-with-own-actions
    tags: [abstract]
    decks:
      - id: actions
        name: "Actions"
        cards: [action-natural-attack, action-natural-attack-of-opportunity, action-natural-stand-still, action-natural-charge, action-natural-restricted-charge]
  - id: bite
    base: natural-weapon
    name: "Bite"
    tags: [natural-weapon/bite]
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning, piercing, slashing]
    effects:
      - on: Proficient # by its kind, not `for: self`: a feat's pick (Weapon Focus) must be proficient too
        type: base
        magnitude: 1
        for-tags: natural-weapon/bite
    applies-when-query: query-own-bite-kept # one mouth: an aspect's bite takes this one's place
  - id: gore
    base: natural-weapon
    name: "Gore"
    tags: [natural-weapon/gore]
    die-count: 1
    die-sides: 6
    damage-types: [piercing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/gore
    applies-when-query: query-own-gore-kept # one set of horns: an aspect's gore or the one with serrated horncaps takes this one's place
  - id: tail-slap
    base: natural-weapon
    name: "Tail Slap"
    tags: [natural-weapon/tail-slap, secondary-attack]
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/tail-slap
    applies-when-query: query-own-tail-slap-kept # off without a card tagged has-tail, so a card that gives this one comes with it; an aspect's tail slap, a tail attachment's or a tailblade takes its place
  - id: worn-natural-attack # a natural attack made with an item worn on the body: an attack card of the item, which is the attack's weapon
    name: "Worn Natural Attack"
    tags: [abstract, natural-weapon, weapon-group/natural]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack # a secondary attack
        type: penalty
        magnitude: -5
        for: self
        for-query: query-weapon-natural-secondary
  - id: attachment-tail-slap # the slap of a tail that wears an attachment
    base: worn-natural-attack
    name: "Tail Slap"
    tags: [abstract, natural-weapon/tail-slap, secondary-attack]
    counts-as: tail-slap
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/tail-slap
  - id: claw
    base: natural-weapon
    name: "Claw"
    tags: [natural-weapon/claw]
    die-count: 1
    die-sides: 4
    damage-types: [slashing, piercing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/claw
      - on: Attack Barred # both hands are full or wear claw blades (equipment/weapons/Claw Blades)
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-claw-hands-full
        conditional-minimum: 2
    applies-when-query: query-claws-not-grown # claws a feature grows on the hands take these ones' place
  - id: claw-second
    base: claw
    name: "Claw (second)"
    counts-as: claw
    effects:
      - on: Attack Barred # a hand is full or wears claw blades
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-claw-hands-full
        conditional-minimum: 1
  - id: weapon-proficiency-claw # for a class whose claws come and go (the shifter's)
    name: "Weapon Proficiency (Claw)"
    tags: [proficiency]
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/claw
  - id: action-natural-attack
    base: action-attack-steps
    name: "Natural Attack"
    tags: [starts-full-attack, first-attack, full-attack, natural-attack]
    action-type: standard
    on: Natural Attack On Turn
    type: base
    magnitude: 1
    for: self
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
    recoil:
      - remove-card: shifter-claws-extending # her first natural attack ends the time to turn a claw
      - add-card: no-hand-off-hand-active # opening a two-weapon round, it says what the off-hand attack will be, as the Attack's Recoil does (combat/Combat Actions)
        deck: buffs
        prerequisites:
          - query: query-weapon-opens-no-hand-round
            about: hit
            minimum: 1
      - add-card: held-off-hand-active # or, saying nothing, the other weapon held
        deck: buffs
        prerequisites:
          - query: query-weapon-opens-held-round
            about: hit
            minimum: 1
      - add-card: natural-attacks-only
        deck: buffs
        prerequisites:
          - query: query-weapon-natural-beside-weapons
            about: hit
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: natural-attacks-only
            maximum: 0
      - add-card: claw-struck # a claw's hand can't claw again or strike with its glove this turn (equipment/Equipment Weapons)
        deck: buffs
        prerequisites:
          - query: query-weapon-made-with-claw-hand
            about: hit
            minimum: 1
  - id: action-natural-charge # the natural weapon's Charge (combat/Combat Special Attacks)
    base: action-charge
    name: "Charge (Natural Attack)"
    effects:
      - on: Natural Attack On Turn
        type: base
        magnitude: 1
        for: self
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
    recoil: # in place of the Charge's: what it shares with the Natural Attack's, but for what a later attack this turn reads
      - remove-card: shifter-claws-extending # an attack with a natural weapon ends the time to turn a claw
      - add-card: claw-struck # and after a claw's, claws extended later this turn can't be turned either
        deck: buffs
        prerequisites:
          - query: query-weapon-made-with-claw-hand
            about: hit
            minimum: 1
      - add-card: charging # a charge's attack, hit or miss: -2 to AC until the charger's next turn
        deck: penalties
        prerequisites:
          - query: query-weapon-charging
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: charging
            maximum: 0
  - id: action-natural-restricted-charge # as Charge (Restricted) is built on Charge
    base: action-natural-charge
    name: "Charge (Restricted, Natural Attack)"
    action-type: standard
    moves: query-sprinting-speed
  - id: action-natural-attack-of-opportunity
    base: action-attack-of-opportunity
    name: "Attack of Opportunity (Natural Attack)"
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
  - id: action-natural-stand-still # Stand Still with a natural weapon, whose actions are its own
    base: action-stand-still
    name: "Stand Still (Natural Attack)"
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
      - id: stop
        attack-defense: query-reflex
        damage-rolled-of: hit
    actor-prerequisites: # the feat, then Attack of Opportunity's own, which this list replaces
      - query: query-card-by-id
        query-params:
          id: stand-still
        minimum: 1
      - query: query-flat-footed-no-attacks-of-opportunity
        maximum: 0
      - query: query-no-attacks-of-opportunity
        maximum: 0
      - query: query-nauseated
        maximum: 0
      - query: query-panicked
        maximum: 0
  - id: attack-form-weapons-and-natural
    name: "Attack with Weapons Too"
    tags: [attack-form]
    action-type: full
    action-tags: [starts-full-attack, natural-attack]
    on: Beside Weapons
    type: base
    magnitude: 1
    for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: weapon-attack-made
        maximum: 0
    recoil:
      - add-card: weapon-attack-made
        deck: buffs
  - id: weapon-attack-made
    name: "Attacking with Weapons"
    tags: [buff, unique]
    on: Attack Barred # beside natural attacks it is a full attack, so not with a weapon that can't make one (the pike at full reach)
    type: base
    magnitude: 1
    for-query: query-weapon-no-full-attack
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: natural-attacks-only
    name: "Attacking with Natural Weapons"
    tags: [buff, unique]
    on: Attack Barred
    type: base
    magnitude: 1
    for-query: query-weapon-barred-by-natural-attacks
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: query-natural-attacks
    name: "Natural Attacks"
    tags: [query]
    steps:
      - count-cards-by-tags: natural-attack
  - id: query-natural-weapons-of-kind
    name: "Natural Weapons of a Kind"
    tags: [query]
    params: [kind]
    steps:
      - count-cards-by-tags: $kind
  - id: query-weapon-natural
    name: "Natural Weapon"
    tags: [query]
    steps:
      - count-subject-tags: natural-weapon
  - id: query-weapon-not-natural
    name: "Not a Natural Weapon"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-natural
  - id: query-weapon-barred-by-natural-attacks # an attack of opportunity isn't part of the full attack
    name: "Barred by Natural Attacks"
    tags: [query]
    steps:
      - add-query: query-weapon-not-natural
      - subtract-query: query-weapon-has-tag
        query-params:
          tag: attack-of-opportunity
      - at-least: 0
  - id: query-weapon-natural-beside-weapons
    name: "Natural Attack beside Weapons"
    tags: [query]
    steps:
      - add-value: Beside Weapons
        best-of: [base]
      - add-query: query-card-by-id
        query-params:
          id: weapon-attack-made
      - add-query: query-weapon-two-weapon-round
      - at-most: 1
      - multiply-query: query-weapon-natural-attack-on-turn
  - id: query-weapon-natural-attack-on-turn
    name: "Natural Attack on a Turn"
    tags: [query]
    steps:
      - add-value: Natural Attack On Turn
        best-of: [base]
      - at-most: 1
  - id: query-weapon-natural-kind-count
    name: "Natural Attacks of This Kind"
    tags: [query]
    params: [kind]
    steps:
      - count-cards-by-tags: $kind
      - multiply-query: query-weapon-has-tag
        query-params:
          tag: $kind
  - id: query-weapon-has-tag
    name: "Has the Tag"
    tags: [query]
    params: [tag]
    steps:
      - count-subject-tags: $tag
  - id: query-weapon-natural-other-kinds
    name: "Other Kinds of Natural Attack"
    tags: [query]
    steps:
      - add-query: query-natural-attacks
      - subtract-query: query-weapon-natural-kind-count
        query-params:
          kind: natural-weapon/hoof
      - subtract-query: query-weapon-natural-kind-count
        query-params:
          kind: natural-weapon/tentacle
      - subtract-query: query-weapon-natural-kind-count
        query-params:
          kind: natural-weapon/wing
      - subtract-query: query-weapon-natural-kind-count
        query-params:
          kind: natural-weapon/pincers
      - subtract-query: query-weapon-natural-kind-count
        query-params:
          kind: natural-weapon/tail-slap
      - subtract-query: query-weapon-natural-kind-count
        query-params:
          kind: natural-weapon/other
      - at-least: 0
      - at-most: 1
  - id: query-weapon-natural-secondary-kind
    name: "Secondary Kind"
    tags: [query]
    steps:
      - count-subject-tags: tailblade-attack # secondary only as part of a full attack, not as an attack of opportunity
      - multiply-query: query-weapon-natural-attack-on-turn
      - subtract-query: query-weapon-charging # nor as a charge's attack, which is never part of a full attack
      - at-least: 0
      - count-subject-tags: secondary-attack
      - subtract-query: query-weapon-attachment-turned-slap # an aspect's slap is primary, with an attachment on too (classes/Shifter)
      - at-least: 0
      - multiply-query: query-weapon-natural-other-kinds
  - id: query-weapon-natural-secondary
    name: "Secondary Natural Attack"
    tags: [query]
    steps:
      - add-query: query-weapon-natural-beside-weapons
      - add-query: query-weapon-natural-secondary-kind
      - at-most: 1
  - id: query-weapon-natural-sole
    name: "Only Natural Attack"
    tags: [query]
    steps:
      - count-subject-tags: tailblade-attack # adds her Strength modifier once, also alone
      - multiply: -1
      - add: 2
      - subtract-query: query-natural-attacks
      - at-least: 0
      - at-most: 1
      - multiply-query: query-weapon-natural
      - subtract-query: query-weapon-natural-secondary
      - at-least: 0
  - id: query-own-bite-kept
    name: "Own Bite Kept"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-shifter-alternate-out
        query-params:
          id: shifter-bite
      - at-least: 0
  - id: query-own-gore-kept
    name: "Own Gore Kept"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-shifter-alternate-out
        query-params:
          id: shifter-gore
      - at-least: 0
      - multiply-query: query-horns-bare
  - id: query-horns-bare # 0 while he wears serrated horncaps (equipment/weapons/Serrated Horncaps)
    name: "Horns without Horncaps"
    tags: [query]
    steps:
      - count-cards-by-tags: [weapon, horns]
      - at-most: 1
      - multiply-query: query-minotaur
      - multiply: -1
      - add: 1
  - id: query-minotaur # 1 for a minotaur, or one who counts as it, with horns and a gore of his own; no card is one yet
    name: "Minotaur"
    tags: [query]
    steps:
      - count-cards-by-tags: minotaur
      - at-most: 1
  - id: query-own-tail-slap-kept
    name: "Own Tail Slap Kept"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-shifter-alternate-out
        query-params:
          id: shifter-tail-slap
      - at-least: 0
      - multiply-query: query-has-tail
      - multiply-query: query-tail-bare
  - id: query-tail-bare # 0 while she wears a tail attachment she can use, or a tailblade, whether or not she can attack with it (equipment/weapons)
    name: "Tail Wears Nothing"
    tags: [query]
    steps:
      - count-cards-by-tags: [weapon, tail]
      - at-most: 1
      - multiply-query: query-kobold-tail-terror
      - count-cards-by-template: tailblade
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-tail-without-tailblade # 0 while she wears a tailblade, whether or not she can attack with it: no turning a claw into a tail slap (class-options/aspects/Aspects)
    name: "Character without a Tailblade"
    tags: [query]
    steps:
      - count-cards-by-template: tailblade
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-has-tail # 1 for a character with a tail of her own; counting as an ancestry that has one gives none
    name: "Character with a Tail"
    tags: [query]
    steps:
      - count-cards-by-tags: has-tail
      - at-most: 1
  - id: query-claws-chosen # 1 while a claw state she turned on is on: shifter claws, a sorcerer bloodline's
    name: "Claws Grown by Choice"
    tags: [query]
    steps:
      - count-cards-by-tags: grown-claws
      - subtract-query: query-shifter-claws-switched-off
      - at-least: 0
      - at-most: 1
  - id: query-claws-not-grown
    name: "No Grown Claws"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-claws-chosen
      - subtract-query: query-bloodrager-claws-out
      - at-least: 0
---

## Monsters

## Types, Subtypes, and Special Abilities

A monster carries a tag for its type (`creature-type/dragon`) and one for each subtype (`fire`, `extraplanar`), so a list can gather every monster of a type or subtype. A subtype that is also a spell descriptor, such as fire or evil, takes the same tag the descriptor does. ^monster-tags

**Aberration Type**: An aberration has a bizarre anatomy, strange abilities, an alien mindset, or any combination of the three. ^aberration

_Features_: An aberration has the following features.

- d8 Hit Dice.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- Good Will saves.

- Skill points equal to 4 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Intimidation|Intimidation]], one [[rangoric-srd/skills/Knowledge|Knowledge]] skill (any one), [[rangoric-srd/skills/Mysticism|Mysticism]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: An aberration possesses the following traits (unless otherwise noted in a creature’s entry).

- Darkvision out to 60 feet.

- Proficient with its natural weapons. If generally humanoid in form, proficient with all simple weapons and any weapon it is described as using.

- Proficient with whatever type of armor (light, medium, or heavy) it is described as wearing, as well as all lighter types. Aberrations not indicated as wearing armor are not proficient with armor. Aberrations are proficient with shields if they are proficient with any form of armor.

- Aberrations eat, sleep, and breathe.

**Ability Score Loss (Su)**: See [[rangoric-srd/monsters/abilities/Ability Damage and Drain|ability damage and drain]]. ^ability-score-loss

**Alternate Form (Su)**: See [[rangoric-srd/monsters/abilities/Alternate Form|alternate form]]. ^alternate-form

**Adlet Subtype**: A humanoid subtype for [[rangoric-srd/monsters/Adlet|adlets]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^adlet

**Aeon Subtype**: Aeons are a race of neutral [[#^outsider|outsiders]] who roam the planes maintaining the balance of reality. ^aeon

_Traits_: An aeon has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to cold, poison, and critical hits.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to electricity 10 and fire 10.

- _Envisaging (Su)_: Aeons communicate wordlessly, almost incomprehensibly. Caring little for the wants and desires of other creatures, they have no need to engage in exchanges of dialogue. Instead, aeons mentally scan beings for their thoughts and intentions, and then retaliate with flashes of psychic projections that emit a single concept in response to whatever the other being was thinking. The flash is usually a combination of a visual and aural stimulation, which displays how the aeon perceives future events might work out. For instance, an aeon seeking to raze a city communicates this concept to non-aeons by sending them a vivid image of the city crumbling to ash. An aeon's envisaging functions as a non-verbal form of telepathy. Aeons cannot read the thoughts of any creature immune to mind-affecting effects.

- _Extension of All (Ex)_: Through an aeon's connection to the multiverse, it gains access to strange and abstruse knowledge that filters through all existence. Much of the knowledge is timeless, comprised of events long past, present, and potentially even those yet to come. Aeons gain an ancestry bonus equal to half their ancestry Hit Dice on all [[rangoric-srd/skills/Knowledge|Knowledge]] checks. This same connection also binds them to other aeons. As a result, they can communicate with each other freely, over great distances as if using telepathy. This ability also works across planes, albeit less effectively, allowing the communication of vague impressions or feelings, not specific details or sights. Due to the vast scope of the aeon race's multiplanar concerns, though, even the most dire reports of a single aeon rarely inspire dramatic or immediate action.

- _Void Form (Su)_: Though aeons aren't incorporeal, their forms are only a semi-tangible manifestation of something greater. An aeon's void form grants it a deflection bonus equal to 1/4 its Hit Dice (rounded down).

**Agathion Subtype**: Agathions are beast-aspect [[#^outsider|outsiders]] native to the neutral good-aligned Outer Planes. ^agathion

_Traits_: An agathion has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Low-Light Vision|Low-light vision]].

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to electricity and petrification.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to cold 10 and sonic 10.

- _Lay on Hands_: As a [[rangoric-srd/classes/Paladin|paladin]] whose level equals the agathion’s Hit Dice.

- +4 ancestry bonus on defenses against poison.

- Except where otherwise noted, agathions speak Celestial, Infernal, and Draconic.

- _Speak with Animals (Su)_: This ability works like _[[rangoric-srd/spells/Speak with Animals|speak with animals]]_ (caster level equal to the agathion’s Hit Dice) but is a free action and does not require sound.

- _Truespeech (Su)_: All agathions can speak with any creature that has a language, as though using a _[[rangoric-srd/spells/Tongues|tongues]]_ spell (caster level equal to the agathion’s Hit Dice). This ability is always active.

- Agathions have the [[#^good|good]] subtype, so their natural weapons and any weapons they wield count as good for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Air Subtype**: This subtype usually is used for [[#^elemental|elementals]] and [[#^outsider|outsiders]] with a connection to the Elemental Plane Air. Air creatures always have fly speeds and usually have perfect maneuverability. ^air

**Amphibious (Ex)**: See [[rangoric-srd/monsters/abilities/Amphibious|amphibious]]. ^amphibious

**Angel Subtype**: Angels are a race of celestials, or good [[#^outsider|outsiders]], native to the good-aligned Outer Planes. ^angel

_Traits_: An angel possesses the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet and [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]].

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to acid, cold, and petrification.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to electricity 10 and fire 10.

- +4 ancestry bonus on defenses against poison.

- _Protective Aura (Su)_: Against attacks made or effects created by evil creatures, this ability provides a +4 deflection bonus to AC and a +4 resistance bonus on defenses to anyone within 20 feet of the angel. Otherwise, it functions as a _[[rangoric-srd/spells/Magic Circle against Evil|magic circle against evil]]_ effect and a _[[rangoric-srd/spells/Globe of Invulnerability, Lesser|lesser globe of invulnerability]]_, both with a radius of 20 feet (caster level equals angel’s HD). This aura can be dispelled, but the angel can create it again as a free action on its next turn. The defensive benefits from the circle are not included in an angel’s stat block.

- _Truespeech (Su)_: All angels can speak with any creature that has a language, as though using a _[[rangoric-srd/spells/Tongues|tongues]]_ spell (caster level equal to angel’s Hit Dice). This ability is always active.

- Except where otherwise noted, angels speak Celestial, Draconic, and Infernal.

- Angels have the [[#^good|good]] subtype, so their natural weapons and any weapons they wield count as good for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Animal Type**: An animal is a living, nonhuman creature, usually a vertebrate with no magical abilities and no innate capacity for language or culture. ^animal

_Features_: An animal has the following features (unless otherwise noted in a creature’s entry).

- d8 Hit Dice.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- Good Fortitude and Reflex saves (certain animals have different good saves).

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: An animal possesses the following traits (unless otherwise noted in a creature’s entry).

- Intelligence score of 1 or 2 (no creature with an Intelligence score of 3 or higher can be an animal).

- Low-light vision.

- Alignment: Always neutral.

- Treasure: None.

- Proficient with its natural weapons only. A noncombative herbivore uses its natural weapons as a secondary attack. Such attacks are made with a –5 penalty on the creature’s attack rolls, and the animal receives only 1/2 its Strength modifier as a damage adjustment.

- Proficient with no armor unless trained for war.

- Animals eat, sleep, and breathe.

**Aquatic Subtype**: These creatures always have swim speeds and thus can move in water without making Athletics checks to swim. An aquatic creature can breathe underwater. It cannot also breathe air unless it has the [[rangoric-srd/monsters/abilities/Amphibious|amphibious]] special quality. [[rangoric-srd/skills/Athletics|Athletics]] is a class skill for an aquatic creature. ^aquatic

**Archon Subtype**: Archons are a race of celestials, or good [[#^outsider|outsiders]], native to lawful good-aligned Outer Planes. ^archon

_Traits_: An archon possesses the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet and [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]].

- _Aura of Menace (Su)_: A righteous aura surrounds archons that fight or get angry. Any hostile creature within a 20-foot radius of an archon is attacked against Will, and a miss resists its effects. The attack bonus varies with the type of archon, is Charisma-based, and includes a +2 ancestry bonus. Those it hits take a –2 penalty on attack rolls, to defenses, and to AC for 24 hours or until they successfully hit the archon that generated the aura. A creature that has resisted or broken the effect cannot be affected again by the same archon’s aura for 24 hours.

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to electricity and petrification.

- +4 ancestry bonus on defenses against poison.

- _Teleport (Sp)_: Archons can use _[[rangoric-srd/spells/Teleport, Greater|greater teleport]]_ at will, as the spell (caster level 14th), except that the creature can transport only itself and up to 50 pounds of carried objects.

- _Truespeech (Su)_: All archons can speak with any creature that has a language, as though using a _[[rangoric-srd/spells/Tongues|tongues]]_ spell (caster level 14th). This ability is always active.

- Except where otherwise noted, archons speak Celestial, Draconic, and Infernal.

- Archons have the [[#^lawful|lawful]] and [[#^good|good]] subtypes, so their natural weapons and any weapons they wield count as lawful and good for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Asura Subtype**: Asuras are lawful evil [[#^outsider|outsiders]] that exist within reality but apart from it. ^asura

_Traits_: An asura has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to curses, disease, and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to acid 10 and electricity 10.

- +2 ancestry bonus on defenses against enchantment spells.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- _Elusive Aura (Su)_: Asuras exist within reality but apart from it. All but the least of asuras exude an aura that affects all creatures within the area as if by a _[[rangoric-srd/spells/Nondetection|nondetection]]_ spell. The size of the aura is proportional to the asura’s power. The caster level check to attempt divination on creatures within the aura is 15 + the spell-like ability caster level of the asura creating the aura.

- _[[rangoric-srd/monsters/abilities/Regeneration|Regeneration]] (Ex)_: The divine spark at the core of their being allows asuras to regenerate at varying rates. Good weapons and spells can kill an asura.

- _[[rangoric-srd/monsters/abilities/Spell Resistance|Spell Resistance]] (Ex)_: Most asuras are resistant to magic and have an SR equal to 11 + their CR. Only the weakest asuras lack this ability.

- _Summon (Sp)_: Asuras share the ability to [[rangoric-srd/monsters/abilities/Summon|summon]] others of their kind, typically another of their type or a small number of weaker asuras.

- An asura’s natural weapons, as well as any weapons it wields, are treated as lawful and evil for the purpose of overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

- +6 ancestry bonus on [[rangoric-srd/skills/Escape Artist|Escape Artist]] checks and a +4 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks.

**Augmented Subtype**: A creature receives this subtype whenever something happens to change its original type. Some creatures (those with an inherited template) are born with this subtype; others acquire it when they take on an acquired template. The augmented subtype is always paired with the creature’s original type. A creature with the augmented subtype usually has the traits of its current type, but the features of its original type.  
 ^augmented

**Azata Subtype**: Azatas are a race of celestials, or good [[#^outsider|outsiders]], native to chaotic good-aligned Outer Planes. ^azata

_Traits_: An azata possesses the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet and [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]].

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to electricity and petrification.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to cold 10 and fire 10.

- _Truespeech (Su)_: All azatas can speak with any creature that has a language, as though using a _[[rangoric-srd/spells/Tongues|tongues]]_ spell (caster level 14th). This ability is always active.

- Except where otherwise noted, azatas speak Celestial, Draconic, and Infernal.

- Azatas have the [[#^chaotic|chaotic]] and [[#^good|good]] subtypes, so their natural weapons and any weapons they wield count as chaotic and good for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Behemoth Subtype**: A behemoth is a neutral Colossal [[#^magical-beast|magical beast]] of great strength and power. ^behemoth

_Traits_: Behemoths possess the following traits unless otherwise noted.

- [[rangoric-srd/monsters/abilities/Blindsense|Blindsense]] 60 feet.

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to ability damage, aging, bleed, disease, [[rangoric-srd/monsters/abilities/Energy Drain|energy drain]], fire, mind-affecting effects, negative levels, paralysis, permanent wounds, petrification, poison, and polymorph. Some behemoths possess additional immunities.

- _[[rangoric-srd/monsters/abilities/Regeneration|Regeneration]] (Ex)_: No form of attack can suppress a behemoth's regeneration—it regenerates even if disintegrated or slain by a death effect. If an effect that would kill it instantly hits a behemoth, it rises from death 3 rounds later with 1 hit point if no further damage is dealt to its remains. It can be banished or otherwise transported away as a means to save a region, but the only way to truly kill a behemoth is to use _[[rangoric-srd/spells/Miracle|miracle]]_ or _[[rangoric-srd/spells/Wish|wish]]_ to negate its regeneration (see below).

- [[rangoric-srd/monsters/abilities/Damage Reduction|DR]] 15/epic.

- [[rangoric-srd/monsters/abilities/Spell Resistance|SR]] equal to 11 + the behemoth's CR.

- Behemoths understand Aklo, but cannot speak.

- Behemoths eat, but do not breathe or sleep.

- [[rangoric-srd/monsters/abilities/Ruinous|Ruinous]].

- [[rangoric-srd/monsters/abilities/Unstoppable|Unstoppable]].

- [[rangoric-srd/monsters/abilities/Vulnerable to Miracles and Wishes|Vulnerable to miracles and wishes]].

**Blindsense (Ex)**: See [[rangoric-srd/monsters/abilities/Blindsense|blindsense]]. ^blindsense

**Blindsight (Ex)**: See [[rangoric-srd/monsters/abilities/Blindsight|blindsight]]. ^blindsight

**Breath Weapon (Su)**: See [[rangoric-srd/monsters/abilities/Breath Weapon|breath weapon]]. ^breath-weapon

**Boggard Subtype**: Boggards are froglike [[#^humanoid|humanoids]] of rivers and marshes. ^boggard

_Traits_: A boggard has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet and [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]].

- [[rangoric-srd/monsters/abilities/Hold Breath|Hold breath]] (four times its Constitution score in rounds).

- A swim speed of 30 feet.

- _Swamp Stride_, _Sticky Tongue_ and _Terrifying Croak_, as described in the [[rangoric-srd/monsters/boggards/Boggard|boggard]]'s entry.

- Except where otherwise noted, boggards speak Boggard.

**Catfolk Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Catfolk|catfolk]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^catfolk

**Change Shape (Su)**: See [[rangoric-srd/monsters/abilities/Change Shape|change shape]]. ^change-shape

**Changeling Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Changeling|changelings]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^changeling

**Chaotic Subtype**: A subtype usually applied only to [[#^outsider|outsiders]] native to the chaotic-aligned Outer Planes. Most creatures that have this subtype also have chaotic alignments; however, if their alignments change they still retain the subtype. Any effect that depends on alignment affects a creature with this subtype as if the creature has a chaotic alignment, no matter what its alignment actually is. The creature also suffers effects according to its actual alignment. A creature with the chaotic subtype overcomes [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]] as if its natural weapons and any weapons it wields were chaotic-aligned. ^chaotic

**Cold Subtype**: A creature with the cold subtype has immunity to cold. It has [[rangoric-srd/monsters/abilities/Vulnerabilities|vulnerability to fire]], which means it takes half again as much (+50%) damage as normal from fire, regardless of whether the effect attacks a defense, or whether that attack hits or misses. ^cold

**Constrict (Ex)**: See [[rangoric-srd/monsters/abilities/Constrict|constrict]]. ^constrict

**Construct Type**: A construct is an animated object or artificially constructed creature. ^construct

_Features_: A construct has the following features.

- d10 Hit Dice.

- Base attack bonus equal to total Hit Dice (fast progression).

- No good saving throws.

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die, if the construct has an Intelligence score. Most constructs are mindless; they gain no feats, and get skill points as [[#^mindless|mindless creatures]] do. A construct with an Intelligence score has its listed skills as class skills; a mindless construct's one skill is a class skill, as for any mindless creature.

_Traits_: A construct possesses the following traits (unless otherwise noted in a creature’s entry).

- No Constitution score. Any DCs or other statistics that rely on a Constitution score treat a construct as having a score of 10 (no bonus or penalty).

- Low-light vision.

- Darkvision out to 60 feet.

- Immunity to all mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects).

- Immunity to [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]], [[rangoric-srd/rules/Afflictions#Disease|disease]], death effects, necromancy effects, [[rangoric-srd/rules/conditions/Paralyzed (Condition)|paralysis]], [[rangoric-srd/rules/Afflictions#Poison|poison]], sleep effects, and [[rangoric-srd/rules/conditions/Stunned (Condition)|stunning]].

- Cannot heal damage on its own, but often can be repaired by exposing it to a certain kind of effect (see the creature’s description for details) or through the use of the [[rangoric-srd/feats/Craft Construct|Craft Construct]] feat. Constructs can also be healed through spells such as [[rangoric-srd/spells/Make Whole|make whole]]. A construct with the [[rangoric-srd/monsters/abilities/Fast Healing|fast healing]] special quality still benefits from that quality.

- Not subject to [[rangoric-srd/rules/conditions/Ability Damaged (Condition)|ability damage]], ability drain, fatigue, exhaustion, [[rangoric-srd/rules/conditions/Energy Drained (Condition)|energy drain]], or nonlethal damage.

- Immunity to any effect that attacks Fortitude (unless the effect also works on objects, or is harmless).

- Not at risk of death from massive damage. Immediately destroyed when reduced to 0 hit points or less.

- Since it was never alive, a construct cannot be [[rangoric-srd/spells/Raise Dead|raised]] or [[rangoric-srd/spells/Resurrection|resurrected]].

- Because its body is a mass of unliving matter, a construct is hard to destroy. It gains bonus hit points based on size, as shown on the following table.

| Construct Size | Bonus Hit Points |
| -------------- | ---------------- |
| Fine           | —                |
| Diminutive     | —                |
| Tiny           | —                |
| Small          | 10               |
| Medium         | 20               |
| Large          | 30               |
| Huge           | 40               |
| Gargantuan     | 60               |
| Colossal       | 80               |

- Proficient with its natural weapons only, unless generally humanoid in form, in which case proficient with any weapon mentioned in its entry.

- Proficient with no armor.

- Constructs do not eat, sleep, or breathe.

**Damage Reduction (Ex or Su)**: See [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]]. ^DR

**Daemon Subtype**: Daemons are neutral evil [[#^outsider|outsiders]] that eat souls and thrive on disaster and ruin. ^daemon

_Traits_: A daemon has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to acid, death effects, disease, and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to cold 10, electricity 10, and fire 10.

- _Summon (Sp)_: Daemons share the ability to [[rangoric-srd/monsters/abilities/Summon|summon]] others of their kind, typically another of their type or a small number of less powerful daemons.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- Except where otherwise noted, daemons speak Abyssal, Draconic, and Infernal.

**Dark Folk Subtype**: Dark folk are reclusive subterranean [[#^humanoid|humanoids]] with an aversion to light. ^dark-folk

_Traits_: A dark folk creature has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/See in Darkness|See in darkness]].

- [[rangoric-srd/monsters/abilities/Light Blindness|Light blindness]].

- [[rangoric-srd/ancestries/ancestry-traits/Poison Use|Poison use]]: dark folk never risk accidentally poisoning themselves, and favor [[rangoric-srd/rules/afflictions/Black Smear|black smear]].

- _Death Throes (Su)_: When a dark folk creature is slain, its body combusts in a flash of light; what the flash does is in the creature's entry.

- Dark folk can use _[[rangoric-srd/spells/Darkness|darkness]]_ or _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ and _[[rangoric-srd/spells/Detect Magic|detect magic]]_ at will as spell-like abilities (the creature's entry has its list).

- Except where otherwise noted, dark folk speak Dark Folk.

The [[rangoric-srd/monsters/dark-folk/Dark Creeper|dark creeper]] and [[rangoric-srd/monsters/dark-folk/Dark Stalker|dark stalker]] are dark folk.

**Deep One Subtype**: This subtype is applied to [[rangoric-srd/monsters/mythos/Deep One|deep ones]] and creatures related to deep ones, such as [[rangoric-srd/ancestries/Deep One Hybrid|deep one hybrids]]. Creatures with the deep one subtype have [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]]. ^deep-one

**Demodand Subtype**: Demodands are chaotic evil [[#^outsider|outsiders]] who stalk the Abyss. ^demodand

_Traits_: A demodand has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to acid and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to cold 10 and fire 10.

- _Summon (Sp)_: Demodands share the ability to [[rangoric-srd/monsters/abilities/Summon|summon]] others of their kind, typically another of their type or a small number of less powerful demodands.

- _Faith-Stealing Strike (Su)_: When a demodand’s natural attack or melee weapon damages a creature capable of casting divine spells, the strike attacks that creature's Will, and on a hit it is unable to cast any divine spells for 1 round. Once the strike misses a creature, it is immune to further faith-stealing strikes from that particular demodand for 24 hours. The attack bonus is Charisma-based.

- _Heretical Soul (Ex)_: All demodands gain a +4 bonus on defenses against divine spells. In addition, any attempt to scry on a demodand using divine magic automatically fails. The caster can see the scried area normally, but the demodand simply does not appear.

- Except where otherwise noted, demodands speak Abyssal, Celestial, and Common.

- Demodands have the [[#^chaotic|chaotic]] and [[#^evil|evil]] subtypes, so their natural weapons and any weapons they wield count as chaotic and evil for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Demon Subtype**: Demons are chaotic evil [[#^outsider|outsiders]] native to the chaotic evil-aligned Outer Planes. ^demon

_Traits_: A demon has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to electricity and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to acid 10, cold 10, and fire 10.

- _Summon (Sp)_: Demons share the ability to [[rangoric-srd/monsters/abilities/Summon|summon]] others of their kind, typically another of their type or a small number of less powerful demons.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- Except where otherwise noted, demons speak Abyssal, Celestial, and Draconic.

- Demons have the [[#^chaotic|chaotic]] and [[#^evil|evil]] subtypes, so their natural weapons and any weapons they wield count as chaotic and evil for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Devil Subtype**: Devils are lawful evil [[#^outsider|outsiders]] native to the lawful evil-aligned Outer Planes. ^devil

_Traits_: A devil has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to fire and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to acid 10 and cold 10.

- _[[rangoric-srd/monsters/abilities/See in Darkness|See in Darkness]] (Su)_: Some devils can see perfectly in darkness of any kind, even that created by a _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ spell.

- _Summon (Sp)_: Devils can [[rangoric-srd/monsters/abilities/Summon|summon]] others of their kind, typically another of their type or a small number of less powerful devils.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- Except where otherwise noted, devils speak Celestial, Draconic, and Infernal.

- Devils have the [[#^lawful|lawful]] and [[#^evil|evil]] subtypes, so their natural weapons and any weapons they wield count as lawful and evil for overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

**Dhampir Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Dhampir|dhampirs]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^dhampir

**Dragon Type**: A dragon is a reptilelike creature, usually winged, with magical or unusual abilities. ^dragon

_Features_: A dragon has the following features.

- d12 Hit Dice.

- Base attack bonus equal to total Hit Dice (fast progression).

- Good Fortitude, Reflex, and Will saves.

- Skill points equal to 6 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Emulation|Emulation]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Intimidation|Intimidation]], every [[rangoric-srd/skills/Knowledge|Knowledge]] skill, [[rangoric-srd/skills/Mysticism|Mysticism]], [[rangoric-srd/skills/Medicine|Medicine]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: A dragon possesses the following traits (unless otherwise noted in the description of a particular kind).

- Darkvision out to 60 feet and low-light vision.

- Immunity to magic sleep effects and paralysis effects.

- Proficient with its natural weapons only unless humanoid in form (or capable of assuming humanoid form), in which case proficient with all simple weapons and any weapons mentioned in its entry.

- Proficient with no armor.

- Dragons eat, sleep, and breathe.

**Div Subtype**: Divs are neutral evil [[#^outsider|outsiders]] that sow misfortune and ruin. ^div

_Traits_: A div has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to fire and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to acid 10 and electricity 10.

- _[[rangoric-srd/monsters/abilities/See in Darkness|See in Darkness]] (Su)_: Some divs can see perfectly in darkness of any kind, even that created by a _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ spell.

- _Summon (Sp)_: Some divs share the ability to [[rangoric-srd/monsters/abilities/Summon|summon]] others of their kind. Each entry describes the success chance and type of divs summoned.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- Except where otherwise noted, divs speak Abyssal, Celestial, and Infernal.

**Dwarf Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Dwarf|dwarves]] and their kin, such as [[rangoric-srd/ancestries/Duergar|duergar]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^dwarf

**Earth Subtype**: This subtype usually is used for elementals and outsiders with a connection to the Elemental Plane of Earth. Earth creatures usually have burrow speeds, and most earth creatures can burrow through solid rock. Earth creatures with a burrow speed have [[rangoric-srd/monsters/abilities/Tremorsense|tremorsense]]. ^earth

**Elemental Subtype**: An elemental is a being composed entirely from one of the four classical elements: air, earth, fire, or water. Elementals are [[#^outsider|outsiders]] with this subtype, usually with the [[#^air|air]], [[#^earth|earth]], [[#^fire|fire]], or [[#^water|water]] subtype as well (see [[#^retyped|retyped creatures]]). An elemental has the following traits, besides those of an outsider. ^elemental

- Immunity to [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]], paralysis, poison, sleep effects, and stunning.

- Not subject to critical hits or flanking. Does not take additional damage from precision-based attacks, such as sneak attack.

- Proficient with natural weapons only, unless generally humanoid in form, in which case proficient with all simple weapons and any weapons mentioned in its entry.

- Proficient with whatever type of armor (light, medium, or heavy) it is described as wearing, as well as all lighter types. Elementals not indicated as wearing armor are not proficient with armor. Elementals are proficient with shields if they are proficient with any form of armor.

- Elementals do not breathe, eat, or sleep.

**Elf Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Elf|elves]] and their kin, such as [[rangoric-srd/ancestries/Drow|drow]]; [[rangoric-srd/ancestries/Half-Elf|half-elves]] have it too. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^elf

**Energy Drain (Su)**: See [[rangoric-srd/monsters/abilities/Energy Drain|energy drain]]. ^energy-drain

**Evil Subtype**: A subtype usually applied only to outsiders native to the evil-aligned Outer Planes. Evil outsiders are also called fiends. Most creatures that have this subtype also have evil alignments; however, if their alignments change, they still retain the subtype. Any effect that depends on alignment affects a creature with this subtype as if the creature has an evil alignment, no matter what its alignment actually is. The creature also suffers effects according to its actual alignment. A creature with the evil subtype overcomes damage reduction as if its natural weapons and any weapons it wields were evil-aligned (see Damage Reduction, above). ^evil

**Extraplanar Subtype**: A subtype applied to any creature when it is on a plane other than its native plane. A creature that travels the planes can gain or lose this subtype as it goes from plane to plane. Monster entries assume that encounters with creatures take place on the Material Plane, and every creature whose native plane is not the Material Plane has the extraplanar subtype (but would not have when on its home plane). Every extraplanar creature has its home plane mentioned in its description. Creatures not labeled as extraplanar are natives of the Material Plane, and they gain the extraplanar subtype if they leave the Material Plane. No creature has the extraplanar subtype when it is on a transitive plane, such as the Astral Plane, the Ethereal Plane, and the Plane of Shadows. ^extraplanar

**Fast Healing (Ex)**: See [[rangoric-srd/monsters/abilities/Fast Healing|fast healing]]. ^fast-healing

**Fear (Su or Sp)**: See [[rangoric-srd/monsters/abilities/Fear|fear]]. ^fear

**Fey Type**: A fey is a creature with supernatural abilities and connections to nature or to some other force or place. Fey are usually human-shaped. ^fey

_Features_: A fey has the following features.

- d6 Hit Dice.

- Base attack bonus equal to 1/2 total Hit Dice (slow progression).

- Good Reflex and Will saves.

- Skill points equal to 6 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Emulation|Emulation]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Imitation|Imitation]], [[rangoric-srd/skills/Nature|Nature]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]], [[rangoric-srd/skills/Society|Society]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: A fey possesses the following traits (unless otherwise noted in a creature’s entry).

- Low-light vision.

- Proficient with all simple weapons and any weapons mentioned in its entry.

- Proficient with whatever type of armor (light, medium, or heavy) that it is described as wearing, as well as all lighter types. Fey not indicated as wearing armor are not proficient with armor. Fey are proficient with shields if they are proficient with any form of armor.

- Fey eat, sleep, and breathe.

**Fire Subtype**: A creature with the fire subtype has immunity to fire. It has vulnerability to cold, which means it takes half again as much (+50%) damage as normal from cold, regardless of whether the effect attacks a defense, or whether that attack hits or misses. ^fire

**Flight (Ex or Su)**: See [[rangoric-srd/monsters/abilities/Flight|flight]]. ^flight

**Frightful Presence (Ex)**: See [[rangoric-srd/monsters/abilities/Frightful Presence|frightful presence]]. ^rightful-presence

**Gaze (Su)**: See [[rangoric-srd/monsters/abilities/Gaze|gaze]]. ^gaze

**Giant Subtype**: A giant is a [[#^humanoid|humanoid]] creature of great strength, usually of at least Large size (see [[#^retyped|retyped creatures]]). Humanoids of giant blood played as characters, such as [[rangoric-srd/ancestries/Ogre|ogres]], have it too. A giant has the following traits, besides those of a humanoid. ^giant

- Giants have ancestry Hit Dice, which for some are written out as [[rangoric-srd/monsters/Monsters as Ancestries#^monster-class-levels|class levels of their own]], and never trade them for other class levels as some humanoids do.

- Low-light vision.

- [[rangoric-srd/skills/Intimidation|Intimidation]] and [[rangoric-srd/skills/Perception|Perception]] are class skills.

- Proficient with all simple and martial weapons, as well as any natural weapons.

- Proficient with whatever type of armor (light, medium or heavy) it is described as wearing, as well as all lighter types. Giants not described as wearing armor are not proficient with armor. Giants are proficient with shields if they are proficient with any form of armor.

**Gnoll Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Gnoll|gnolls]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^gnoll

**Gnome Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Gnome|gnomes]] and their kin, such as [[rangoric-srd/ancestries/Svirfneblin|svirfneblin]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^gnome

**Goblinoid Subtype**: Goblinoids are stealthy humanoids who live by hunting and raiding and who all speak Goblin. [[rangoric-srd/skills/Stealth|Stealth]] is a class skill for goblinoids. ^goblinoid

**Good Subtype**: A subtype usually applied only to outsiders native to the good-aligned Outer Planes. Most creatures that have this subtype also have good alignments; however, if their alignments change, they still retain the subtype. Any effect that depends on alignment affects a creature with this subtype as if the creature has a good alignment, no matter what its alignment actually is. The creature also suffers effects according to its actual alignment. A creature with the good subtype overcomes damage reduction as if its natural weapons and any weapons it wields were good-aligned (see Damage Reduction, above). ^good

**Great Old One Subtype**: A Great Old One is a powerful, alien entity—a being from another world, from another dimension, or even from the distant past or future. All Great Old Ones are chaotic, and most of them are also evil. They can be any creature type, but most are [[#^aberration|aberrations]] or [[#^magical-beast|magical beasts]]. The Great Old Ones are listed under [[rangoric-srd/monsters/mythos/Mythos|Mythos creatures]]. ^great-old-one

_Traits_: A Great Old One has the following traits.

- A Great Old One's natural weapons, as well as any weapon it wields, are treated as chaotic, epic, and mythic for the purpose of overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

- Although Great Old Ones grant spells to their worshipers, they don't seem to be interested in their worshipers beyond their own inscrutable ends—a Great Old One is just as likely to destroy one of its cultists as it is to destroy a nonbeliever. A Great Old One grants access to four domains and four subdomains, and its cults have a favored weapon—the exact details vary for each Great Old One.

- **Immortality (Ex)**: A Great Old One does not need to eat, drink, or breathe, nor does it age. A Great Old One that is slain does not truly die—rather, it is forced into an extended period of dormancy that can last years, centuries, or longer. Exact details of this vary and are described in individual creature entries. Methods to permanently slay a Great Old One might exist, but such methods have yet to be learned by mortals.

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to ability damage, ability drain, aging, cold, death effects, disease, [[rangoric-srd/monsters/abilities/Energy Drain|energy drain]], mind-affecting effects, paralysis, and petrification.

- **Insanity (Ex)**: Any creature that attempts to interact directly with a Great Old One's thoughts (such as via _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_ or [[rangoric-srd/monsters/abilities/Telepathy|telepathy]]) is attacked against Will, and on a hit is driven permanently insane. The attack bonus is 1/2 the Great Old One's Hit Dice + the Great Old One's Charisma modifier. This duplicates the effect of the _[[rangoric-srd/spells/Insanity (Spell)|insanity]]_ spell, or the [[rangoric-srd/rules/Afflictions#Insanity|insanity rules]] (in which case the attack bonus is also the ongoing insanity DC). A Great Old One using its telepathy to communicate doesn't activate this ability unless it spends a standard action to focus its mind on one opponent. This is a mind-affecting effect.

- **Mythic (Su)**: A Great Old One has mythic power (10/day, surge +1d12) and counts as a 10th-rank mythic creature. A Great Old One can use any of its spell-like abilities as the mythic versions of those spells (if a mythic version of that spell exists), expending mythic power as normal. It can also expend mythic power to use the augmented versions of these spell-like abilities.

- **Otherworldly Insight (Ex)**: All Great Old Ones gain a +10 insight bonus on Initiative checks and to AC.

- **Unspeakable Presence (Su)**: A Great Old One's aura inflicts intense mental anguish and torment upon all creatures within 300 feet who can see and hear the Great Old One. The exact effects caused by a Great Old One's unspeakable presence vary by type. It attacks Will (attack bonus 1/2 the Great Old One's Hit Dice + the Great Old One's Charisma modifier), and a miss reduces or negates the effect. This is a mind-affecting effect.

**Grippli Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Grippli|gripplis]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^grippli

**Halfling Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Halfling|halflings]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^halfling

**Human Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Human|humans]]; [[rangoric-srd/ancestries/Half-Elf|half-elves]] and [[rangoric-srd/ancestries/Half-Orc|half-orcs]] have it too. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^human

**Humanoid Type**: A humanoid usually has two arms, two legs, and one head, or a humanlike torso, arms, and a head. Humanoids have few or no supernatural or extraordinary abilities, but most can speak and usually have well-developed societies. They usually are Small or Medium. Every humanoid creature also has a subtype. ^humanoid

Humanoids with 1 Hit Die exchange the features of their humanoid Hit Die for the class features of a PC or NPC class. Humanoids of this sort are presented as 1st-level warriors, which means that they have average combat ability and poor saving throws.

Humanoids with more than 1 Hit Die are the only humanoids who make use of the features of the humanoid type.

_Features_: A humanoid has the following features (unless otherwise noted in a creature’s entry).

- d8 Hit Dice, or by character class.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- One good save, usually Reflex.

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die, or by character class. Class skills for a humanoid without a character class: [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Medicine|Medicine]]. A humanoid with a character class uses its class’s list instead; one with both ancestry Hit Dice and a class adds these to its class’s list.

_Traits_: A humanoid possesses the following traits (unless otherwise noted in a creature’s entry).

- Proficient with all simple weapons, or by character class.

- Proficient with whatever type of armor (light, medium, or heavy) it is described as wearing, or by character class. If a humanoid does not have a class and wears armor, it is proficient with that type of armor and all lighter types. Humanoids not indicated as wearing armor are not proficient with armor. Humanoids are proficient with shields if they are proficient with any form of armor.

- Humanoids breathe, eat, and sleep.

**Improved Grab (Ex)**: See [[rangoric-srd/monsters/abilities/Grab|grab]]. ^improved-grab

**Incorporeal Subtype**: An incorporeal creature has no physical body. It can be harmed only by other incorporeal creatures, magic weapons or creatures that strike as magic weapons, and spells, spell-like abilities, or supernatural abilities. It is immune to all nonmagical attack forms, and to critical hits and precision-based damage (such as sneak attack) unless the attack is made with a [[rangoric-srd/magic-items/weapon-abilities/Ghost Touch (Weapon Special Ability)|ghost touch]] weapon. Even when hit by spells or magic weapons, it takes only half damage from a corporeal source (except for positive energy, negative energy, force effects such as magic missile, or attacks made with ghost touch weapons). Although it is not a magical attack, holy water can affect incorporeal undead, but a hit with holy water has a 50% chance of not affecting an incorporeal creature. ^incorporeal

An incorporeal creature has no natural armor bonus but has a deflection bonus equal to its Charisma bonus (always at least +1, even if the creature’s Charisma score does not normally provide a bonus).

An incorporeal creature can enter or pass through solid objects, but must remain adjacent to the object’s exterior, and so cannot pass entirely through an object whose space is larger than its own. It can sense the presence of creatures or objects within a square adjacent to its current location, but enemies have total concealment (50% miss chance) from an incorporeal creature that is inside an object. In order to see farther from the object it is in and attack normally, the incorporeal creature must emerge. An incorporeal creature inside an object has total cover, but when it attacks a creature outside the object it only has cover, so a creature outside with a readied action could strike at it as it attacks. An incorporeal creature cannot pass through a force effect.

An incorporeal creature’s attacks pass through (ignore) natural armor, armor, and shields, although deflection bonuses and force effects (such as mage armor) work normally against it. Incorporeal creatures pass through and operate in water as easily as they do in air. Incorporeal creatures cannot fall or take falling damage. Incorporeal creatures cannot make [[rangoric-srd/combat/Combat Maneuvers|combat maneuvers]] such as trip or grapple, nor can they be the target of one. In fact, they cannot take any physical action that would move or manipulate an opponent or its equipment, nor are they subject to such actions. Incorporeal creatures have no weight and do not set off traps that are triggered by weight.

An incorporeal creature moves silently and cannot be heard with Perception checks if it doesn’t wish to be. It has no Strength score, so its Dexterity modifier applies to both its melee attacks and its ranged attacks. Nonvisual senses, such as scent and blindsight, are either ineffective or only partly effective with regard to incorporeal creatures. Incorporeal creatures have an innate sense of direction and can move at full speed even when they cannot see.

Also see [[rangoric-srd/rules/Special Abilities and Conditions#Incorporeality|Incorporeality]] under Special Abilities.

**Inevitable Subtype**: Inevitables are construct-like [[#^outsider|outsiders]] built by the [[rangoric-srd/monsters/Axiomite|axiomites]] to enforce law. ^inevitable

_Traits_: An inevitable has the following traits.

- [[rangoric-srd/monsters/abilities/Low-Light Vision|Low-light vision]].

- _Constructed_: Although inevitables are living outsiders, their bodies are constructed of physical components, and in many ways they function as constructs. For the purposes of effects targeting creatures by type (such as a [[rangoric-srd/classes/Ranger|ranger]]'s favored enemy and _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ weapons), inevitables count as both outsiders and [[#^construct|constructs]]. They are immune to death effects, disease, mind-affecting effects, necromancy effects, paralysis, poison, sleep, stun, and any effect that attacks Fortitude (unless the effect also works on objects, or is harmless). Inevitables are not subject to nonlethal damage, ability damage, ability drain, fatigue, exhaustion, or energy drain. They are not at risk of death from massive damage. They have bonus hit points as constructs of their size.

- _Saves_: An inevitable's good saving throws are Fortitude and Will.

- _Skills_: In addition to the class skills all outsiders have, inevitables have [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Intimidation|Intimidation]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] as class skills.

- _Regeneration (Ex)_: Inevitables have [[rangoric-srd/monsters/abilities/Regeneration|regeneration]] (chaotic). The regeneration amount varies by the type of inevitable.

- _Truespeech (Su)_: An inevitable can speak with any creature that has a language, as if using a _[[rangoric-srd/spells/Tongues|tongues]]_ spell (caster level 14th). This ability is always active.

**Kaiju Subtype**: These Colossal creatures inhabit the most desolate places of a world. When they are not slumbering, they roam the world, leaving destruction in their wake. The kaiju are described under [[rangoric-srd/monsters/kaiju/Kaiju|kaiju]]. ^kaiju

_Traits_: A kaiju has the following traits (unless otherwise noted in a creature's entry).

- A kaiju's natural attacks count as epic and magic for the purpose of overcoming [[rangoric-srd/monsters/abilities/Damage Reduction|damage reduction]].

- [[rangoric-srd/monsters/abilities/Damage Reduction|Damage reduction]] 20/epic.

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 600 feet.

- [[rangoric-srd/monsters/abilities/Fast Healing|Fast healing]] 30.

- [[rangoric-srd/monsters/abilities/Ferocity|Ferocity]].

- [[rangoric-srd/monsters/abilities/Hurl Foe|Hurl foe]].

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to ability damage, ability drain, death effects, disease, [[rangoric-srd/monsters/abilities/Energy Drain|energy drain]], and fear.

- [[rangoric-srd/monsters/abilities/Massive|Massive]].

- [[rangoric-srd/monsters/abilities/Recovery|Recovery]].

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] 30 against acid, cold, electricity, fire, negative energy, and sonic.

**Kami Subtype**: Kami are a race of native [[#^outsider|outsiders]] who serve to protect what they refer to as “wards”—animals, plants, objects, and even locations—from being harmed or dishonored. All kami are outsiders with the [[#^native|native subtype]]. ^kami

_Traits_: A kami has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immune]] to bleed, mind-affecting effects, petrification, and polymorph effects.

- [[rangoric-srd/monsters/abilities/Resistance|Resist]] acid 10, electricity 10, fire 10.

- Although they are native outsiders, kami do not eat, drink, or breathe.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- _[[rangoric-srd/monsters/abilities/Fast Healing|Fast Healing]] (Ex)_: As long as a kami is within 120 feet of its ward, it gains fast healing. The amount of fast healing it gains depends on the type of kami.

- _Merge with Ward (Su)_: As a standard action, a kami can merge its body and mind with its ward. When merged, the kami can observe the surrounding region with its senses as if it were using its own body, as well as via any senses its ward might have. It has no control over its ward, nor can it communicate or otherwise take any action other than to emerge from its ward as a standard action. A kami must be adjacent to its ward to merge with or emerge from it. If its ward is a creature, plant, or object, the kami can emerge mounted on the creature provided the kami’s body is at least one size category smaller than the creature. If its ward is a location, the kami may emerge at any point within that location.

- _Ward (Su)_: A kami has a specific ward—a creature with a 2 or lower Intelligence (usually an animal or vermin), a plant (not a plant creature), an object, or a location. The type of ward is listed in parentheses in the kami’s stat block. Several of a kami’s abilities function only when it is either merged with its ward or within 120 feet of it. If a kami’s ward is portable and travels with the kami to another plane, the kami does not gain the extraplanar subtype on that other plane as long as its ward remains within 120 feet. If a ward is destroyed while a kami is merged with it, the kami dies (no attack against a defense). If a ward is destroyed while a kami is not merged with it, the kami loses its merge with ward ability and its fast healing, and becomes permanently sickened.

**Kasatha Subtype**: A humanoid subtype for [[rangoric-srd/monsters/Kasatha|kasathas]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^kasatha

**Kitsune Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Kitsune|kitsune]], who also have the [[#^shapechanger|shapechanger subtype]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^kitsune

**Kyton Subtype**: Kytons are lawful evil [[#^outsider|outsiders]] native to the Plane of Shadows who feed on fear and pain. ^kyton

_Traits_: A kyton has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet.

- _[[rangoric-srd/monsters/abilities/Regeneration|Regeneration]] (Ex)_: How much a kyton regenerates depends on its kind. Good weapons, good spells, and silver weapons neutralize it.

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to cold.

- _Unnerving Gaze (Su)_: All kytons have a gaze attack that manipulates the perceptions of those who look upon them. An unnerving gaze has a range of 30 feet and attacks Will, a miss negating it; what it does depends on the kind of kyton. All kytons are immune to the unnerving gazes of other kytons. An unnerving gaze is always a mind-affecting fear effect. The attack bonus is Charisma-based.

**Lawful**: A subtype usually applied only to outsiders native to the lawful-aligned Outer Planes. Most creatures that have this subtype also have lawful alignments; however, if their alignments change, they still retain the subtype. Any effect that depends on alignment affects a creature with this subtype as if the creature has a lawful alignment, no matter what its alignment actually is. The creature also suffers effects according to its actual alignment. A creature with the lawful subtype overcomes damage reduction as if its natural weapons and any weapons it wields were lawful-aligned (see Damage Reduction, above). ^lawful

**Low-Light Vision (Ex)**: See [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]]. ^low-light-vision

**Magical Beast Type**: Magical beasts are similar to animals but can have Intelligence scores higher than 2. Magical beasts usually have supernatural or extraordinary abilities, but sometimes are merely bizarre in appearance or habits. ^magical-beast

_Features_: A magical beast has the following features.

- d10 Hit Dice.

- Base attack bonus equal to total Hit Dice (fast progression).

- Good Fortitude and Reflex saves.

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: A magical beast possesses the following traits (unless otherwise noted in a creature’s entry).

- Darkvision out to 60 feet and low-light vision.

- Proficient with its natural weapons only.

- Proficient with no armor.

- Magical beasts eat, sleep, and breathe.

**Manufactured Weapons**: Some monsters employ manufactured weapons when they attack. Creatures that use swords, bows, spears, and the like follow the same rules as characters, including those for additional attacks from a high base attack bonus and two-weapon fighting penalties. This category also includes “found items,” such as rocks and logs, that a creature wields in combat— in essence, any weapon that is not intrinsic to the creature. ^manufactured-weapons

Some creatures combine attacks with natural and manufactured weapons when they make a full attack (often giving up one natural attack for each weapon held in that limb, be it a claw, tentacle, or slam). They attack with their weapons normally, but treat all their available natural attacks as secondary attacks during that attack, whatever the attack’s usual kind. These secondary attacks don’t interfere with the weapon attacks as attacking with an off-hand weapon does.

**Monstrous Humanoid Type**: Monstrous humanoids are similar to humanoids, but with monstrous or animalistic features. They often have magical abilities as well. ^monstrous-humanoid

_Features_: A monstrous humanoid has the following features.

- d10 Hit Dice.

- Base attack bonus equal to total Hit Dice (fast progression).

- Good Reflex and Will saves.

- Skill points equal to 4 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Intimidation|Intimidation]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: A monstrous humanoid possesses the following traits (unless otherwise noted in a creature’s entry).

- Darkvision out to 60 feet.

- Proficient with all simple weapons and any weapons mentioned in its entry.

- Proficient with whatever type of armor (light, medium, or heavy) it is described as wearing, as well as all lighter types. Monstrous humanoids not indicated as wearing armor are not proficient with armor. Monstrous humanoids are proficient with shields if they are proficient with any form of armor.

- Monstrous humanoids eat, sleep, and breathe.

**Movement Modes**: Creatures may have modes of movement other than walking and running. These are natural, not magical, unless specifically noted in a monster description. ^movement-modes

_Burrow_: A creature with a burrow speed can tunnel through dirt, but not through rock unless the descriptive text says otherwise. Creatures cannot charge or run while burrowing. Most burrowing creatures do not leave behind tunnels other creatures can use (either because the material they tunnel through fills in behind them or because they do not actually dislocate any material when burrowing); see the individual creature descriptions for details.

_Climb_: A creature with a climb speed has a +8 ancestry bonus on all [[rangoric-srd/skills/Athletics|Athletics]] checks to climb. The creature must make an Athletics check to climb any wall or slope with a DC of more than 0, but it always can choose to take 10 even if rushed or threatened while climbing. The creature climbs at the given speed while climbing. If it chooses an accelerated climb it moves at double the given climb speed (or its base land speed, whichever is lower) and makes a single Athletics check to climb at a –5 penalty. Creatures cannot run while climbing. A creature retains its Dexterity bonus to Armor Class (if any) while climbing, and opponents get no special bonus on their attacks against a climbing creature.

_Fly_: A creature with a fly speed can move through the air at the indicated speed if carrying no more than a light load. (Note that medium armor does not necessarily constitute a medium load.) All fly speeds include a parenthetical note indicating maneuverability, as follows:

- Perfect: The creature can perform almost any aerial maneuver it wishes. It moves through the air as well as a human moves over smooth ground.

- Good: The creature is very agile in the air (like a housefly or a hummingbird), but cannot change direction as readily as those with perfect maneuverability.

- Average: The creature can fly as adroitly as a small bird.

- Poor: The creature flies as well as a very large bird.

- Clumsy: The creature can barely maneuver at all.

Maneuverability and size change the Acrobatics checks a creature makes for hard maneuvers in the air, and a creature with a fly speed treats Acrobatics as a class skill; see [[rangoric-srd/skills/Acrobatics#Flying|Flying]].

A creature that flies can make dive attacks. A dive attack works just like a charge, but the diving creature must move a minimum of 30 feet and descend at least 10 feet. It can make only claw or talon attacks, but these deal double damage. A creature can use the run action while flying, provided it flies in a straight line.

_Swim_: A creature with a swim speed can move through water at its swim speed without making Athletics checks to swim. It has a +8 ancestry bonus on any Athletics check made while swimming to perform some special action or avoid a hazard. The creature can always can choose to take 10 on an Athletics check to swim, even if distracted or endangered. The creature can use the run action while swimming, provided it swims in a straight line.

**Native Subtype**: A subtype applied only to outsiders. These creatures have mortal ancestors or a strong connection to the Material Plane and can be raised, reincarnated, or resurrected just as other living creatures can be. Creatures with this subtype are native to the Material Plane (hence the subtype’s name). Unlike true outsiders, native outsiders need to eat and sleep. ^native

**Natural Weapons**: Natural weapons are weapons that are physically a part of a creature. A creature making a melee attack with a natural weapon is considered armed and does not provoke attacks of opportunity. Likewise, it threatens any space it can reach. Creatures do not receive additional attacks from a high base attack bonus when using natural weapons. The number of attacks a creature can make with its natural weapons depends on the type of the attack—generally, a creature can make one bite attack, one attack per claw or tentacle, one gore attack, one sting attack, or one slam attack (although Large creatures with arms or arm-like limbs can make a slam attack with each arm). Refer to the individual monster descriptions. ^natural-weapons

Unless otherwise noted, a natural weapon threatens a critical hit on a natural attack roll of 20.

Natural attacks are either primary or secondary. Primary attacks are made with the creature’s full base attack bonus and add its full Strength bonus on damage rolls. Secondary attacks are made with the creature’s base attack bonus –5 (–2 with the [[rangoric-srd/feats/Multiattack|Multiattack]] feat) and add only 1/2 its Strength bonus on damage rolls. Which kinds of attack are primary and which secondary is given in Table: Natural Attacks by Size.

If a creature has only one natural attack, it is always made with the creature’s full base attack bonus and adds 1-1/2 times its Strength bonus on damage rolls. This increase doesn’t apply if the creature has several attacks but takes only one. If a creature has only one kind of natural attack but several of them each round, that attack is primary, whatever its kind. Some creatures treat an attack differently, such as dragons, which always add 1-1/2 times their Strength bonus on damage with their bite; the creature’s entry says so.

A creature that attacks with natural and [[#^manufactured-weapons|manufactured weapons]] in the same full attack treats all its natural attacks as secondary for that attack (see Manufactured Weapons).

Some fey, humanoids, monstrous humanoids, and outsiders have no natural attacks. They can make unarmed strikes, but treat them as weapons for the purpose of determining attack bonuses, and they must use the two-weapon fighting rules when attacking with both hands.

**Table: Natural Attacks by Size**

| Natural Attack       | Fine | Dim. | Tiny | Small | Medium | Large | Huge | Garg. | Col. | Damage Type | Attack Type |
| -------------------- | ---- | ---- | ---- | ----- | ------ | ----- | ---- | ----- | ---- | ----------- | ----------- |
| Bite                 | 1    | 1d2  | 1d3  | 1d4   | 1d6    | 1d8   | 2d6  | 2d8   | 4d6  | B/S/P       | Primary     |
| Claw                 | —    | 1    | 1d2  | 1d3   | 1d4    | 1d6   | 1d8  | 2d6   | 2d8  | S/P         | Primary     |
| Gore                 | 1    | 1d2  | 1d3  | 1d4   | 1d6    | 1d8   | 2d6  | 2d8   | 4d6  | P           | Primary     |
| Hoof, tentacle, wing | —    | 1    | 1d2  | 1d3   | 1d4    | 1d6   | 1d8  | 2d6   | 2d8  | B           | Secondary   |
| Pincers, tail slap   | 1    | 1d2  | 1d3  | 1d4   | 1d6    | 1d8   | 2d6  | 2d8   | 4d6  | B           | Secondary   |
| Slam                 | —    | 1    | 1d2  | 1d3   | 1d4    | 1d6   | 1d8  | 2d6   | 2d8  | B           | Primary     |
| Sting                | —    | 1    | 1d2  | 1d3   | 1d4    | 1d6   | 1d8  | 2d6   | 2d8  | P           | Primary     |
| Talons               | —    | 1    | 1d2  | 1d3   | 1d4    | 1d6   | 1d8  | 2d6   | 2d8  | S           | Primary     |
| Other                | —    | 1    | 1d2  | 1d3   | 1d4    | 1d6   | 1d8  | 2d6   | 2d8  | B/S/P       | Secondary   |

_Base damage by size; individual creatures vary from these values as appropriate. The damage type is what the attack usually deals: bludgeoning (B), slashing (S), or piercing (P). An attack that lists more than one type counts as all of them for overcoming damage reduction._

Natural weapons have types just as other weapons do. The most common are summarized below.

_Bite_: The creature attacks with its mouth, dealing piercing, slashing, and bludgeoning damage.

_Claw_: The creature rips with a sharp appendage, dealing piercing and slashing damage.

_Talon_: The creature rips with a sharp talon, dealing slashing damage.

_Gore_: The creature spears the opponent with an antler, horn, or similar appendage, dealing piercing damage.

_Slap or Slam_: The creature batters opponents with an appendage, dealing bludgeoning damage.

_Sting_: The creature stabs with a stinger, dealing piercing damage. Sting attacks usually deal damage from poison in addition to hit point damage.

_Tentacle_: The creature flails at opponents with a powerful tentacle, dealing bludgeoning (and sometimes slashing) damage.

**Negative Energy Affinity (Ex)**: See [[rangoric-srd/monsters/abilities/Negative Energy Affinity|negative energy affinity]]. ^negative-energy-affinity

**Nightshade Subtype**: Nightshades are monstrous undead composed of shadow and evil. ^nightshade

_Traits_: A nightshade has the following traits.

- [[rangoric-srd/monsters/abilities/Low-Light Vision|Low-light vision]].

- _Desecrating Aura (Su)_: All nightshades have a 30-foot-radius emanation equivalent to a _[[rangoric-srd/spells/Desecrate|desecrate]]_ spell centered on a shrine of evil power. Undead within this radius (including the nightshade) gain a +2 profane bonus on attack and damage rolls and defenses, as well as +2 hit points per die, and the attack bonus of channeled negative energy is increased by +6 (these adjustments are included for the nightshades in their entries). This aura can be negated by _[[rangoric-srd/spells/Dispel Evil|dispel evil]]_, but a nightshade can reactivate it on its turn as a free action. A desecrating aura suppresses and is suppressed by _[[rangoric-srd/spells/Consecrate|consecrate]]_ or _[[rangoric-srd/spells/Hallow|hallow]]_; both effects are negated within any overlapping area of effect.

- _Channel Energy (Su)_: A nightshade can [[rangoric-srd/classes/Cleric|channel negative energy]] as a cleric of a level equal to its base CR. It can use this ability a number of times per day equal to 3 + its Charisma modifier.

- _Darksense (Ex)_: Nightshades gain _[[rangoric-srd/spells/True Seeing|true seeing]]_ in dim light and darkness. Regardless of light conditions, they can detect living creatures and their health within 60 feet, as [[rangoric-srd/monsters/abilities/Blindsense|blindsense]] with _[[rangoric-srd/spells/Deathwatch|deathwatch]]_ continuously active. _[[rangoric-srd/spells/Mind Blank|Mind blank]]_ and _[[rangoric-srd/spells/Nondetection|nondetection]]_ prevent the latter effect but not the nightshade's _[[rangoric-srd/spells/True Seeing|true seeing]]_.

- _Light Aversion (Ex)_: A nightshade in bright light becomes [[rangoric-srd/rules/conditions/Sickened (Condition)|sickened]]; the penalties from this condition are doubled when the nightshade is in natural sunlight.

- _Summon (Sp)_: Nightshades can [[rangoric-srd/monsters/abilities/Summon|summon]] undead creatures. They can be summoned only within areas of darkness, and summoned undead cannot create spawn. The exact type and number of undead they can summon vary according to the nightshade in question, as detailed in each nightshade's entry.

**Nonabilities**: Some creatures lack certain ability scores. These creatures do not have an ability score of 0—they lack the ability altogether. The modifier for a nonability is +0. Other effects of nonabilities are detailed below. ^nonabilities

_Strength_: Any creature that can physically manipulate other objects has at least 1 point of Strength. A creature with no Strength score can’t exert force, usually because it has no physical body or because it doesn’t move. The creature automatically fails Strength checks. If the creature can attack, it applies its Dexterity modifier to its base attack bonus instead of a Strength modifier.

_Dexterity_: Any creature that can move has at least 1 point of Dexterity. A creature with no Dexterity score can’t move. If it can perform actions (such as casting spells), it applies its Intelligence modifier to initiative checks instead of a Dexterity modifier. Attacks against its Reflex Defense hit automatically, and it automatically fails Dexterity checks.

_Constitution_: Any living creature has at least 1 point of Constitution. A creature with no Constitution has no body or no metabolism. It is immune to any effect that attacks Fortitude unless the effect works on objects or is harmless. The creature is also immune to ability damage, ability drain, and energy drain, and automatically fails Constitution checks. A creature with no Constitution cannot tire and thus can run indefinitely without tiring (unless the creature’s description says it cannot run).

_Intelligence_: Any creature that can think, learn, or remember has at least 1 point of Intelligence. A creature with no Intelligence score is mindless, an automaton operating on simple instincts or programmed instructions. It has immunity to mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects) and automatically fails Intelligence checks.

Mindless creatures do not gain feats, although they may have bonus feats. They gain 1 skill point per Hit Die, all in one skill based on an ability score they have (usually [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Acrobatics|Acrobatics]], or [[rangoric-srd/skills/Stealth|Stealth]]), which counts as a class skill for them whatever their type. They may have ancestry skill bonuses as well, but an ancestry bonus on the skill they have ranks in (including the +8 from a climb or swim speed) is reduced by their ranks + 3, to no less than +4; a bonus of +4 or less isn't reduced. ^mindless

_Wisdom_: Any creature that can perceive its environment in any fashion has at least 1 point of Wisdom. Anything with no Wisdom score is an object, not a creature. Anything without a Wisdom score also has no Charisma score.

_Charisma_: Any creature capable of telling the difference between itself and things that are not itself has at least 1 point of Charisma. Anything with no Charisma score is an object, not a creature. Anything without a Charisma score also has no Wisdom score.

**Ooze Type**: An ooze is an amorphous or mutable creature, usually mindless. ^ooze

_Features_: An ooze has the following features.

- d8 Hit Dice.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- No good saving throws.

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die, if the ooze has an Intelligence score. Most oozes are mindless; they gain no feats, and get skill points as [[#^mindless|mindless creatures]] do. Oozes have no class skills.

_Traits_: An ooze possesses the following traits (unless otherwise noted in a creature’s entry).

- Mindless: No Intelligence score, and immunity to all mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects). An ooze with an Intelligence score loses this trait.

- Blind (but have the blindsight special quality), with immunity to gaze attacks, visual effects, illusions, and other attack forms that rely on sight.

- Immunity to poison, sleep effects, paralysis, polymorph, and stunning.

- Some oozes have the ability to deal acid damage to objects. In such a case, the amount of damage is equal to 10 + 1/2 ooze’s HD + ooze’s Con modifier per full round of contact.

- Not subject to critical hits or flanking. Does not take additional damage from precision-based attacks, such as sneak attack.

- Proficient with its natural weapons only.

- Proficient with no armor.

- Oozes eat and breathe, but do not sleep.

**Oni Subtype**: An oni is an evil spirit who takes humanoid form to become a native [[#^outsider|outsider]]. ^oni

_Traits_: An oni has the following traits (unless otherwise noted in a specific creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet and [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]].

- _[[rangoric-srd/monsters/abilities/Change Shape|Change Shape]] (Su)_: All oni are shapechangers with the [[#^shapechanger|shapechanger subtype]], but an oni takes only other shapes similar to its normal humanoid form.

- _Humanoid Shape_: As evil spirits clad in humanoid flesh, all oni possess a humanoid subtype.

- _[[rangoric-srd/monsters/abilities/Regeneration|Regeneration]] (Ex)_: The rate of regeneration and damage type that suspends it depends on the type of oni, but is typically acid or fire.

**Orc Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Orc|orcs]]; [[rangoric-srd/ancestries/Half-Orc|half-orcs]] have it too. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^orc

**Outsider Type**: An outsider is at least partially composed of the essence (but not necessarily the material) of some plane other than the Material Plane. Some creatures start out as some other type and become outsiders when they attain a higher (or lower) state of spiritual existence. ^outsider

_Features_: An outsider has the following features.

- d10 Hit Dice.

- Base attack bonus equal to total Hit Dice (fast progression).

- Two good saving throws, usually Reflex and Will.

- Skill points equal to 6 + Int modifier (minimum 1) per Hit Die. Class skills: [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], [[rangoric-srd/skills/Stealth|Stealth]], [[rangoric-srd/skills/Theology|Theology]]. An outsider also has four more class skills that fit its nature, given in its entry.

_Traits_: An outsider possesses the following traits (unless otherwise noted in a creature’s entry).

- Darkvision out to 60 feet.

- Unlike most other living creatures, an outsider does not have a dual nature—its soul and body form one unit. When an outsider is slain, no soul is set loose. Spells that restore souls to their bodies, such as raise dead, reincarnate, and resurrection, don’t work on an outsider. It takes a different magical effect, such as limited wish, wish, miracle, or true resurrection to restore it to life. An outsider with the native subtype can be raised, reincarnated, or resurrected just as other living creatures can be.

- Proficient with all simple and martial weapons and any weapons mentioned in its entry.

- Proficient with whatever type of armor (light, medium, or heavy) it is described as wearing, as well as all lighter types. Outsiders not indicated as wearing armor are not proficient with armor. Outsiders are proficient with shields if they are proficient with any form of armor.

- Outsiders breathe, but do not need to eat or sleep (although they can do so if they wish). Native outsiders breathe, eat, and sleep.

**Paralysis (Ex or Su)**: See [[rangoric-srd/monsters/abilities/Paralysis|paralysis]]. ^paralysis

**Plant Type**: This type comprises vegetable creatures. Note that regular plants, such as one finds growing in gardens and fields, lack Wisdom and Charisma scores (see Nonabilities, above) and are not creatures, but objects, even though they are alive. ^plant

_Features_: A plant creature has the following features.

- d8 Hit Dice.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- Good Fortitude saves.

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die, if the plant creature has an Intelligence score. Some plant creatures are mindless; they gain no feats, and get skill points as [[#^mindless|mindless creatures]] do. Class skills: [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]].

_Traits_: A plant creature possesses the following traits (unless otherwise noted in a creature’s entry).

- Low-light vision.

- Immunity to all mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects).

- Immunity to poison, sleep effects, paralysis, polymorph, and stunning.

- Proficient with its natural weapons only.

- Proficient with no armor.

- Plants breathe and eat, but do not sleep.

**Poison (Ex)**: See [[rangoric-srd/monsters/abilities/Poison|poison]]. ^poison

**Positive Energy Affinity (Ex)**: See [[rangoric-srd/monsters/abilities/Positive Energy Affinity|positive energy affinity]]. ^positive-energy-affinity

**Pounce (Ex)**: See [[rangoric-srd/monsters/abilities/Pounce|pounce]]. ^pounce

**Powerful Charge (Ex)**: See [[rangoric-srd/monsters/abilities/Powerful Charge|powerful charge]]. ^powerful-charge

**Psionics (Sp)**: See [[rangoric-srd/monsters/abilities/Psionics (Monster Ability)|psionics]]. ^psionics

**Rake (Ex)**: See [[rangoric-srd/monsters/abilities/Rake|rake]]. ^rake

**Protean Subtype**: Proteans are serpentine [[#^outsider|outsiders]] of pure chaos. ^protean

_Traits_: A protean has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Blindsense|Blindsense]] (distance varies by protean type).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to acid.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to electricity 10 and sonic 10.

- [[rangoric-srd/monsters/abilities/Constrict|Constrict]] and [[rangoric-srd/monsters/abilities/Grab|grab]] as special attacks.

- Supernatural [[rangoric-srd/monsters/abilities/Flight|flight]].

- _Freedom of Movement (Su)_: A protean has continuous _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_, as per the spell.

- _Amorphous Anatomy (Ex)_: A protean's vital organs shift and change shape and position constantly. This grants it a 50% chance to ignore additional damage caused by critical hits and sneak attacks, and grants it immunity to polymorph effects (unless the protean is a willing target). A protean automatically recovers from physical blindness or deafness after 1 round by growing new sensory organs to replace those that were compromised.

- _[[rangoric-srd/monsters/abilities/Change Shape|Change Shape]] (Su)_: A protean's form is not fixed. Once per day as a standard action, a protean may change shape into any Small, Medium, or Large animal, elemental, giant, humanoid, magical beast, monstrous humanoid, ooze, plant, or vermin. A protean can resume its true form as a free action, and when it does so, it gains the effects of a _[[rangoric-srd/spells/Heal (Spell)|heal]]_ spell (CL equal to the protean's HD).

**Psychopomp Subtype**: Psychopomps are neutral [[#^outsider|outsiders]] native to Purgatory. ^psychopomp

_Traits_: A psychopomp has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet and [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]].

- [[rangoric-srd/monsters/abilities/Damage Reduction|DR]] 5/adamantine.

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to death effects, disease, and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to cold 10 and electricity 10.

- Psychopomps speak Abyssal, Celestial, and Infernal.

- _Spirit Touch (Ex)_: A psychopomp’s natural weapons, as well as any weapon it wields, are treated as though they had the [[rangoric-srd/magic-items/weapon-abilities/Ghost Touch (Weapon Special Ability)|ghost touch]] weapon special ability.

- _Spiritsense (Su)_: A psychopomp notices, locates, and can distinguish between living and undead creatures within 60 feet, just as if it had the [[rangoric-srd/monsters/abilities/Blindsight|blindsight]] ability. This sense does not allow it to detect objects, but it does allow it to notice living things that are not creatures (such as normal trees).

**Qlippoth Subtype**: Qlippoth are chaotic evil [[#^outsider|outsiders]] from the deepest reaches of the Abyss. ^qlippoth

_Traits_: A qlippoth has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/monsters/abilities/Immunity|Immunity]] to cold, mind-affecting effects, and poison.

- [[rangoric-srd/monsters/abilities/Resistance|Resistance]] to acid 10, electricity 10, and fire 10.

- _[[rangoric-srd/monsters/abilities/Horrific Appearance|Horrific Appearance]] (Su)_: All qlippoth have such horrific and mind-rending shapes that those who gaze upon them suffer all manner of ill effects. A qlippoth can present itself as a standard action to assault the senses of all living creatures within 30 feet. The exact effects caused by a qlippoth's horrific appearance vary by the type of qlippoth. It attacks Will (attack bonus 1/2 the qlippoth's Hit Dice + the qlippoth's Charisma modifier), and a miss reduces or negates the effect. This ability is a mind-affecting gaze attack.

- [[rangoric-srd/monsters/abilities/Telepathy|Telepathy]].

- Except where otherwise noted, qlippoth speak Abyssal.

**Rakshasa Subtype**: A rakshasa is a lawful evil spirit born into the Material Plane. A shapechanger that can walk with ease among humanoids, a rakshasa’s true form has animalistic features and strangely jointed limbs. All rakshasas are native to the Material Plane. ^rakshasa

_Traits_: A rakshasa has the following traits (unless otherwise noted in a creature's entry).

- [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 feet.

- _[[rangoric-srd/monsters/abilities/Change Shape|Change Shape]] (Su)_: All rakshasas have the ability to change shape into any humanoid, as if using _[[rangoric-srd/spells/Alter Self|alter self]]_.

- _Detect Thoughts (Su)_: A rakshasa can _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_ as per the spell of the same name. This effect functions at CL 18th. A rakshasa can suppress or resume this ability as a free action. When a rakshasa uses this ability, it always functions as if it had spent 3 rounds concentrating and thus gains the maximum amount of information possible. This effect attacks Will, with an attack bonus equal to 1/2 the rakshasa’s HD + the rakshasa’s Charisma modifier.

- _Enhanced Defenses (Ex)_: All rakshasas have [[rangoric-srd/monsters/abilities/Damage Reduction|DR]] that can be penetrated by good and piercing weapons only. The amount of damage reduction varies according to the specific rakshasa. In addition, rakshasas are exceptionally resistant to magic, and possess [[rangoric-srd/monsters/abilities/Spell Resistance|SR]] equal to their CR + 15.

- _Master of Deception (Ex)_: All rakshasas gain a +4 ancestry bonus on [[rangoric-srd/skills/Deception|Deception]] checks and a +8 ancestry bonus on [[rangoric-srd/skills/Imitation|Imitation]] checks.

- _Spellcasting_: All but the least of rakshasas have some level of spellcasting ability, and can cast spells as [[rangoric-srd/classes/Sorcerer|sorcerers]]. The rakshasa’s caster level as a sorcerer depends on its type, but is generally equal to its CR – 3.

**Ratfolk Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Ratfolk|ratfolk]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^ratfolk

**Ray (Su or Sp)**: See [[rangoric-srd/monsters/abilities/Ray|ray]]. ^ray

**Regeneration (Ex)**: See [[rangoric-srd/monsters/abilities/Regeneration|regeneration]]. ^regeneration

**Reptilian Subtype**: These creatures are scaly and usually coldblooded. The reptilian subtype is only used to describe a set of humanoid races, not all animals and monsters that are truly reptiles. ^reptilian

**Resistance to Energy (Ex)**: See [[rangoric-srd/monsters/abilities/Resistance|resistance]]. ^resistance-to-energy

**Retyped Creatures**: Two older creature types are now subtypes. Read a stat block that still gives one of them as the newer type; the creature keeps its other subtypes. ^retyped

- _Elemental type_: an [[#^outsider|outsider]] with the [[#^elemental|elemental subtype]] (and its element’s subtype).

- _Giant type_: a [[#^humanoid|humanoid]] with the [[#^giant|giant subtype]].

A stat block worked out under the older type rules keeps the numbers it was worked out with (Hit Dice, base attack, defenses, feats and skill points).

**Sasquatch Subtype**: A humanoid subtype for [[rangoric-srd/monsters/Sasquatch|sasquatches]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^sasquatch

**Scent (Ex)**: See [[rangoric-srd/monsters/abilities/Scent|scent]]. ^scent

**Shapechanger Subtype**: A shapechanger has the supernatural ability to assume one or more alternate forms. Many magical effects allow some kind of shape shifting, and not every creature that can change shapes has the shapechanger subtype. ^shapechanger

_Traits_: A shapechanger possesses the following traits (unless otherwise noted in a creature’s entry).

- Proficient with its natural weapons, with simple weapons, and with any weapons mentioned in the creature’s description.

- Proficient with any armor mentioned in the creature’s description, as well as all lighter forms. If no form of armor is mentioned, the shapechanger is not proficient with armor. A shapechanger is proficient with shields if it is proficient with any type of armor.

**Skulk Subtype**: A humanoid subtype for [[rangoric-srd/monsters/Skulk|skulks]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^skulk

**Sonic Attacks (Su)**: See [[rangoric-srd/monsters/abilities/Sonic Attacks|sonic attacks]]. ^sonic-attacks

**Special Abilities**: A special ability is either extraordinary (Ex), spell-like (Sp), or supernatural (Su). The special abilities monsters share have a note each in `monsters/abilities`, listed in the [[rangoric-srd/monsters/abilities/Monster Abilities Index.base|Monster Abilities Index]]. ^special-abilities

_Extraordinary_: Extraordinary abilities are nonmagical, don’t become ineffective in an antimagic field, and are not subject to any effect that disrupts magic. Using an extraordinary ability is a free action unless otherwise noted.

_Spell-Like_: See [[rangoric-srd/monsters/abilities/Spell-Like Abilities|spell-like abilities]].

_Supernatural_: Supernatural abilities are magical and go away in an antimagic field but are not subject to spell resistance. Supernatural abilities cannot be dispelled. Using a supernatural ability is a standard action unless noted otherwise. Supernatural abilities may have a use limit or be usable at will, just like spell-like abilities. However, supernatural abilities do not provoke attacks of opportunity and never require Concentration checks. Unless otherwise noted, a supernatural ability has a caster level equal to the creature’s Hit Dice. The attack bonus (if any) of a supernatural ability is 1/2 the creature’s HD + the creature’s ability modifier (usually Charisma).

**Spell Immunity (Ex)**: See [[rangoric-srd/monsters/abilities/Spell Immunity|spell immunity]]. ^spell-immunity

**Spell Resistance (Ex)**: See [[rangoric-srd/monsters/abilities/Spell Resistance|spell resistance]]. ^SR

**Spells**: Sometimes a creature can cast arcane or divine spells just as a member of a spellcasting class can (and can activate magic items accordingly). Such creatures are subject to the same spellcasting rules that characters are, except as follows. ^spells

A spellcasting creature that lacks hands or arms can provide any somatic component a spell might require by moving its body. Such a creature also does need material components for its spells. The creature can cast the spell by either touching the required component (but not if the component is in another creature’s possession) or having the required component on its person. Sometimes spellcasting creatures utilize the Eschew Materials feat to avoid fussing with noncostly components.

A spellcasting creature is not actually a member of a class unless its entry says so, and it does not gain any class abilities. A creature with access to cleric spells must prepare them in the normal manner and receives domain spells if noted, but it does not receive domain granted powers unless it has at least one level in the cleric class.

**Strix Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Strix|strix]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^strix

**Summon (Sp)**: See [[rangoric-srd/monsters/abilities/Summon|summon]]. ^summon

**Swallow Whole (Ex)**: See [[rangoric-srd/monsters/abilities/Swallow Whole|swallow whole]]. ^swallow-whole

**Swarm Subtype**: A swarm is a collection of Fine, Diminutive, or Tiny creatures that acts as a single creature. A swarm has the characteristics of its type, except as noted here. A swarm has a single pool of Hit Dice and hit points, a single initiative modifier, a single speed, and a single Armor Class. A swarm has a single set of defenses, as a single creature. A single swarm occupies a square (if it is made up of nonflying creatures) or a cube (of flying creatures) 10 feet on a side, but its reach is 0 feet, like its component creatures. In order to attack, it moves into an opponent’s space, which provokes an attack of opportunity. It can occupy the same space as a creature of any size, since it crawls all over its prey. A swarm can move through squares occupied by enemies and vice versa without impediment, although the swarm provokes an attack of opportunity if it does so. A swarm can move through cracks or holes large enough for its component creatures. ^swarm

A swarm of Tiny creatures consists of 300 nonflying creatures or 1,000 flying creatures. A swarm of Diminutive creatures consists of 1,500 nonflying creatures or 5,000 flying creatures. A swarm of Fine creatures consists of 10,000 creatures, whether they are flying or not. Swarms of nonflying creatures include many more creatures than could normally fit in a 10-foot square based on their normal space, because creatures in a swarm are packed tightly together and generally crawl over each other and their prey when moving or attacking. Larger swarms are represented by multiples of single swarms. The area occupied by a large swarm is completely shapeable, though the swarm usually remains in contiguous squares.

_Traits_: A swarm has no clear front or back and no discernable anatomy, so it is not subject to critical hits or flanking. A swarm made up of Tiny creatures takes half damage from slashing and piercing weapons. A swarm composed of Fine or Diminutive creatures is immune to all weapon damage. Reducing a swarm to 0 hit points or lower causes it to break up, though damage taken until that point does not degrade its ability to attack or resist attack. Swarms are never staggered or reduced to a dying state by damage. Also, they cannot be tripped, grappled, or bull rushed (see [[rangoric-srd/combat/Combat Maneuvers|Combat Maneuvers]]), and they cannot grapple an opponent.

A swarm is immune to any spell or effect that targets a specific number of creatures (including single-target spells such as disintegrate), with the exception of mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects) if the swarm has an Intelligence score and a hive mind. A swarm takes half again as much damage (+50%) from spells or effects that affect an area, such as splash weapons and many evocation spells.

Swarms made up of Diminutive or Fine creatures are susceptible to high winds such as that created by a gust of wind spell. For purposes of determining the effects of wind on a swarm, treat the swarm as a creature of the same size as its constituent creatures. A swarm rendered unconscious by means of nonlethal damage becomes disorganized and dispersed, and does not reform until its hit points exceed its nonlethal damage.

**Swarm Attack**: Creatures with the swarm subtype don’t make standard melee attacks. Instead, they deal automatic damage to any creature whose space they occupy at the end of their move, with no attack roll needed. Swarm attacks are not subject to a miss chance for concealment or cover. A swarm’s statistics block has “swarm” in the Attack and Full Attack entries, with no attack bonus given. The amount of damage a swarm deals is based on its Hit Dice, as shown below. ^swarm-attack

| Swarm HD   | Swarm Base Damage |
| ---------- | ----------------- |
| 1–5        | 1d6               |
| 6–10       | 2d6               |
| 11–15      | 3d6               |
| 16–20      | 4d6               |
| 21 or more | 5d6               |

A swarm’s attacks are nonmagical, unless the swarm’s description states otherwise. Damage reduction sufficient to reduce a swarm attack’s damage to 0, being incorporeal, and other special abilities usually give a creature immunity (or at least resistance) to damage from a swarm. Some swarms also have acid, poison, blood drain, or other special attacks in addition to normal damage.

Swarms do not threaten creatures in their square, and do not make attacks of opportunity with their swarm attack. However, they distract foes whose squares they occupy, as described below.

_Distraction (Ex)_: Any living creature vulnerable to a swarm’s damage that begins its turn with a swarm in its square is attacked against Fortitude (attack bonus 1/2 swarm’s HD + swarm’s Con modifier; the exact bonus is given in a swarm’s description), and on a hit is nauseated for 1 round. Spellcasting or concentrating on spells within the area of a swarm requires a [[rangoric-srd/spells/Magic Overview#Concentration|Concentration]] check (DC 20 + spell level). Using skills that involve patience and concentration requires a DC 20 Concentration check.

**Telepathy (Su)**: See [[rangoric-srd/monsters/abilities/Telepathy|telepathy]]. ^telepathy

**Tengu Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Tengu|tengus]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^tengu

**Trample (Ex)**: See [[rangoric-srd/monsters/abilities/Trample|trample]]. ^trample

**Tremorsense (Ex)**: See [[rangoric-srd/monsters/abilities/Tremorsense|tremorsense]]. ^tremorsense

**Treasure**: This entry in a monster description describes how much wealth a creature owns. In most cases, a creature keeps valuables in its home or lair and has no treasure with it when it travels. Intelligent creatures that own useful, portable treasure (such as magic items) tend to carry and use these, leaving bulky items at home. Treasure can include coins, goods, and items. Creatures can have varying amounts of each, as follows. ^treasure

_Standard_: Refer to the treasure tables and roll d% once for each type of treasure (Coins, Goods, Items) on the Level section of the table that corresponds to the creature’s Challenge Rating (for groups of creatures, use the Encounter Level for the encounter instead). Some creatures have double, triple, or even quadruple standard treasure; in these cases, roll for each type of treasure two, three, or four times.

_None_: The creature collects no treasure of its own.

_Nonstandard_: Some creatures have quirks or habits that affect the types of treasure they collect. These creatures use the same

treasure tables, but with special adjustments.

_Fractional Coins_: Roll on the Coins column in the section corresponding to the creature’s Challenge Rating, but divide the result as indicated.

_% Goods or Items_: The creature has goods or items only some of the time. Before checking for goods or items, roll d% against the given percentage. On a success, make a normal roll on the appropriate Goods or Items column (which may still result in no goods or items).

_Double Goods or Items_: Roll twice on the appropriate Goods or Items column.

_Parenthetical Notes_: Some entries for goods or items include notes that limit the types of treasure a creature collects.

When a note includes the word “no,” it means the creature does not collect or cannot keep that thing. If a random roll generates such a result, treat the result as “none” instead.

When a note includes the word “only,” the creature goes out of its way to collect treasure of the indicated type. Treat all results from that column as the indicated type of treasure.

It’s sometimes necessary to reroll until the right sort of item appears.

**Turn Resistance (Ex)**: See [[rangoric-srd/monsters/abilities/Channel Resistance|channel resistance]]. ^turn-resistance

**Undead Type**: Undead are once-living creatures animated by spiritual or supernatural forces. ^undead

_Features_: An undead creature has the following features.

- d8 Hit Dice.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- Good Will saves.

- Skill points equal to 4 + Int modifier (minimum 1) per Hit Die, if the undead creature has an Intelligence score. Many undead are mindless; they gain no feats, and get skill points as [[#^mindless|mindless creatures]] do. Class skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Arcana|Arcana]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Imitation|Imitation]], [[rangoric-srd/skills/Intimidation|Intimidation]], [[rangoric-srd/skills/Mysticism|Mysticism]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], [[rangoric-srd/skills/Stealth|Stealth]], [[rangoric-srd/skills/Theology|Theology]].

_Traits_: An undead creature possesses the following traits (unless otherwise noted in a creature’s entry).

- No Constitution score. Undead use their Charisma score in place of their Constitution score when calculating hit points, Fortitude Defense, and any special ability that relies on Constitution (such as a breath weapon’s attack bonus).

- Darkvision out to 60 feet.

- Immunity to all mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects).

- Immunity to [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]], death effects, disease, paralysis, poison, sleep effects, and stunning.

- Not subject to nonlethal damage, ability drain, or energy drain. Immune to damage to its physical ability scores (Strength, Dexterity, and Constitution), as well as to fatigue and exhaustion effects.

- Cannot heal damage on its own if it has no Intelligence score, although it can be healed. Negative energy (such as an inflict spell) can heal undead creatures. The fast healing special quality works regardless of the creature’s Intelligence score.

- Immunity to any effect that attacks Fortitude (unless the effect also works on objects or is harmless).

- Uses its Charisma modifier for [[rangoric-srd/spells/Magic Overview#Concentration|Concentration]] checks.

- Not at risk of death from massive damage, but when reduced to 0 hit points or less, it is immediately destroyed.

- Not affected by raise dead and reincarnate spells or abilities. Resurrection and true resurrection can affect undead creatures. These spells turn undead creatures back into the living creatures they were before becoming undead.

- Proficient with its natural weapons, all simple weapons, and any weapons mentioned in its entry.

- Proficient with whatever type of armor (light, medium, or heavy) it is described as wearing, as well as all lighter types. Undead not indicated as wearing armor are not proficient with armor. Undead are proficient with shields if they are proficient with any form of armor.

- Undead do not breathe, eat, or sleep.

**Vanara Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Vanara|vanaras]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^vanara

**Vermin Type**: This type includes insects, arachnids, other arthropods, worms, and similar invertebrates. ^vermin

_Features_: Vermin have the following features.

- d8 Hit Dice.

- Base attack bonus equal to 3/4 total Hit Dice (medium progression).

- Good Fortitude saves.

- Skill points equal to 2 + Int modifier (minimum 1) per Hit Die, if the vermin has an Intelligence score. Most vermin are mindless; they gain no feats, and get skill points as [[#^mindless|mindless creatures]] do. Vermin have no class skills.

_Traits_: Vermin possess the following traits (unless otherwise noted in a creature’s entry).

- Mindless: No Intelligence score, and immunity to all mind-affecting effects (charms, compulsions, phantasms, patterns, and morale effects). A vermin-like creature with an Intelligence score is usually either an animal or a magical beast, depending on its other abilities.

- Darkvision out to 60 feet.

- Proficient with their natural weapons only.

- Proficient with no armor.

- Vermin breathe, eat, and sleep.

**Vishkanya Subtype**: A humanoid subtype for [[rangoric-srd/ancestries/Vishkanya|vishkanyas]]. It has no rules of its own; rules that name it, such as an ancestry hatred, use it. ^vishkanya

**Vulnerability to Energy**: See [[rangoric-srd/monsters/abilities/Vulnerabilities|vulnerabilities]]. ^vulnerability-to-energy

**Water Subtype**: This subtype usually is used for elementals and outsiders with a connection to the Elemental Plane of Water. Creatures with the water subtype always have swim speeds and can move in water without making Athletics checks to swim. A water creature can breathe underwater and usually can breathe air as well. ^water

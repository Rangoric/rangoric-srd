---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: channel-positive-energy
    name: "Channel Positive Energy"
    tags: [channel-energy-kind, channel-energy-kind/positive, abstract]
    scalars:
      - id: uses-spent
  - id: channel-negative-energy
    name: "Channel Negative Energy"
    tags: [channel-energy-kind, channel-energy-kind/negative, abstract]
    scalars:
      - id: uses-spent
  - id: query-channel-energy
    name: "Channel Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: channel-energy-kind
  - id: query-channel-positive-energy
    name: "Channel Positive Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: channel-energy-kind/positive
  - id: query-channel-negative-energy
    name: "Channel Negative Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: channel-energy-kind/negative
  - id: query-channel-undead
    name: "Undead to Channeled Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/undead
      - count-cards-by-template: negative-energy-affinity
  - id: query-channel-living
    name: "Living to Channeled Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/undead
      - count-cards-by-template: negative-energy-affinity
      - count-cards-by-tags: creature-type/construct
      - multiply: -1
      - add: 1
      - at-least: 0
  - id: attack-form-two-weapon # chosen with the round's first attack, whichever hand makes it: the full action, and the two-weapon penalties on it (Two-Weapon Fighting)
    name: "Fight with Two Weapons"
    tags: [attack-form]
    action-type: full
    action-tags: starts-full-attack
    effects:
      - on: Fighting With Two Weapons # this attack is made in a two-weapon round (query-weapon-two-weapon-round)
        type: base
        magnitude: 1
        for: self
      - on: Attack # the primary hand's penalty
        type: penalty
        magnitude: -6
        for: self
        for-query: query-weapon-two-weapon-primary
      - on: Attack # the off hand's
        type: penalty
        magnitude: -10
        for: self
        for-query: query-weapon-off-hand
      - on: Attack # a light off-hand weapon takes 2 off the off hand's
        type: untyped
        magnitude: 2
        for: self
        for-query: query-weapon-off-hand-light
      - on: Attack Barred # a weapon that can't make full attacks (the pike at full reach)
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-no-full-attack
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: two-weapon-fighting-active
        maximum: 0
    recoil:
      - add-card: two-weapon-fighting-active
        deck: buffs
  - id: attack-form-light-off-hand # beside Fight with Two Weapons, when the off-hand weapon will be light: 2 off the primary hand's penalty
    name: "Light Off-Hand Weapon"
    tags: [attack-form]
    action-tags: starts-full-attack
    effects:
      - on: Attack
        type: untyped
        magnitude: 2
        for: self
        for-query: query-weapon-two-weapon-primary
      - on: Attack Barred # alone, it bars every attack: it is an addition to Fight with Two Weapons
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-two-weapon-round
      - on: Attack Barred # an off-hand first attack must then be light
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-off-hand-not-light
    recoil:
      - add-card: light-off-hand-active
        deck: buffs
  - id: attack-form-double-as-one # beside Fight with Two Weapons, when the primary attacks use a double weapon in both hands and the off-hand attack takes no hand: it keeps Strength and a half
    name: "Double Weapon as One"
    tags: [attack-form]
    action-tags: starts-full-attack
    effects:
      - on: Double As One
        type: base
        magnitude: 1
        for: self
      - on: Attack Barred # alone, it bars every attack: it is an addition to Fight with Two Weapons
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-two-weapon-round
      - on: Attack Barred # the off hand is then not the double weapon's other end
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-off-hand-double
    recoil:
      - add-card: double-as-one-active
        deck: buffs
  - id: attack-form-no-hand-off-hand # beside Fight with Two Weapons, with a weapon in each hand and a buckler or contoured shield on: the off-hand attack will be one no hand makes, so the weapon in the shield's hand keeps paying for the shield (equipment/armor/Buckler)
    name: "Off-Hand Kick or Armor Spikes"
    tags: [attack-form]
    action-tags: starts-full-attack
    effects:
      - on: No-Hand Off Hand
        type: base
        magnitude: 1
        for: self
      - on: Attack Barred # alone, it bars every attack: it is an addition to Fight with Two Weapons
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-two-weapon-round
      - on: Attack Barred # an off-hand first attack must then be one no hand makes
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-off-hand-uses-hand
    actor-prerequisites:
      - query: query-weapon-in-each-hand-beside-shield # nobody else has anything to say
        minimum: 1
  - id: two-weapon-fighting-active # until the fighter's next round: -6 on every attack but the off hand's, which takes -10, 2 less for a light off-hand weapon
    name: "Two-Weapon Fighting (active)"
    tags: [buff, unique]
    effects:
      - on: Attack
        type: penalty
        magnitude: -6
        for-query: query-weapon-two-weapon-primary
      - on: Attack
        type: penalty
        magnitude: -10
        for-query: query-weapon-off-hand
      - on: Attack
        type: untyped
        magnitude: 2
        for-query: query-weapon-off-hand-light
      - on: Attack Barred # a weapon that can't make full attacks (the pike at full reach)
        type: base
        magnitude: 1
        for-query: query-weapon-no-full-attack
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: light-off-hand-active # until the fighter's next round: the off-hand weapon is light, as chosen
    name: "Light Off-Hand Weapon (active)"
    tags: [buff, unique]
    effects:
      - on: Attack
        type: untyped
        magnitude: 2
        for-query: query-weapon-two-weapon-primary
      - on: Attack Barred
        type: base
        magnitude: 1
        for-query: query-weapon-off-hand-not-light
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: double-as-one-active # until the fighter's next round: the double weapon is one weapon with a no-hand off-hand attack
    name: "Double Weapon as One (active)"
    tags: [buff, unique]
    effects:
      - on: Attack Barred
        type: base
        magnitude: 1
        for-query: query-weapon-off-hand-double
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: no-hand-off-hand-active # until the fighter's next round: every off-hand attack is one no hand makes; left by the round's first attack (combat/Combat Actions), which named it or was one
    name: "Off-Hand Kick or Armor Spikes (active)"
    tags: [buff, unique]
    effects:
      - on: Attack Barred
        type: base
        magnitude: 1
        for-query: query-weapon-off-hand-uses-hand
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: held-off-hand-active # until the fighter's next round: the off-hand weapon is the other one held, so no kick or armor spikes; left by a first attack that named nothing (combat/Combat Actions)
    name: "Off-Hand Weapon in Hand (active)"
    tags: [buff, unique]
    effects:
      - on: Attack Barred
        type: base
        magnitude: 1
        for-query: query-weapon-off-hand-no-hand
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: action-off-hand-attack-steps # what an off-hand attack is: an attack made in a two-weapon round with a weapon that is in an off hand; the base of every off-hand attack card
    base: action-attack-steps
    tags: [abstract, full-attack]
    action-type: full
    effects:
      - on: Off-Hand
        type: base
        magnitude: 1
        for: self
      - on: Attack Barred # only in a two-weapon round: Two-Weapon Fighting (active) is on, or Fight with Two Weapons is named with this attack
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-two-weapon-round
      - on: Attack Barred # a weapon held in two hands isn't in an off hand, but a double weapon's other end is
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-held-two-handed-not-double
      - on: Attack Barred # a glove on the hand that wields the only weapon is no second weapon, nor one beside a two-handed grip
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-worn-no-second-hand
  - id: action-off-hand-attack # the one off-hand attack a full attack may start with ("you can strike with either weapon first")
    base: action-off-hand-attack-steps
    name: "Two-Weapon Fighting: Off-Hand Attack"
    tags: [starts-full-attack, first-attack]
  - id: query-weapon-off-hand # 1 for an attack made through an off-hand attack card
    name: "Off-Hand"
    tags: [query]
    steps:
      - add-value: Off-Hand
        best-of: [base]
      - at-most: 1
  - id: query-weapon-two-weapon-round # 1 for an attack made in a two-weapon round: Fight with Two Weapons' own, or while Two-Weapon Fighting (active) is on
    name: "Two-Weapon Round"
    tags: [query]
    steps:
      - add-value: Fighting With Two Weapons
        best-of: [base]
      - add-query: query-card-by-id
        query-params:
          id: two-weapon-fighting-active
      - at-most: 1
  - id: query-weapon-not-two-weapon-round # 1 for an attack made outside a two-weapon round
    name: "Not a Two-Weapon Round"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-two-weapon-round
  - id: query-weapon-two-weapon-primary # 1 for an attack made in a two-weapon round with the primary hand
    name: "Primary Hand in a Two-Weapon Round"
    tags: [query]
    steps:
      - add-query: query-weapon-two-weapon-round
      - subtract-query: query-weapon-off-hand
      - multiply-query: query-weapon-not-natural
      - subtract-query: query-maneuver-without-weapon # no hand makes it (combat/Combat Maneuvers)
      - at-least: 0
  - id: query-weapon-off-hand-light # 1 for an off-hand attack with a light weapon: light for its wielder (an unarmed strike always is), a double weapon's other end, a dart or shuriken
    name: "Off-Hand Weapon Is Light"
    tags: [query]
    steps:
      - add-query: query-weapon-light
      - count-subject-tags: double
      - count-subject-tags: two-weapon-light
      - at-most: 1
      - multiply-query: query-weapon-off-hand
  - id: query-weapon-off-hand-not-light # 1 for an off-hand attack with a weapon that isn't light
    name: "Off-Hand Weapon Isn't Light"
    tags: [query]
    steps:
      - add-query: query-weapon-off-hand
      - subtract-query: query-weapon-off-hand-light
      - at-least: 0
  - id: query-weapon-held-two-handed-not-double # 1 for a weapon held in two hands that isn't a double weapon
    name: "Held in Two Hands, Not Double"
    tags: [query]
    steps:
      - count-subject-tags: double
      - multiply: -1
      - add-query: query-weapon-held-two-handed
      - at-least: 0
  - id: query-weapon-worn-no-second-hand # 1 for an attack with a weapon worn on the hand while no worn weapon is on a free hand and fewer than two weapons are held
    name: "Worn Weapon with No Second Hand"
    tags: [query]
    steps:
      - count-cards-by-tags: [weapon, held]
      - subtract: 1
      - at-least: 0
      - add-query: query-worn-weapons-free # equipment/Equipment Weapons
      - at-most: 1
      - multiply: -1
      - add: 1
      - multiply-query: query-weapon-has-tag
        query-params:
          tag: worn-on-hand
  - id: query-weapon-double-as-one # 1 for an attack made with Double Weapon as One: its own, or while its state is on
    name: "Double Weapon as One"
    tags: [query]
    steps:
      - add-value: Double As One
        best-of: [base]
      - add-query: query-card-by-id
        query-params:
          id: double-as-one-active
      - at-most: 1
  - id: query-weapon-off-hand-double # 1 for an off-hand attack with a double weapon
    name: "Off Hand Is a Double Weapon"
    tags: [query]
    steps:
      - count-subject-tags: double
      - multiply-query: query-weapon-off-hand
  - id: query-weapon-off-hand-no-hand # 1 for an off-hand attack no hand makes: an unarmed strike, armor spikes or a weapon worn off the hands (a boulder helmet, a sea-knife), not a held weapon, one worn on the hand, a shield bash or a weapon fitted to a shield
    name: "Off-Hand Attack with No Hand"
    tags: [query]
    steps:
      - count-subject-tags: held
      - count-subject-tags: worn-on-hand
      - count-subject-tags: shield
      - at-most: 1
      - multiply: -1
      - add-query: query-weapon-off-hand
      - at-least: 0
  - id: query-weapon-off-hand-uses-hand # 1 for any other off-hand attack
    name: "Off-Hand Attack with a Hand"
    tags: [query]
    steps:
      - add-query: query-weapon-off-hand
      - subtract-query: query-weapon-off-hand-no-hand
  - id: query-weapon-no-hand-round # 1 for an attack made with Off-Hand Kick or Armor Spikes: its own, or while its state is on
    name: "No-Hand Off Hand"
    tags: [query]
    steps:
      - add-value: No-Hand Off Hand
        best-of: [base]
      - add-query: query-card-by-id
        query-params:
          id: no-hand-off-hand-active
      - at-most: 1
  - id: query-weapon-opens-no-hand-round # 1 for the first attack of a two-weapon round that names Off-Hand Kick or Armor Spikes, or is one
    name: "Opens a No-Hand Round"
    tags: [query]
    steps:
      - add-value: Fighting With Two Weapons
        best-of: [base]
      - multiply-query: query-weapon-off-hand-no-hand
      - multiply-query: query-weapon-in-each-hand-beside-shield
      - add-value: No-Hand Off Hand
        best-of: [base]
      - at-most: 1
  - id: query-weapon-opens-held-round # 1 for the first attack of a two-weapon round with a weapon in each hand beside a buckler or contoured shield, when it says nothing of a kick or armor spikes
    name: "Opens a Round with an Off-Hand Weapon in Hand"
    tags: [query]
    steps:
      - add-value: Fighting With Two Weapons
        best-of: [base]
      - multiply-query: query-weapon-in-each-hand-beside-shield
      - subtract-query: query-weapon-opens-no-hand-round
      - at-least: 0
  - id: query-weapon-two-weapon-double # 1 for a double weapon in a two-weapon round that isn't one weapon: neither end is wielded two-handed
    name: "Double Weapon as Two"
    tags: [query]
    steps:
      - count-subject-tags: double
      - multiply-query: query-weapon-two-weapon-round
      - subtract-query: query-weapon-double-as-one
      - at-least: 0
  - id: action-feint # Improved Feint's takes a move action instead (feats/Improved Feint)
    name: "Feint"
    tags: [action]
    action-type: standard
    target: other
    target-prerequisites:
      - query: query-intelligence # "Against a nonintelligent creature, it's impossible"
        minimum: 1
    do:
      - id: feint
        attack-defense: query-feint-dc
        attack-query: query-feint
    apply:
      - add-card: feinted
        deck: penalties
        on-hit: feint
  - id: feinted # on the foe, until the feinter's next melee attack on him (every attack action's last Apply step removes it) or the end of the feinter's next turn
    name: "Feinted"
    tags: [penalty] # not unique: two characters may feint at one foe, each for his own attack
    effects:
      - on: Loses Dexterity Bonus
        type: base
        magnitude: 1
        for-maker: true
        for-query: query-weapon-melee-not-maneuver
    scalars:
      - id: duration-remaining
        start: 1 # "on or before your next turn": held at 0 through it
    ends-at: turn-end
    each-round:
      - count-down: duration-remaining
  - id: query-feint # the Deception check to feint, less what the foe's nature takes off it
    name: "Feint"
    tags: [query]
    steps:
      - add-query: query-skill-deception
      - subtract-opponent-query: query-feint-penalty
  - id: query-feint-penalty # asked of the foe: 8 with animal Intelligence, in place of the 4 for a nonhumanoid
    name: "Feint Penalty"
    tags: [query]
    steps:
      - add-query: query-is-creature
        query-params:
          kind: creature-type/humanoid
      - multiply: -1
      - add: 1
      - add-query: query-animal-intelligence
      - add-query: query-animal-intelligence
      - at-most: 2
      - multiply: 4
  - id: query-animal-intelligence # 1 with an Intelligence score of 1 or 2
    name: "Animal Intelligence"
    tags: [query]
    steps:
      - add-query: query-intelligence
      - multiply: -1
      - add: 3
      - at-least: 0
      - multiply-query: query-intelligence # 0 without a score
      - at-most: 1
  - id: query-feint-dc # asked of the foe
    name: "Feint DC"
    tags: [query]
    steps:
      - add: 10
      - add-query: query-base-attack-bonus
      - add-query: query-wisdom-modifier
      - add-query: query-feint-dc-sense-motive
  - id: query-feint-dc-sense-motive # how much higher the DC is for a foe trained in Sense Motive: what his bonus has over his base attack bonus and Wisdom modifier
    name: "Feint DC from Sense Motive"
    tags: [query]
    steps:
      - add-query: query-skill-sense-motive
      - subtract-query: query-base-attack-bonus
      - subtract-query: query-wisdom-modifier
      - at-least: 0
      - multiply-query: query-skill-sense-motive-trained
  - id: action-charge # straight at a foe and one melee attack; whom he can charge, and how far he goes, an encounter with positions says
    base: action-attack-steps
    name: "Charge"
    tags: [charge, first-attack] # a round's only attack: no later one follows, and nothing that needs a full attack goes with it
    action-type: full
    moves: query-charge-distance
    # At least 10 feet, straight toward the foe, to the closest space he can attack from. A clear path with nothing that
    # blocks or slows him, line of sight when his turn starts and no 5-foot step that round are the game's. So is the
    # order: it moves him, settles what the move provokes, then takes this action (Card Frontmatter, Actions).
    effects:
      - on: Attack
        type: untyped
        magnitude: 2
        for: self
      - on: Attack Barred # "a single melee attack"
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-melee
      - on: Charging # this attack is a charge's (query-weapon-charging)
        type: base
        magnitude: 1
        for: self
    actor-prerequisites:
      - query: query-can-charge
        minimum: 1
  - id: action-restricted-charge
    base: action-charge
    name: "Charge (Restricted)"
    action-type: standard
    moves: query-sprinting-speed
    # For a turn limited to a single action (staggered, disabled, a surprise round), the game's to know: up to the
    # character's sprinting speed, never beside a normal turn's standard action, and with no weapon drawn on the way but
    # by Quick Draw's own action.
  - id: charging # left by a charge's attack, hit or miss, until the charger's next turn: -2 to AC
    name: "Charging"
    tags: [penalty, unique]
    on: AC
    type: penalty
    magnitude: -2
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-charge-distance # "up to double your speed"
    name: "Charge Distance"
    tags: [query]
    steps:
      - add-query: query-sprinting-speed
      - multiply: 2
  - id: query-can-charge # 0 while a card says the character can't run (fatigued, exhausted, entangled, blinded, prone, resting after a run) or he is overloaded, else 1
    name: "Can Charge"
    tags: [query]
    steps:
      - add-query: query-can-run
      - multiply-query: query-not-overloaded
  - id: query-weapon-charging # 1 for an attack made as part of a charge
    name: "Charging"
    tags: [query]
    steps:
      - add-value: Charging
        best-of: [base]
      - at-most: 1
---

## Combat

### Special Attacks

**Table: Special Attacks**

| Special Attack                                                    | Brief Description                                                                      |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| [[#Aid Another\|Aid another]]                                     | Grant an ally a +2 bonus on attacks or AC                                              |
| [[rangoric-srd/combat/Combat Maneuvers#Bull Rush\|Bull rush]]     | Push an opponent back 5 feet or more (combat maneuver)                                 |
| [[#Charge\|Charge]]                                               | Move up to twice your speed and attack with +2 bonus                                   |
| [[rangoric-srd/combat/Combat Maneuvers#Disarm\|Disarm]]           | Make an opponent drop what it’s holding (combat maneuver)                              |
| [[rangoric-srd/combat/Combat Maneuvers#Dirty Trick\|Dirty trick]] | Blind, dazzle, deafen, entangle, shake or sicken an opponent briefly (combat maneuver) |
| [[rangoric-srd/combat/Combat Maneuvers#Drag\|Drag]]               | Pull an opponent along behind you (combat maneuver)                                    |
| [[#Feint\|Feint]]                                                 | Negate your opponent’s Dex bonus to AC                                                 |
| [[rangoric-srd/combat/Combat Maneuvers#Grapple\|Grapple]]         | Hold an opponent (combat maneuver)                                                     |
| [[#Mounted Combat\|Mounted Combat]]                               | Fight while riding a mount.                                                            |
| [[rangoric-srd/combat/Combat Maneuvers#Overrun\|Overrun]]         | Move through an opponent’s space (combat maneuver)                                     |
| [[rangoric-srd/combat/Combat Maneuvers#Reposition\|Reposition]]   | Move an opponent within your reach (combat maneuver)                                   |
| [[rangoric-srd/combat/Combat Maneuvers#Steal\|Steal]]             | Take an item an opponent isn’t holding (combat maneuver)                               |
| [[rangoric-srd/combat/Combat Maneuvers#Sunder\|Sunder]]           | Damage an item an opponent holds or wears (combat maneuver)                            |
| [[#Throw Splash Weapon\|Throw splash weapon]]                     | Throw container of dangerous liquid at target                                          |
| [[rangoric-srd/combat/Combat Maneuvers#Trip\|Trip]]               | Knock an opponent prone (combat maneuver)                                              |
| [[#Channel Energy\|Channel energy]]                               | Release positive (or negative) energy in a burst that heals or harms                   |
| [[#Two-Weapon Fighting\|Two-weapon fighting]]                     | Fight with a weapon in each hand                                                       |

##### Aid Another

In melee combat, you can help a friend attack or defend by distracting or interfering with an opponent. If you’re in position to make a melee attack on an opponent that is engaging a friend in melee combat, you can attempt to aid your friend as a standard action. You make an attack roll against AC 10. If you succeed, your friend gains either a +2 bonus on his next attack roll against that opponent or a +2 bonus to AC against that opponent’s next attack (your choice), as long as that attack comes before the beginning of your next turn. Multiple characters can aid the same friend, and similar bonuses stack.

You can also use this standard action to help a friend in other ways, such as when he is affected by a spell, or to assist another character’s skill check.

##### Bull Rush

A bull rush is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|Bull Rush]].

##### Charge

Charging is a special full action that allows you to move up to twice your speed and attack during the action. However, it carries tight restrictions on how you can move.

**Movement During a Charge**: You must move before your attack, not after. You must move at least 10 feet (2 squares) and may move up to double your speed directly toward the designated opponent. You must have a clear path toward the opponent, and nothing can hinder your movement (such as difficult terrain or obstacles). Here’s what it means to have a clear path. First, you must move to the closest space from which you can attack the opponent. (If this space is occupied or otherwise blocked, you can’t charge.) Second, if any line from your starting space to the ending space passes through a square that blocks movement, slows movement, or contains a creature (even an ally), you can’t charge. (Helpless creatures don’t stop a charge.)

If you don’t have line of sight to the opponent at the start of your turn, you can’t charge that opponent.

You can’t take a 5-foot step in the same round as a charge.

If you move a distance equal to your speed or less, you can also draw a weapon during a charge attack if your base attack bonus is at least +1.

If you are able to take only a standard action on your turn, you can still charge, but you are only allowed to move up to your speed (instead of up to double your speed) and you cannot draw a weapon unless you possess the [[rangoric-srd/feats/Quick Draw|Quick Draw]] feat. You can’t use this option unless you are restricted to taking only a standard action on your turn.

**Attacking on a Charge**: After moving, you may make a single melee attack. You get a +2 bonus on the attack roll. and take a –2 penalty to your AC until the start of your next turn.

You can make a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] in place of the attack, or an [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]] as part of the charge.

Even if you have extra attacks, such as from having a high enough base attack bonus or from using multiple weapons, you only get to make one attack during a charge.

**Lances and Charge Attacks**: A lance deals double damage if employed by a mounted character in a charge.

Weapons Readied against a Charge: Spears, tridents, and certain other piercing weapons deal double damage when readied (set) and used against a charging character.

##### Disarm

A disarm is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Disarm|Disarm]].

##### Feint

Feinting is a standard action. You can feint only an opponent you are [[rangoric-srd/combat/Combat Actions#^shooting-or-throwing-into-melee|in melee]] with. To feint, make a [[rangoric-srd/skills/Deception|Deception]] check. The DC of this check is equal to 10 + your opponent’s base attack bonus + your opponent’s Wisdom modifier. If your opponent is trained in [[rangoric-srd/skills/Sense Motive|Sense Motive]], the DC is instead equal to 10 + your opponent’s Sense Motive bonus, if higher. If your check succeeds, the next melee attack you make against the target does not allow him to use his Dexterity bonus to AC (if any). This attack must be made on or before your next turn.

When feinting in this way against a nonhumanoid you take a –4 penalty. Against a creature of animal Intelligence (1 or 2), you take a –8 penalty. Against a nonintelligent creature, it’s impossible.

Feinting in combat does not provoke attacks of opportunity.

**Feinting as a Move Action**: With the [[rangoric-srd/feats/Improved Feint|Improved Feint]] feat, you can attempt a feint as a move action instead of as a standard action.

##### Grapple

A grapple is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Grapple|Grapple]].

##### Mounted Combat

**Horses in Combat**: Warhorses and warponies can serve readily as combat steeds. Mounts that do not possess combat training, however, are frightened by combat. If you don’t dismount, you must make a DC 20 Animal Handling check each round as a move action to control such a mount. If you succeed, you can perform a standard action after the move action. If you fail, the move action becomes a full action and you can’t do anything else until your next turn.

Your mount acts on your initiative count as you direct it. You move at its speed, but the mount uses its action to move.

A horse (not a pony) is a Large creature and thus takes up a space 10 feet (2 squares) across. For simplicity, assume that you share your mount’s space during combat.

**Combat while Mounted**: With a DC 5 Animal Handling check, you can guide your mount with your knees so as to use both hands to attack or defend yourself. This is a free action.

When you attack a creature smaller than your mount that is on foot, you get the +1 bonus on melee attacks for being on higher ground. If your mount moves more than 5 feet, you can only make a single melee attack. Essentially, you have to wait until the mount gets to your enemy before attacking, so you can’t make a full attack. Even at your mount’s full speed, you don’t take any penalty on melee attacks while mounted.

If your mount charges, you also take the AC penalty associated with a charge. If you make an attack at the end of the charge, you receive the bonus gained from the charge. When charging on horseback, you deal double damage with a lance (see [[#Charge|Charge]]).

You can use ranged weapons while your mount is taking a double move, but at a –4 penalty on the attack roll. You can use ranged weapons while your mount is running (quadruple speed), at a –8 penalty. In either case, you make the attack roll when your mount has completed half its movement. You can make a full attack with a ranged weapon while your mount is moving. Likewise, you can take move actions normally

**Casting Spells while Mounted**: You can cast a spell normally if your mount moves up to a normal move (its speed) either before or after you cast. If you have your mount move both before and after you cast a spell, then you’re casting the spell while the mount is moving, and you have to make a Concentration check due to the vigorous motion (DC 10 + spell level) or lose the spell. If the mount is running (quadruple speed), you can cast a spell when your mount has moved up to twice its speed, but your Concentration check is more difficult due to the violent motion (DC 15 + spell level).

**If Your Mount Falls in Battle**: If your mount falls, you have to succeed on a DC 15 Animal Handling check to make a soft fall and take no damage. If the check fails, you take 1d6 points of damage.

**If You Are Dropped**: If you are knocked unconscious, you have a 50% chance to stay in the saddle (or 75% if you’re in a military saddle). Otherwise you fall and take 1d6 points of damage. Without you to guide it, your mount avoids combat.

##### Overrun

An overrun is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Overrun|Overrun]].

##### Sunder

A sunder is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Sunder|Sunder]].

##### Throw Splash Weapon

A splash weapon is a ranged weapon that breaks on impact, splashing or scattering its contents over its target and nearby creatures or objects. To attack with a splash weapon, make a ranged touch attack against the target. Thrown weapons require no weapon proficiency, so you don’t take the –4 nonproficiency penalty. A hit deals direct hit damage to the target, and splash damage to all creatures within 5 feet of the target. If the target is Large or larger, you choose one of its squares and the splash damage affects creatures within 5 feet of that square. Only the target (or a creature in the targeted square) can take precision-based damage (such as sneak attack) from a splash weapon; if you don’t target a creature, or no one is in the targeted square, the splash weapon deals no precision-based damage.

You can instead target a specific grid intersection. Treat this as a ranged attack against AC 5. However, if you target a grid intersection, creatures in all adjacent squares are dealt the splash damage, and the direct hit damage is not dealt to any creature. (You can’t target a grid intersection occupied by a creature, such as a Large or larger creature; in this case, you’re aiming at the creature.)

If you miss the target (whether aiming at a creature or a grid intersection), roll 1d8. This determines the misdirection of the throw, with 1 falling short (off-target in a straight line toward the thrower) and 2 through 8 counting clockwise around the grid intersection or target creature. Then, count a number of squares in the indicated direction equal to the range increment of the throw.

After you determine where the weapon landed, it deals splash damage to all creatures in that square and in all adjacent squares.

##### Trip

A trip is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Trip|Trip]].

##### Channel Energy

Some characters can release a wave of energy by channeling the power of their faith through a holy (or unholy) symbol. This energy can be used to cause or heal damage, depending on the type of energy channeled and the creatures targeted. Each class that grants channel energy says how many times per day it can be used and the character’s level for channeling (an effective cleric level).

**Positive and Negative Energy**: Positive energy can deal damage to undead creatures or heal living creatures. Negative energy can deal damage to living creatures or heal undead creatures. A class that grants channel energy says which kind a character channels.

**Effect**: Channeling energy causes a burst that affects all creatures of one type (either undead or living) in a 30-foot radius centered on the channeler. The amount of damage dealt or healed is equal to 1d6 points of damage plus 1d6 points of damage for every two effective cleric levels beyond 1st (2d6 at 3rd, 3d6 at 5th, and so on). Channeled energy attacks the Will of each creature it damages, and a miss halves the damage. Its attack bonus is equal to 1/2 the channeler’s effective cleric level + the channeler’s Charisma modifier. Creatures healed by channeled energy cannot exceed their maximum hit point total—all excess healing is lost. Channeling energy is a standard action that does not provoke an attack of opportunity. The channeler can choose whether or not to include herself in this effect, and must be able to present her holy symbol to use this ability.

**Turning and Commanding Undead**: Channel energy alone doesn't turn or command undead. Instead of a burst, the [[rangoric-srd/feats/Turn Undead|Turn Undead]] and [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feats each spend one use of channel energy to turn or command undead, and so does any other power to turn or command creatures (such as a domain's). Anything that grants extra turning attempts (such as the [[rangoric-srd/feats/Extra Channel|Extra Channel]] feat) grants that many extra uses of channel energy, and anything that spends turning attempts (such as the Divine Might feat) spends uses of channel energy. ^channel-energy

##### Two-Weapon Fighting

If you wield a second weapon in your off hand, you can get one extra attack per round with that weapon. You suffer a –6 penalty with your regular attack or attacks with your primary hand and a –10 penalty to the attack with your off hand when you fight this way. You can reduce these penalties in two ways:

- If your off-hand weapon is light, the penalties are reduced by 2 each. (An unarmed strike is always considered light.)

- The Two-Weapon Fighting feat lessens the primary hand penalty by 2, and the off-hand penalty by 6.

  Table: Two-Weapon Fighting Penalties summarizes the interaction of all these factors.

**Table: Two-Weapon Fighting Penalties**

| Circumstances                                         | Primary Hand | Off Hand |
| ----------------------------------------------------- | ------------ | -------- |
| Normal penalties                                      | –6           | –10      |
| Off-hand weapon is light                              | –4           | –8       |
| Two-Weapon Fighting feat                              | –4           | –4       |
| Off-hand weapon is light and Two-Weapon Fighting feat | –2           | –2       |

**Double Weapons**: You can use a double weapon to make an extra attack with the off-hand end of the weapon as if you were fighting with two weapons. The penalties apply as if the off-hand end of the weapon were a light weapon.

**Thrown Weapons**: The same rules apply when you throw a weapon from each hand. Treat a dart or shuriken as a light weapon when used in this manner, and treat a bolas, javelin, net, or sling as a one-handed weapon.

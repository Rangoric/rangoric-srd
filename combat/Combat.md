---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-hit-points
    name: "Hit Points"
    tags: [query]
    steps:
      - add-value: Hit Points
        sum-of: [hit-dice, untyped, penalty]
      - add-query: query-constitution-hit-points
      - add-query: query-toughness-hit-points # feats/Toughness
      - add-query: query-negative-level-hit-points
  - id: query-constitution-hit-points
    name: "Hit Points from Constitution"
    tags: [query]
    steps:
      - count-cards-by-tags: hit-die
      - multiply-query: query-constitution-modifier
  - id: query-current-hit-points
    name: "Current Hit Points"
    tags: [query]
    steps:
      - add-query: query-hit-points
      - subtract-scalar: damage
      - add-query: query-temporary-hit-points # combat/Injury and Death
  - id: base-armor-class
    name: "Base Armor Class"
    of: AC
    type: base
    magnitude: 10
  - id: query-armor
    name: "Armor"
    tags: [query]
    steps:
      - add-value: Armor
        best-of: [base, enhancement]
        sum-of: [untyped, penalty]
  - id: query-shield
    name: "Shield"
    tags: [query]
    steps:
      - add-value: Shield
        best-of: [base, enhancement]
        sum-of: [untyped, penalty]
  - id: query-ac
    name: "AC"
    tags: [query]
    steps:
      - add-query: query-armor
      - add-query: query-shield
      - add-value: AC
        best-of: [base, natural-armor, deflection, insight, luck, morale, profane, sacred, stumbling-bash, blinded, stunned, cowering]
        sum-of: [circumstance, dodge, untyped, penalty]
      - add-query: query-dexterity-modifier
      - add-query: query-size-modifier
      - add-query: query-dodge-in-light-or-no-armor
      - add-query: query-monk-ac-bonus
      - add-query: query-defensive-instinct
      - add-query: query-defensive-instinct-nonmetal-ac
      - subtract-query: query-helpless-against-melee
      - subtract-query: query-ac-lost-dexterity-and-dodge
  - id: query-ac-touch
    name: "Touch AC"
    tags: [query]
    steps:
      - add-value: AC
        best-of: [base, deflection, insight, luck, morale, profane, sacred, stumbling-bash, blinded, stunned, cowering]
        sum-of: [circumstance, dodge, untyped, penalty]
      - add-query: query-dexterity-modifier
      - add-query: query-size-modifier
      - add-query: query-dodge-in-light-or-no-armor
      - add-query: query-monk-ac-bonus
      - add-query: query-defensive-instinct
      - add-query: query-defensive-instinct-nonmetal-ac
      - subtract-query: query-helpless-against-melee
      - subtract-query: query-ac-lost-dexterity-and-dodge
  - id: query-ac-flat-footed
    name: "Flat-footed AC"
    tags: [query]
    steps:
      - add-query: query-armor
      - add-query: query-shield
      - add-value: AC
        best-of: [base, natural-armor, deflection, insight, luck, morale, profane, sacred, stumbling-bash, blinded, stunned, cowering]
        sum-of: [circumstance, untyped, penalty]
      - add-query: query-dexterity-penalty
      - add-query: query-size-modifier
      - add-query: query-monk-ac-bonus
      - add-query: query-defensive-instinct
      - add-query: query-defensive-instinct-nonmetal-ac
      - subtract-query: query-helpless-against-melee
  - id: query-loses-dexterity-bonus # 1 while the character can't use his Dexterity bonus to AC: a loses-dexterity-bonus card, flat-footed without uncanny dodge, overloaded, running without Run, helpless, or an effect on Loses Dexterity Bonus (a feint, against the feinter's next melee attack)
    name: "Loses Dexterity Bonus"
    tags: [query]
    steps:
      - count-cards-by-tags: loses-dexterity-bonus
      - add-query: query-flat-footed-loses-dexterity-bonus
      - add-query: query-overloaded
      - add-query: query-running-loses-dexterity-bonus
      - add-query: query-is-helpless
      - add-value: Loses Dexterity Bonus
        best-of: [base]
      - at-most: 1
  - id: query-weapon-melee-not-maneuver # 1 for a melee attack that isn't a combat maneuver: what a feint helps, and what uses it up (combat/Combat Special Attacks)
    name: "Melee Attack, Not a Combat Maneuver"
    tags: [query]
    steps:
      - count-subject-tags: combat-maneuver
      - multiply: -1
      - count-subject-tags: melee
      - at-least: 0
  - id: query-ac-lost-dexterity-and-dodge # what losing the Dexterity bonus takes off AC: the bonus as AC's caps leave it, and every dodge bonus
    name: "Lost Dexterity Bonus and Dodge"
    tags: [query]
    steps:
      - add-value: AC
        sum-of: [dodge]
      - add-query: query-dexterity-modifier
      - subtract-query: query-dexterity-penalty
      - add-query: query-dodge-in-light-or-no-armor
      - multiply-query: query-loses-dexterity-bonus
  - id: query-dodge-bonus # the dodge bonus on AC the character has against anything, 0 while he loses his Dexterity bonus
    name: "Dodge Bonus"
    tags: [query]
    steps:
      - add-query: query-keeps-dexterity-bonus
      - multiply-query: query-dodge-bonuses
  - id: query-dodge-bonuses
    name: "Dodge Bonuses"
    tags: [query]
    steps:
      - add-value: AC
        sum-of: [dodge]
      - add-query: query-dodge-in-light-or-no-armor
  - id: query-keeps-dexterity-bonus # 1 less query-loses-dexterity-bonus
    name: "Keeps Dexterity Bonus"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-loses-dexterity-bonus
  - id: query-dodge-in-light-or-no-armor
    name: "Dodge in Light or No Armor"
    tags: [query]
    steps:
      - add-value: AC In Light Or No Armor Without Shield
        sum-of: [dodge]
      - multiply-query: query-no-shield
      - add-value: AC In Light Or No Armor
        sum-of: [dodge]
      - multiply-query: query-light-or-no-armor
  - id: query-size-modifier
    name: "Size Modifier"
    tags: [query]
    steps:
      - subtract-query: query-size-steps-larger
        query-params:
          past: 0
      - subtract-query: query-size-steps-larger
        query-params:
          past: 2
      - subtract-query: query-size-steps-larger
        query-params:
          past: 3
      - subtract-query: query-size-steps-larger
        query-params:
          past: 3
      - add-query: query-size-steps-smaller
        query-params:
          past: 0
      - add-query: query-size-steps-smaller
        query-params:
          past: 2
      - add-query: query-size-steps-smaller
        query-params:
          past: 3
      - add-query: query-size-steps-smaller
        query-params:
          past: 3
  - id: query-melee
    name: "Melee"
    tags: [query]
    steps:
      - add-query: query-base-attack-bonus
      - add-query: query-strength-modifier
      - add-query: query-size-modifier
      - add-value: Melee
        best-of: [enhancement, luck, morale, entangled, dazzled]
        sum-of: [untyped, penalty]
      - subtract-query: query-power-attack-number # feats/Power Attack
      - add-query: query-nonproficiency-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-ranged
    name: "Ranged"
    tags: [query]
    steps:
      - add-query: query-base-attack-bonus
      - add-query: query-dexterity-modifier
      - add-query: query-size-modifier
      - add-value: Ranged
        best-of: [enhancement, luck, morale, entangled, dazzled]
        sum-of: [untyped, penalty]
      - subtract-query: query-deadly-aim-number # feats/Deadly Aim
      - add-query: query-nonproficiency-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-melee-touch-attack # a melee touch attack made without a weapon (Touch Attacks, under Armor Class)
    name: "Melee Touch Attack"
    tags: [query]
    steps:
      - add-query: query-melee
      - add-value: Attack
        best-of: [enhancement, luck, morale, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-attack-against-opponent
  - id: query-ranged-touch-attack # a ranged touch attack made without a weapon (Touch Attacks, under Armor Class)
    name: "Ranged Touch Attack"
    tags: [query]
    steps:
      - add-query: query-ranged
      - add-value: Attack
        best-of: [enhancement, luck, morale, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-attack-against-opponent
  - id: query-weapon-attack-against-opponent # what an attack roll gains for who is attacked and how he stands; every query with an Attack step reads it, so a new such bonus is one step here
    name: "Attack against This Foe"
    tags: [query]
    steps:
      - add-query: query-weapon-flanking # combat/Combat Modifiers
      - multiply: 2
      - add-query: query-weapon-attack-for-fighter-levels
      - add-query: query-weapon-anticipate-dodge # feats/Anticipate Dodge
      - add-query: query-weapon-range-penalty
  - id: query-weapon-range-penalty # -2 for each full range increment between the attacker and his target (equipment/Equipment Weapons, Range Increment); 0 when the distance isn't known
    name: "Range Penalty"
    tags: [query]
    steps:
      - count-range-increments: past-first
      - multiply: -2
  - id: query-weapon-ranged-within-30 # 1 for a ranged attack, a thrown weapon's too, on a target known to be within 30 feet: Point Blank Shot, a ranged sneak attack
    name: "Ranged Attack within 30 Feet"
    tags: [query]
    steps:
      - count-within-feet: 30
  - id: query-weapon-attack-for-fighter-levels # the strix's Fighter bonus: 1/4 for each Fighter level, against the foes its card names
    name: "Attack from Fighter Levels"
    tags: [query]
    steps:
      - add-value: Attack Per Four Fighter Levels
        sum-of: [untyped]
      - multiply-query: query-class-levels
        query-params:
          class: class-level/fighter
      - divide: 4
  - id: query-weapon-damage-against-opponent # the same for damage rolls: every query with a Damage step reads it
    name: "Damage against This Foe"
    tags: [query]
    steps:
      - add-query: query-weapon-damage-for-fighter-levels
  - id: query-weapon-damage-for-fighter-levels # the kobold's Fighter bonus: 1/2 for each Fighter level, against the foes its card names
    name: "Damage from Fighter Levels"
    tags: [query]
    steps:
      - add-value: Damage Per Two Fighter Levels
        sum-of: [untyped]
      - multiply-query: query-class-levels
        query-params:
          class: class-level/fighter
      - divide: 2
  - id: query-weapon-melee-attack
    name: "Melee Attack"
    tags: [query]
    steps:
      - add-query: query-melee
      - add-query: query-weapon-nonproficient
      - add-query: query-weapon-size-penalty
      - add-query: query-weapon-shield-brace-penalty
      - add-value: Attack
        best-of: [enhancement, luck, morale, weapon-focus, greater-weapon-focus, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-attack-against-opponent
  - id: query-weapon-not-melee # 1 for an attack that isn't a melee attack: a bow, a thrown dagger
    name: "Not Melee"
    tags: [query]
    steps:
      - count-subject-tags: melee
      - multiply: -1
      - add: 1
  - id: query-weapon-ranged-attack
    name: "Ranged Attack"
    tags: [query]
    steps:
      - add-query: query-ranged
      - add-query: query-weapon-nonproficient
      - add-query: query-weapon-size-penalty
      - add-query: query-weapon-shield-brace-penalty
      - add-value: Attack
        best-of: [enhancement, luck, morale, weapon-focus, greater-weapon-focus, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-attack-against-opponent
  - id: query-weapon-composite-attack
    name: "Composite Bow Attack"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - subtract-subject: strength-rating
      - at-most: 0
      - at-least: -1
      - multiply: 2
      - add-query: query-weapon-ranged-attack
  - id: query-weapon-nonproficient
    name: "Nonproficient"
    tags: [query]
    steps:
      - add-query: query-weapon-proficient
      - multiply: 4
      - subtract: 4
  - id: query-weapon-not-proficient # 1 for an attack the character isn't proficient with
    name: "Not Proficient"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-proficient
  - id: query-weapon-proficient
    name: "Proficient"
    tags: [query]
    steps:
      - add-value: Proficient
        best-of: [base]
      - add-query: query-weapon-familiar
      - count-subject-tags: combat-maneuver/grapple # a grapple takes no proficiency
      - at-most: 1
  - id: query-weapon-familiar
    name: "Familiar"
    tags: [query]
    steps:
      - add-value: Familiar
        best-of: [base]
      - multiply-query: query-has-martial-proficiency
  - id: query-weapon-proficient-for-good # 1 for an attack the character is proficient with even without what is lent (a medium's spirit)
    name: "Proficient for Good"
    tags: [query]
    steps:
      - add-query: query-weapon-proficiency-sources
      - subtract-query: query-weapon-lent-proficiency-sources
      - add-query: query-weapon-familiar-for-good
      - at-most: 1
  - id: query-weapon-proficiency-sources # how many cards make the character proficient with the attack
    name: "Proficiency Sources"
    tags: [query]
    steps:
      - add-value: Proficient
        sum-of: [base]
  - id: query-weapon-lent-proficiency-sources
    name: "Lent Proficiency Sources"
    tags: [query]
    within: query-lending-cards
    steps:
      - add-query: query-weapon-proficiency-sources
  - id: query-weapon-familiar-for-good
    name: "Familiar for Good"
    tags: [query]
    steps:
      - add-value: Familiar
        best-of: [base]
      - multiply-query: query-card-for-good-by-id
        query-params:
          id: martial-weapon-proficiency
  - id: query-has-martial-proficiency
    name: "Has Martial Weapon Proficiency"
    tags: [query]
    steps:
      - count-cards-by-template: martial-weapon-proficiency
      - at-most: 1
  - id: query-weapon-strength-damage
    name: "Damage"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - subtract-query: query-weapon-off-hand-strength # an off-hand attack adds only half of it (Off-Hand Weapon)
      - add-query: query-weapon-two-handed-strength
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-power-attack-damage # feats/Power Attack
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: query-weapon-off-hand-half-strength # 1 for an off-hand attack that adds half its Strength bonus, 0 with Double Slice (all of it) or for any other attack
    name: "Off-Hand Adds Half Strength"
    tags: [query]
    steps:
      - add-query: query-weapon-off-hand
      - subtract-value: Off-Hand Full Strength # Double Slice
        best-of: [base]
      - at-least: 0
      - add-query: query-weapon-natural-secondary
  - id: query-weapon-off-hand-strength # the half of the Strength bonus an off-hand attack leaves out, rounded up, so that the half it adds is rounded down (a query read by another gives its total rounded down); a penalty stays whole
    name: "Off-Hand Strength Not Added"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - at-least: 0
      - add: 1
      - divide: 2
      - multiply-query: query-weapon-off-hand-half-strength
  - id: query-weapon-dexterity-damage
    name: "Damage (Dexterity)"
    tags: [query]
    overrides: query-weapon-strength-damage
    steps:
      - add-query: query-dexterity-modifier
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-power-attack-damage # feats/Power Attack
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: query-weapon-dexterity-damage-hand-free
    name: "Damage (Dexterity, other hand free)"
    tags: [query]
    overrides: query-weapon-strength-damage
    prerequisites:
      - query: query-items-in-hands
        maximum: 1
      - query: query-weapon-two-weapon-round
        maximum: 0
      - query: query-weapon-made-for-wielder
        minimum: 1
    steps:
      - add-query: query-weapon-dexterity-damage
  - id: query-weapon-wielded-two-handed
    name: "Wielded Two-Handed"
    tags: [query]
    steps:
      - add-query: query-weapon-effort # 0 light, 1 one-handed, 2 two-handed, for the wielder
      - subtract: 1
      - add-query: query-weapon-held-two-handed # 1 while the weapon card's uses is 2 or more
      - at-least: 0
      - at-most: 1
      - multiply-query: query-weapon-effort-shifts # 0 for a weapon with no effort tag, and for a firearm
      - subtract-query: query-weapon-two-weapon-double # in a two-weapon round neither end of a double weapon is (Combat Special Attacks)
      - at-least: 0
      - count-subject-tags: melee # with the two steps after it: and a melee attack
      - subtract: 1
      - at-least: 0
      - multiply-query: query-weapon-gains-from-two-hands
  - id: query-weapon-gains-from-two-hands # 0 for a weapon whose note says two hands add nothing to its damage (a rapier)
    name: "Gains from Two Hands"
    tags: [query]
    steps:
      - count-subject-tags: no-two-handed-damage
      - multiply: -1
      - add: 1
  - id: query-weapon-two-handed-strength
    name: "Two-Handed Strength"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - at-least: 0
      - divide: 2
      - multiply-query: query-weapon-strength-and-a-half
  - id: query-weapon-strength-and-a-half
    name: "Strength and a Half"
    tags: [query]
    steps:
      - add-query: query-weapon-wielded-two-handed
      - add-query: query-weapon-natural-sole
      - at-most: 1
  - id: query-weapon-composite-damage
    name: "Composite Bow Damage"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - at-most-subject: strength-rating
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: query-weapon-bow-damage
    name: "Bow Damage"
    tags: [query]
    steps:
      - add-query: query-strength-penalty
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: query-weapon-no-strength-damage
    name: "Damage (no Strength)"
    tags: [query]
    steps:
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: query-weapon-no-strength-dexterity-damage
    name: "Damage (no Strength, plus Dexterity)"
    tags: [query]
    overrides: query-weapon-no-strength-damage
    steps:
      - add-query: query-dexterity-modifier
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: query-weapon-threat
    name: "Threat"
    tags: [query]
    steps:
      - add-subject: threat
      - at-least: 1
      - multiply-query: query-threat-doubling
      - subtract: 1
      - multiply-query: query-weapon-not-broken # a broken weapon threatens only on a natural 20
      - add: 1
  - id: query-threat-doubling
    name: "Threat Doubling"
    tags: [query]
    steps:
      - add: 1
      - add-value: Threat
        best-of: [doubling]
      - at-most: 2
  - id: query-weapon-multiplier
    name: "Critical Multiplier"
    tags: [query]
    steps:
      - add-subject: multiplier
      - at-least: 2
      - add-value: Multiplier
        sum-of: [untyped]
      - add-query: query-weapon-mastery
      - subtract: 2
      - multiply-query: query-weapon-not-broken # a broken weapon only deals x2 damage on a confirmed critical hit
      - add: 2
  - id: query-weapon-automatic-confirmation
    name: "Automatic Confirmation"
    tags: [query]
    steps:
      - add-value: Automatic Confirmation
        sum-of: [untyped]
      - add-query: query-weapon-mastery
      - at-most: 1
  - id: hit-die-d6
    name: "Hit Die (d6)"
    tags: [hit-die]
    on: Hit Points
    type: hit-dice
    magnitude: 6
  - id: hit-die-d8
    name: "Hit Die (d8)"
    tags: [hit-die]
    on: Hit Points
    type: hit-dice
    magnitude: 8
  - id: hit-die-d10
    name: "Hit Die (d10)"
    tags: [hit-die]
    on: Hit Points
    type: hit-dice
    magnitude: 10
  - id: hit-die-d12
    name: "Hit Die (d12)"
    tags: [hit-die]
    on: Hit Points
    type: hit-dice
    magnitude: 12
  - id: query-hit-dice # the character's Hit Dice: one per Hit Die card
    name: "Hit Dice"
    tags: [query]
    steps:
      - count-cards-by-tags: hit-die
  - id: query-hit-dice-plus-1 # Hit Dice + 1: "fewer Hit Dice than your level" is this at most the level
    name: "Hit Dice + 1"
    tags: [query]
    steps:
      - add-query: query-hit-dice
      - add: 1
  - id: query-hit-dice-minus-1 # Hit Dice - 1: "more Hit Dice than your level" is this at least the level
    name: "Hit Dice - 1"
    tags: [query]
    steps:
      - add-query: query-hit-dice
      - add: -1
---

## Combat

### How Combat Works

Combat is cyclical; everybody acts in turn in a regular cycle of rounds. Combat follows this sequence:

1.  Each combatant starts out flat-footed. Once a combatant acts, he or she is no longer flat-footed.

2.  When combat begins, all combatants roll [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Initiative|initiative]].

3.  Determine which characters are aware of their opponents at the start of the battle. If some but not all of the combatants are aware of their opponents, a surprise round happens before regular rounds of combat begin. The combatants who are aware of the opponents can act in the surprise round. In initiative order (highest to lowest), combatants who started the battle aware of their opponents each take a standard or move action during the surprise round. Combatants who were unaware do not get to act in the surprise round. If no one or everyone starts the battle aware, there is no surprise round.

4.  All combatants are now ready to begin their first regular round of combat.

5.  Combatants act in initiative order (highest to lowest).

6.  When everyone has had a turn, the combatant with the highest initiative acts again, and steps 5 and 6 repeat until combat ends.

### Combat Statistics

This section summarizes the statistics that determine success in combat, and then details how to use

##### Attack Roll

An attack roll represents your attempt to strike your opponent on your turn in a round. When you make an attack roll, you roll a d20 and add your attack bonus. (Other modifiers may also apply to this roll.) If your result equals or beats the target’s Armor Class, you hit and deal damage. An attack that names another defense, such as touch AC or a saving throw's defense, is compared with that instead.

**Automatic Misses and Hits**: A natural 1 (the d20 comes up 1) on an attack roll is always a miss. A natural 20 (the d20 comes up 20) is always a hit. A natural 20 is also a threat—a possible critical hit. This doesn’t apply to a [[rangoric-srd/combat/Combat Actions#^critical-hits|critical roll]].

##### Attack Bonus

Your attack bonus with a melee weapon is:

**Base attack bonus + Strength modifier + size modifier**

With a ranged weapon, your attack bonus is:

**Base attack bonus + Dexterity modifier + size modifier + range penalty**

**Table: Size Modifiers**

| Size       | Size Modifier | Size       | Size Modifier |
| ---------- | ------------- | ---------- | ------------- |
| Colossal   | –8            | Small      | +1            |
| Gargantuan | –4            | Tiny       | +2            |
| Huge       | –2            | Diminutive | +4            |
| Large      | –1            | Fine       | +8            |
| Medium     | +0            |            |               |

##### Combat Maneuver Bonus and Defense

Bull rush, grapple, trip and the other [[rangoric-srd/combat/Combat Maneuvers|combat maneuvers]] use your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Bonus|combat maneuver bonus]] (CMB) in place of your attack bonus, against the target’s [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|combat maneuver defense]] (CMD).

##### Damage

When your attack succeeds, you deal damage. The type of weapon used determines the amount of damage you deal. Effects that modify weapon damage apply to unarmed strikes and the natural physical attack forms of creatures.

Damage reduces a target’s current hit points.

**Minimum Damage**: If penalties reduce the damage result to less than 1, a hit still deals 1 point of nonlethal damage.

**Strength Bonus**: When you hit with a melee or thrown weapon, including a sling, add your Strength modifier to the damage result. A Strength penalty, but not a bonus, applies on attacks made with a bow that is not a composite bow.

_Off-Hand Weapon_: When you deal damage with a weapon in your off hand, you add only 1/2 your Strength bonus. If you have a Strength penalty, the entire penalty applies.

_Wielding a Weapon Two-Handed_: When you deal damage with a weapon that you are wielding two-handed, you add 1-1/2 times your Strength bonus (Strength penalties are not multiplied). However, you don’t get this higher Strength bonus when using a light weapon with two hands.

**Multiplying Damage**: Sometimes you multiply damage by some factor, such as on a critical hit. Roll the damage (with all modifiers) multiple times and total the results. Note: When you multiply damage more than once, each multiplier works off the original, unmultiplied damage.

_Exception_: Extra damage dice over and above a weapon’s normal damage are never multiplied.

**Ability Damage**: Certain creatures and magical effects can cause ability damage (a temporary reduction to an ability score).

##### Armor Class

Your Armor Class (AC) represents how hard it is for opponents to land a solid, damaging blow on you. It’s the attack roll result that an opponent needs to achieve to hit you. Your AC is equal to the following:

**10 + armor bonus + shield bonus + Dexterity modifier + size modifier**

Note that armor limits your Dexterity bonus, so if you’re wearing armor, you might not be able to apply your whole Dexterity bonus to your AC.

Sometimes you can’t use your Dexterity bonus (if you have one). If you can’t react to a blow, you can’t use your Dexterity bonus to AC. (If you don’t have a Dexterity bonus, nothing happens.)

**Other Modifiers**: Many other factors modify your AC.

**Enhancement Bonuses**: Enhancement effects make your armor better.

_Deflection Bonus_: Magical deflection effects ward off attacks and improve your AC.

_Natural Armor_: Natural armor improves your AC.

_Dodge Bonuses_: Some other AC bonuses represent actively avoiding blows. These bonuses are called dodge bonuses. Any situation that denies you your Dexterity bonus also denies you dodge bonuses. (Wearing armor, however, does not limit these bonuses the way it limits a Dexterity bonus to AC.) Unlike most sorts of bonuses, dodge bonuses stack with each other.

**Touch Attacks**: Some attacks disregard armor, including shields and natural armor. In these cases, the attacker makes a touch attack roll (either ranged or melee). When you are the target of a touch attack, your AC doesn’t include any armor bonus, shield bonus, or natural armor bonus. All other modifiers, such as your size modifier, Dexterity modifier, and deflection bonus (if any) apply normally.

##### Hit Points

Hit points aren’t rolled: each Hit Die a creature gains gives the die’s maximum.

When your hit point total reaches 0, you’re disabled. When it falls below 0, you’re dying, and when it falls far enough, you’re [[rangoric-srd/combat/Injury and Death#^death|dead]].

##### Speed

Your speed tells you how far you can move in a round and still do something, such as attack or cast a spell. Your speed depends mostly on your ancestry and what armor you’re wearing.

Dwarves, gnomes, and halflings have a speed of 20 feet (4 squares), or 15 feet (3 squares) when wearing medium or heavy armor (except for dwarves, who move 20 feet in any armor).

Humans, elves, half-elves, and half-orcs have a speed of 30 feet (6 squares), or 20 feet (4 squares) in medium or heavy armor.

If you use two move actions in a round (sometimes called a “double move” action), you can move up to double your speed. If you spend the entire round to run all out, you can move up to quadruple your speed (or triple if you are in heavy armor).

##### Saving Throws

Generally, when you are subject to an unusual or magical attack, it attacks one of your three defenses, Fortitude, Reflex, or Will, to affect you, and a miss avoids or reduces the effect. Like Armor Class, a defense is 10 plus a bonus based on your class, level, and an ability score. Your defense is:

**10 + base save bonus + ability modifier**

**Attack Bonus**: The attack bonus against your defense is determined by the attack itself.

What each defense measures, and how attacks against defenses work, is in [[rangoric-srd/rules/Saving Throws|Saving Throws]].

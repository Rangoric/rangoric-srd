---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: action-coup-de-grace # a full-round action against a helpless foe: an automatic critical hit, then his Fortitude or his life
    base: action-attack-steps
    name: "Coup de Grace"
    tags: [provokes]
    action-type: full
    target: other
    target-prerequisites:
      - query: query-open-to-coup-de-grace
        minimum: 1
    effects:
      - on: Attack Barred # a thrown weapon, a firearm, a sling: only a melee weapon, a bow or a crossbow delivers one
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-no-coup-de-grace
    do:
      - id: hit
        attack: equipped
        automatic-critical: true # "you automatically hit and score a critical hit"
        ranged-within: 5 # a bow or crossbow, "provided you are adjacent to the target"
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
      - id: death # "if the defender survives the damage", at the damage dealt
        attack-defense: query-fortitude
        damage-of: hit
        attack-query: query-coup-de-grace-bonus
    apply: # what the Attack's hit does, then the death
      - damage: hit
      - add-card: pilum-in-shield # a pilum that hits a shield-using foe lodges in its shield: no shield AC until pried out
        deck: penalties
        on-hit: hit
        prerequisites:
          - query: query-weapon-lodges-in-shield
            about: hit
            minimum: 1
          - query: query-shield # asked of the target: it has a shield bonus to lose
            minimum: 1
      - add-card: pilam-in-shield # a pilam's critical hit, melee or thrown, imbeds it in a shield-using foe's shield: no shield AC until pulled out
        deck: penalties
        on-hit: hit
        when: critical
        prerequisites:
          - query: query-weapon-lodges-in-shield-on-critical
            about: hit
            minimum: 1
          - query: query-shield # asked of the target: it has a shield bonus to lose
            minimum: 1
      - add-card: stumbling-bash-penalty # Stumbling Bash: a creature the shield bash hit takes -2 to AC for a round
        deck: penalties
        on-hit: hit
        prerequisites:
          - query: query-weapon-shield-bash
            about: hit
            minimum: 1
          - query: query-card-by-id # asked about the attack, so of the basher, not the target
            query-params:
              id: stumbling-bash
            about: hit
            minimum: 1
      - add-card: entangled # a net, lasso, snag net or dueling cloak that hits entangles its target, with its escape numbers
        deck: penalties
        on-hit: hit
        scalars:
          escape-dc: query-weapon-entangle-escape-dc
          burst-dc: query-weapon-entangle-burst-dc
          hit-points: query-weapon-entangle-hit-points
        prerequisites:
          - query: query-weapon-entangles
            about: hit
            minimum: 1
      - kill: death
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
  - id: query-open-to-coup-de-grace # 1 for a target a coup de grace can be delivered to: helpless, and not immune to critical hits
    name: "Open to a Coup de Grace"
    tags: [query]
    steps:
      - subtract-value: Critical Hit Immunity
        best-of: [base]
      - at-least: -1
      - add-query: query-is-helpless
      - at-least: 0
  - id: query-weapon-no-coup-de-grace # 1 for an attack that can't deliver one: neither melee nor made with a bow or crossbow
    name: "Can't Deliver a Coup de Grace"
    tags: [query]
    steps:
      - count-subject-tags: melee
      - count-subject-tags: weapon-group/bows
      - count-subject-tags: weapon-group/crossbows
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-coup-de-grace-bonus # added to the damage dealt for the Fortitude attack alone: 4 for a deadly weapon (equipment/Equipment Weapons)
    name: "Coup de Grace Bonus"
    tags: [query]
    steps:
      - count-subject-tags: deadly
      - at-most: 1
      - multiply: 4
  - id: query-weapon-flanking # 1 for a melee attack on a foe the attacker flanks, which the game says (the word `flanking`), unless the foe can't be flanked
    name: "Flanking"
    tags: [query]
    steps:
      - count-subject-tags: [melee, flanking]
      - subtract-opponent-query: query-cannot-be-flanked
      - at-least: 0
  - id: query-cannot-be-flanked # 1 for a character who can't be flanked: improved uncanny dodge
    name: "Can't Be Flanked"
    tags: [query]
    steps:
      - add-value: Cannot Be Flanked
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: sneak-attack # everyone starts with it (rules/Basics): the dice are one pool, whichever classes they come from, and with no dice it does nothing
    name: "Sneak Attack"
    effects:
      - on: Damage
        type: untyped
        die-count-query: query-sneak-attack-dice
        die-sides: 6
        first-roll-only: true # precision damage: once, however many arrows or bolts the attack fires (feats/Manyshot)
        for-query: query-weapon-sneak-attack
        conditional-when-query: query-not-stalker
      - on: Damage
        type: untyped
        die-count-query: query-sneak-attack-dice
        die-sides: 4 # "the damage dice are reduced to d4s" (classes/Vigilante, Hidden Strike)
        first-roll-only: true # precision damage: once, however many arrows or bolts the attack fires (feats/Manyshot)
        for-query: query-weapon-sneak-attack
        conditional-when-tags: vigilante-specialization/stalker
  - id: query-weapon-sneak-attack # 1 for a sneak attack: on a flanked foe or one denied his Dexterity bonus, who can be sneak attacked
    name: "Sneak Attack"
    tags: [query]
    steps:
      - add-query: query-weapon-flanking
      - add-query: query-weapon-foe-loses-dexterity
      - at-most: 1
      - multiply-query: query-weapon-can-sneak-attack
      - subtract-opponent-query: query-immune-to-sneak-attacks
      - at-least: 0
  - id: query-weapon-foe-loses-dexterity # 1 against a foe without his Dexterity bonus to AC, whether or not he has one to lose
    name: "Foe Denied His Dexterity Bonus"
    tags: [query]
    steps:
      - count-subject-tags: foe-loses-dexterity # asked of the foe once, when the attack is worked out
  - id: query-weapon-can-sneak-attack # 1 for a melee attack, or a ranged one within 30 feet, with dice of its own, not turned nonlethal, by one who can see
    name: "Can Sneak Attack With It"
    tags: [query]
    steps:
      - count-subject-tags: melee
      - add-query: query-weapon-ranged-within-30 # combat/Combat
      - multiply-query: query-weapon-has-damage-dice # a touch that deals no damage has nothing to add to
      - subtract-value: Nonlethal By Choice # a lethal weapon turned nonlethal
        best-of: [base]
      - subtract-query: query-blinded
      - at-least: 0
  - id: query-immune-to-sneak-attacks # 1 for a character who can't be sneak attacked
    name: "Immune To Sneak Attacks"
    tags: [query]
    steps:
      - add-value: Immune To Sneak Attacks
        best-of: [base]
      - add-value: Critical Hit Immunity # "Any creature that is immune to critical hits ... is not vulnerable to sneak attacks" (classes/Rogue)
        best-of: [base]
      - at-least: 0
      - at-most: 1
---

## Combat

### Combat Modifiers

##### Favorable and Unfavorable Conditions

**Table: Attack Roll Modifiers**

| Attacker is . . .         | Melee  | Ranged |
| ------------------------- | ------ | ------ |
| Dazzled                   | –1     | –1     |
| Entangled                 | –2 (1) | –2 (1) |
| Flanking defender         | +2     | —      |
| Invisible                 | +2 (2) | +2 (2) |
| On higher ground          | +1     | +0     |
| Prone                     | –4     | — (3)  |
| Shaken or frightened      | –2     | –2     |
| Squeezing through a space | –4     | –4     |

1 _An entangled character also takes a –4 penalty to Dexterity, which may affect his attack roll._

2 _The defender loses any Dexterity bonus to AC. This bonus doesn’t apply if the target is blinded._

3 _Most ranged weapons can’t be used while the attacker is prone, but you can use a crossbow or shuriken while prone at no penalty._

**Table: Armor Class Modifiers**

| Defender is . . .                                                                      | Melee               | Ranged |
| -------------------------------------------------------------------------------------- | ------------------- | ------ |
| Behind cover                                                                           | +4                  | +4     |
| Blinded                                                                                | –2 (1)              | –2 (1) |
| Concealed or invisible                                                                 | — See Concealment — |        |
| Cowering                                                                               | –2 (1)              | –2 (1) |
| Entangled                                                                              | +0 (2)              | +0 (2) |
| Flat-footed (such as surprised, balancing, climbing)                                   | +0 (1)              | +0 (1) |
| [[rangoric-srd/rules/conditions/Grappled (Condition)\|Grappled]] (but attacker is not) | +0                  | +0     |
| Helpless (such as paralyzed, sleeping, or bound)                                       | –4 (3)              | +0 (3) |
| Kneeling or sitting                                                                    | –2                  | +2     |
| [[rangoric-srd/rules/conditions/Pinned (Condition)\|Pinned]]                           | –4 (1)              | –4 (1) |
| Prone                                                                                  | –4                  | +4     |
| Squeezing through a space                                                              | –4                  | –4     |
| Stunned                                                                                | –2 (1)              | –2 (1) |

1 _The defender loses any Dexterity bonus to AC._

2 _An entangled character takes a –4 penalty to Dexterity._

3 _Treat the defender’s Dexterity as 0 (–5 modifier). Rogues can sneak attack helpless defenders._

##### Cover

To determine whether your target has cover from your ranged attack, choose a corner of your square. If any line from this corner to any corner of the target’s square passes through a square or border that blocks line of effect or provides cover, or through a square occupied by a creature, the target has cover (+4 to AC).

When making a melee attack against an adjacent target, your target has cover if any line from your square to the target’s square goes through a wall (including a low wall). When making a melee attack against a target that isn’t adjacent to you (such as with a reach weapon), use the rules for determining cover from ranged attacks.

**Low Obstacles and Cover**: A low obstacle (such as a wall no higher than half your height) provides cover, but only to creatures within 30 feet (6 squares) of it. The attacker can ignore the cover if he’s closer to the obstacle than his target.

**Cover and Attacks of Opportunity**: You can’t execute an attack of opportunity against an opponent with cover relative to you.

**Cover and Reflex Defense**: Cover grants you a +2 bonus on Reflex Defense against attacks that originate or burst out from a point on the other side of the cover from you. Note that spread effects can extend around corners and thus negate this cover bonus.

**Cover and Stealth Checks**: You can use cover to make a Stealth check. Without cover, you usually need concealment (see below) to make a Stealth check.

**Soft Cover**: Creatures, even your enemies, can provide you with cover against ranged attacks, giving you a +4 bonus to AC. However, such soft cover provides no bonus on Reflex Defense, nor does soft cover allow you to make a Stealth check.

**Partial Cover**: If a creature has cover, but more than half the creature is visible, its cover bonus is reduced to a +2 to AC and a +1 bonus on Reflex Defense. This partial cover is subject to the GM’s discretion. ^partial-cover

**Big Creatures and Cover**: Any creature with a space larger than 5 feet (1 square) determines cover against melee attacks slightly differently than smaller creatures do. Such a creature can choose any square that it occupies to determine if an opponent has cover against its melee attacks. Similarly, when making a melee attack against such a creature, you can pick any of the squares it occupies to determine if it has cover against you.

**Total Cover**: If you don’t have line of effect to your target he is considered to have total cover from you. You can’t make an attack against a target that has total cover.

**Varying Degrees of Cover**: In some cases, cover may provide a greater bonus to AC and Reflex Defense. In such situations the normal cover bonuses to AC and Reflex Defense can be doubled (to +8 and +4, respectively). A creature with this improved cover effectively gains improved evasion against any attack to which the Reflex Defense bonus applies. Furthermore, improved cover provides a +10 bonus on Stealth checks.

##### Concealment

To determine whether your target has concealment from your ranged attack, choose a corner of your square. If any line from this corner to any corner of the target’s square passes through a square or border that provides concealment, the target has concealment.

When making a melee attack against an adjacent target, your target has concealment if his space is entirely within an effect that grants concealment. When making a melee attack against a target that isn’t adjacent to you use the rules for determining concealment from ranged attacks.

In addition, some magical effects provide concealment against all attacks, regardless of whether any intervening concealment exists.

**Concealment Miss Chance**: Concealment gives the subject of a successful attack a 20% chance that the attacker missed because of the concealment. If the attacker hits, the defender must make a miss chance percentile roll to avoid being struck. Multiple concealment conditions do not stack.

**Concealment and Stealth Checks**: You can use concealment to make a Stealth check. Without concealment, you usually need cover to make a Stealth check.

**Total Concealment**: If you have line of effect to a target but not line of sight he is considered to have total concealment from you. You can’t attack an opponent that has total concealment, though you can attack into a square that you think he occupies. A successful attack into a square occupied by an enemy with total concealment has a 50% miss chance (instead of the normal 20% miss chance for an opponent with concealment).

You can’t execute an attack of opportunity against an opponent with total concealment, even if you know what square or squares the opponent occupies.

**Ignoring Concealment**: Concealment isn’t always effective. A shadowy area or darkness doesn’t provide any concealment against an opponent with darkvision. Characters with low-light vision can see clearly for a greater distance with the same light source than other characters. Although invisibility provides total concealment, sighted opponents may still make Perception checks to notice the location of an invisible character. An invisible character gains a +20 bonus on Stealth checks if moving, or a +40 bonus on Stealth checks when not moving (even though opponents can’t see you, they might be able to figure out where you are from other visual clues).

**Varying Degrees of Concealment**: Certain situations may provide more or less than typical concealment, and modify the miss chance accordingly.

##### Flanking

When making a melee attack, you get a +2 flanking bonus if your opponent is threatened by a character or creature friendly to you on the opponent’s opposite border or opposite corner.

When in doubt about whether two friendly characters flank an opponent in the middle, trace an imaginary line between the two friendly characters’ centers. If the line passes through opposite borders of the opponent’s space (including corners of those borders), then the opponent is flanked.

_Exception_: If a flanker takes up more than 1 square, it gets the flanking bonus if any square it occupies counts for flanking.

Only a creature or character that threatens the defender can help an attacker get a flanking bonus.

Creatures with a reach of 0 feet can’t flank an opponent.

##### Helpless Defenders

A helpless opponent is someone who is bound, sleeping, paralyzed, unconscious, or otherwise at your mercy.

**Regular Attack**: A helpless character takes a –4 penalty to AC against melee attacks, but no penalty to AC against ranged attacks. A helpless defender can’t use any Dexterity bonus to AC. In fact, his Dexterity score is treated as if it were 0 and his Dexterity modifier to AC as if it were –5 (and a rogue can sneak attack him).

**Coup de Grace**: As a full action, you can use a melee weapon to deliver a coup de grace to a helpless opponent. You can also use a bow or crossbow, provided you are adjacent to the target. You automatically hit and score a critical hit. If the defender survives the damage, the coup de grace attacks his Fortitude, with an attack bonus equal to the damage dealt, and he dies on a hit. A rogue also gets her extra sneak attack damage against a helpless opponent when delivering a coup de grace.

Delivering a coup de grace provokes attacks of opportunity from threatening opponents.

You can’t deliver a coup de grace against a creature that is immune to critical hits. You can deliver a coup de grace against a creature with total concealment, but doing this requires two consecutive full actions (one to “find” the creature once you’ve determined what square it’s in, and one to deliver the coup de grace).

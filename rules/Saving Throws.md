---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-11-25
cards:
  - id: query-fortitude
    name: "Fortitude Defense"
    tags: [query]
    evasion-query: query-fortitude-evasion # 1 or more: a half-on-miss attack that misses deals nothing
    immune-query: query-immune-to-fortitude-attacks # 1 or more: not attacked at all; monsters/Monster Types, Sybtypes, and Special Abilities
    steps:
      - add-value: Fortitude Fraction
        sum-of: [sixths]
      - divide: 6
      - add-value: Fortitude
        best-of: [good-save, resistance, luck, morale, trait]
        sum-of: [ancestry, untyped, penalty]
      - add-query: query-constitution-modifier
      - add-query: query-charisma-to-defenses
      - add: 10
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-reflex
    name: "Reflex Defense"
    tags: [query]
    evasion-query: query-evasion # 1 or more: a half-on-miss attack that misses deals nothing
    improved-evasion-query: query-improved-evasion # 1 or more: also only half when it hits
    steps:
      - add-value: Reflex Fraction
        sum-of: [sixths]
      - divide: 6
      - add-value: Reflex
        best-of: [good-save, resistance, luck, morale, trait]
        sum-of: [ancestry, untyped, penalty]
      - add-query: query-dexterity-modifier
      - add-query: query-charisma-to-defenses
      - add: 10
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-will
    name: "Will Defense"
    tags: [query]
    evasion-query: query-will-evasion # 1 or more: a half-on-miss attack that misses deals nothing
    steps:
      - add-value: Will Fraction
        sum-of: [sixths]
      - divide: 6
      - add-value: Will
        best-of: [good-save, resistance, luck, morale, trait]
        sum-of: [ancestry, untyped, penalty]
      - add-query: query-wisdom-modifier
      - add-query: query-charisma-to-defenses
      - add-query: query-charisma-to-will
      - add: 10
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: fortitude-good
    name: "Fortitude (good)"
    on: Fortitude Fraction
    type: sixths
    magnitude: 3
  - id: fortitude-poor
    name: "Fortitude (poor)"
    on: Fortitude Fraction
    type: sixths
    magnitude: 2
  - id: fortitude-good-bonus
    name: "Good Fortitude +2"
    on: Fortitude
    type: good-save
    magnitude: 2
  - id: reflex-good
    name: "Reflex (good)"
    on: Reflex Fraction
    type: sixths
    magnitude: 3
  - id: reflex-poor
    name: "Reflex (poor)"
    on: Reflex Fraction
    type: sixths
    magnitude: 2
  - id: reflex-good-bonus
    name: "Good Reflex +2"
    on: Reflex
    type: good-save
    magnitude: 2
  - id: will-good
    name: "Will (good)"
    on: Will Fraction
    type: sixths
    magnitude: 3
  - id: will-poor
    name: "Will (poor)"
    on: Will Fraction
    type: sixths
    magnitude: 2
  - id: will-good-bonus
    name: "Good Will +2"
    on: Will
    type: good-save
    magnitude: 2
  - id: query-spell-attack
    name: "Spell Attack"
    tags: [query]
    params: [class, ability-for, spell-level]
    steps:
      - add: $spell-level
      - add-query: query-spellcasting-modifier
        query-params:
          class: $class
          ability-for: $ability-for
      - add-value: Spell Attack
        best-of: [spell-focus, greater-spell-focus]
        sum-of: [untyped]
---

# Saving Throws

Instead of the target rolling a save, whoever makes the effect rolls an attack against the target’s defense, like an attack roll against Armor Class.

So each save is a defense: Fortitude Defense, Reflex Defense and Will Defense. A defense is 10 + Modifier: whoever makes the attack rolls against 10 + the target's ability modifier + the target's save bonus, and hits when the roll meets or beats it. Once someone has a save marked as 'Good' it gets a plus 2, the first time any of their classes, prestige classes included, makes that save good; a later class that makes it good again doesn't add another. Then they advance as follows.

Each class names its saves in its Saving Throws line and its `fort`, `ref` and `will` properties.

Good save is +1/2 level.
Poor save is +1/3 level.

Fractions for the same save add together across all of a character's classes and prestige classes, good and poor alike, and the total is rounded down only at the end, as with [[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]].

## Defenses

_Fortitude Defense_: It measures your ability to stand up to physical punishment or attacks against your vitality and health. Apply your Constitution modifier to it.

_Reflex Defense_: It tests your ability to dodge area attacks. Apply your Dexterity modifier to it.

_Will Defense_: It reflects your resistance to mental influence as well as many magical effects. Apply your Wisdom modifier to it.

Just like with saves, leaving off “Defense” is a normal shortcut where it reads clearly: “+7 vs Fortitude”, “the spell attacks its Will”. A bonus or penalty on a save is a bonus or penalty on that defense: “+2 on Will Defense”, “+2 on all defenses”.

## Attacking a Defense

Whoever makes the effect (a caster, a monster, a trap, a poison) rolls the attack: 1d20 + the effect’s attack bonus against the target’s defense. The GM rolls for a monster, trap or hazard. Something that isn’t anyone is still the attacker: a trap has an attack roll, and a poison attacks the target’s Fortitude Defense.

**Attack Bonus**: An effect’s attack bonus is written “+n”.

- A spell or power: its level + the caster’s casting ability modifier, plus anything that adds to it, such as Spell Focus ([[rangoric-srd/spells/Magic Overview#Defense|Magic Overview]]).
- A monster’s special ability: 1/2 the creature’s ancestry Hit Dice + the ability modifier it is based on ([[rangoric-srd/monsters/Monsters#Special Attacks and Special Qualities|Monsters]]).
- Anything else, such as a trap, a poison or an item: the bonus it gives.

An effect still written with a save DC has an attack bonus of the DC − 10: DC 17 is +7.

**Hits and Misses**: When the attack meets or beats the defense, the target fails its save and the effect happens in full. When the attack misses, the target defends against it: it is unaffected, or takes the lesser effect the effect names, such as half damage.

**No Automatic Results**: A natural 1 or a natural 20 on an attack against a defense is not an automatic miss or hit. Natural 1 and 20 matter only on attack rolls against Armor Class.

**Repeated Attacks**: An effect that allowed a new save each round, each day or at some other frequency attacks again each time, and the target is free of it when an attack misses, unless the effect says otherwise. “N consecutive saves” is “N consecutive misses”.

**Rerolls**: A target that could reroll a save makes the attacker reroll that attack instead, and keeps the result better for itself. This is [[rangoric-srd/rules/Basics#Fortune and Misfortune|misfortune]] on the attack: the attacker rolls twice and takes the worse result. An ability that lets a target roll a save twice and take the better result gives the attacker misfortune the same way. Rerolls stack: each source the target has adds one more roll, and the target keeps the best result for itself. An effect that gives a target a second save (such as another one the next round) gives the effect a second attack, which it must also hit.

**Voluntarily Lowering a Defense**: A creature can voluntarily lower a defense and willingly accept an effect’s result, as with a spell or power noted as harmless.

**Items Harmed**: When an attack that can harm objects beats a creature’s defense by 10 or more, an exposed item is harmed, as [[rangoric-srd/spells/Magic Overview#Defense|Items Surviving after a Saving Throw]] says.

**When Nothing Attacks**: When something a creature does or suffers has no attacker (a fall, a ritual, its own blade, a struggle within itself), the GM rolls the attack against its defense. A miss is the creature’s success.

**At the Table**: A player may roll the defense instead: 1d20 + its save bonus against 10 + the attack bonus.

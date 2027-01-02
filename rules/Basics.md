---
srd-type: "overview"
section: "Rules"
status: draft
pi-review: 2026-10-15
cards:
  - id: new-character
    name: "New Character"
    tags: [new-character]
    scalars:
      - id: damage
        resistance-query: query-damage-type-resistance # asked with each damage type a target is dealt
        immunity-query: query-damage-type-immunity
        vulnerability-query: query-damage-type-vulnerability # 1 or more: half again as much of that type
      - id: nonlethal # nonlethal damage taken (combat/Injury and Death); past its max it lands as lethal
        max: query-hit-points
        immune-query: query-nonlethal-immune
        uncapped-query: query-nonlethal-uncapped
      - id: xp
    decks:
      - id: ancestry
        name: "Ancestry"
        capacity:
          - tag: ancestry
            value: query-ancestry-room # none beside monster levels
      - id: templates # inherited and acquired templates on the base creature (monsters/Improving Monsters, Templates)
        name: "Templates"
        capacity:
          - tag: creature-template
            value: unlimited
      - id: levels
        name: "Levels"
        capacity:
          - tag: character-level
            value: unlimited
      - id: attributes
        name: "Attributes"
        capacity:
          - tag: ability
            value: 6
      - id: defenses
        name: "Defenses"
        cards: [base-armor-class, carrying-load, sneak-attack] # sneak-attack is no defense: it is here with what every character has from the start
      - id: gear
        name: "Gear"
        capacity:
          - tag: container
            value: unlimited
        cards: [dropped-items, basic-equipment]
      - id: actions
        name: "Actions"
        capacity:
          - tag: action
            value: unlimited
          - tag: attack-form
            value: unlimited
        cards: [action-attack, attack-form-nonlethal, attack-form-lethal, action-drop-prone, action-overrun, action-tumble-through, action-feint, action-move, action-five-foot-step, action-run, action-move-5-feet, action-withdraw, action-restricted-withdraw, action-charge, action-restricted-charge, action-draw-weapon, action-draw-weapon-moving, action-retrieve-weapon, action-sheathe-weapon, action-pick-up-weapon, action-drop-weapon, action-attack-of-opportunity, action-total-defense, action-full-attack-second, action-full-attack-third, action-full-attack-fourth, action-coup-de-grace, attack-form-fight-defensively, action-stabilize, action-stop-bleeding, action-bleed, action-stabilize-check, action-fail-to-stabilize, action-stabilize-automatically, attack-form-two-weapon, attack-form-light-off-hand, attack-form-double-as-one, attack-form-no-hand-off-hand, action-off-hand-attack, attack-form-weapons-and-natural]
      - id: natural-weapons
        name: "Natural Weapons"
        capacity:
          - tag: natural-weapon
            value: unlimited
      - id: languages
        name: "Languages"
        capacity:
          - tag: bonus-language
            value: query-bonus-languages
          - tag: linguistics-language
            value: query-linguistics-languages
      - patron-deity
      - home-regions
      - character-traits
      - id: buffs
        name: "Buffs"
        capacity:
          - tag: buff
            value: unlimited
      - id: penalties
        name: "Penalties"
        capacity:
          - tag: penalty
            value: unlimited
  - id: query-experience
    name: "Experience"
    tags: [query]
    steps:
      - add-scalar: xp
  - id: query-card-by-id
    name: "Cards by Id"
    tags: [query]
    params: [id]
    steps:
      - count-cards-by-template: $id
  - id: query-either-card-by-id
    name: "Either Card by Id"
    tags: [query]
    params: [first, second]
    steps:
      - count-cards-by-template: $first
      - count-cards-by-template: $second
  - id: query-lending-cards # each card that lends what it holds, for a set time or while something else lasts
    name: "Lending Cards"
    tags: [query]
    find:
      - cards-by-tags: lent
  - id: query-lent-card-by-id
    name: "Lent Cards by Id"
    tags: [query]
    params: [id]
    within: query-lending-cards
    steps:
      - count-cards-by-template: $id
  - id: query-card-for-good-by-id # the cards of an id the character has for good, the lent ones left out
    name: "Cards Held for Good by Id"
    tags: [query]
    params: [id]
    steps:
      - count-cards-by-template: $id
      - subtract-query: query-lent-card-by-id
        query-params:
          id: $id
---

# Basics

**The Core Mechanic**: Whenever you attempt an action that has some chance of failure, you roll a twenty-sided die (d20). To determine if your character succeeds at a task you do this: ^the-core-mechanic

- Roll a d20.
- Add any relevant modifiers.
- Compare the result to a target number.

If the result equals or exceeds the target number, your character succeeds. If the result is lower than the target number, you fail.

#### Dice

Dice rolls are described with expressions such as “3d4+3,” which means “roll three four-sided dice and add 3” (resulting in a number between 6 and 15). The first number tells you how many dice to roll (adding the results together). The number immediately after the “d” tells you the type of die to use. Any number after that indicates a quantity that is added or subtracted from the result.

**d%**: Percentile dice work a little differently. You generate a number between 1 and 100 by rolling two different ten-sided dice. One (designated before you roll) is the tens digit. The other is the ones digit. Two 0s represent 100.

#### Fortune and Misfortune

**Fortune** on a d20 roll means rolling it twice and taking the better result; **misfortune** means rolling it twice and taking the worse. Each source adds one more roll: with two sources of fortune, roll three times and take the highest. Fortune and misfortune on the same roll cancel one for one, and what is left over applies: two fortune and one misfortune is one fortune. An effect that has a roll made twice, taking the better (or worse) result, is fortune (or misfortune). A reroll made after seeing the roll, such as rerolling a natural 1, is not fortune or misfortune: it stays a reroll, as its effect says. ^fortune-and-misfortune

**Trading a Roll**: Counting what is left after fortune and misfortune cancel, each source of fortune after the first can give the roller a +2 bonus on the roll instead of one more roll, and each source of misfortune after the first can give it a –5 penalty on the roll instead of one more roll. The roller chooses, source by source, and these bonuses and penalties stack. ^trading-a-roll

#### Rounding Fractions

In general, if you wind up with a fraction, round down, even if the fraction is one-half or larger.

_Exception_: Certain rolls, such as damage and hit points, have a minimum of 1.

#### Multiplying

Sometimes a rule makes you multiply a number or a die roll. As long as you’re applying a single multiplier, multiply the number normally. When two or more multipliers apply to any abstract value (such as a modifier or a die roll), however, combine them into a single multiple, with each extra multiple adding 1 less than its value to the first multiple. Thus, a double (×2) and a double (×2) applied to the same number results in a triple (×3, because 2 + 1 = 3).

When applying multipliers to real-world values (such as weight or distance), normal rules of math apply instead. A creature whose size doubles (thus multiplying its weight by 8) and then is turned to stone (which would multiply its weight by a factor of roughly 3) now weighs about 24 times normal, not 10 times normal. Similarly, a [[rangoric-srd/rules/conditions/Blinded (Condition)|blinded]] creature attempting to negotiate difficult terrain would count each square as 4 squares (doubling the cost twice, for a total multiplier of ×4), rather than as 3 squares (adding 100% twice).

**The Most Important Rule**: The rules presented are here to help you breathe life into your characters and the world they explore. While they are designed to make your game easy and exciting, you might find that some of them do not suit the style of play that your gaming group enjoys. Remember that these rules are yours. You can change them to fit your needs. Most Game Masters have a number of “house rules” that they use in their games. The Game Master and players should always discuss any rules changes to make sure that everyone understands how the game will be played. Although the Game Master is the final arbiter of the rules, the game is a shared experience, and all of the players should contribute their thoughts when the rules are in doubt.

Ability scores, their modifiers and what each ability does are in [[rangoric-srd/rules/Ability Scores|Ability Scores]].

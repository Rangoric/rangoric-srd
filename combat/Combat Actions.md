---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-actions
    name: "Actions"
    tags: [query]
    find:
      - cards-by-tags: action
  - id: query-attack-forms # the choices a character can make with an attack (Card Frontmatter, Attack forms)
    name: "Attack Forms"
    tags: [query]
    find:
      - cards-by-tags: attack-form
  - id: action-attack-steps # what an attack action does, shared by the Attack and the Attack of Opportunity (a card on the Attack would inherit its action type)
    name: "Attack"
    tags: [action, abstract]
    do:
      - id: hit
        attack: equipped
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
        misfire-query: query-weapon-misfire # a natural roll within the firearm's misfire value misses (equipment/Firearms)
    apply:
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
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - count-down: quantity
        of-ammunition: hit # one round per damage roll of the ammunition the attack was fired with; the last removes the stack (a loaded round is 1)
      - add-card: broken-misfire # a misfire breaks the firearm (equipment/Firearms); nothing when it is broken already
        deck: item-conditions
        on-misfire: hit
      - count-down: quantity # a throw that uses its weapon up, hit or miss: the jolting dart, one shuriken of the stack
        of-weapon: hit
        prerequisites:
          - query: query-weapon-thrown-used-up
            about: hit
            minimum: 1
      - count-down: quantity # a pilum that hits is destroyed; on a miss it lands in Dropped below
        of-weapon: hit
        when: hit
        prerequisites:
          - query: query-weapon-thrown-destroyed-on-hit
            about: hit
            minimum: 1
      - count-down: quantity # a pilam that imbedded in a shield is lost, melee or thrown, and never lands in Dropped below
        of-weapon: hit
        on-added: pilam-in-shield
      - move-weapon: hit # a thrown weapon leaves the hand: into the Dropped deck, off the sheet's attack lines (a rang blade or rope dart comes back); one of a stack (wushu darts) moves one
        deck: dropped
        one-of: quantity
        prerequisites:
          - query: query-weapon-thrown-away
            about: hit
            minimum: 1
      - move-weapon: hit # a rang blade's critical sticks it in the foe: it doesn't come back
        deck: dropped
        one-of: quantity
        when: critical
        prerequisites:
          - query: query-weapon-thrown-sticks-on-critical
            about: hit
            minimum: 1
      - add-card: shield-hand-used # a buckler's or contoured shield's hand held or helped hold the attack's weapon, or a shield bashed: its AC is gone for the round
        deck: penalties
        prerequisites:
          - query: query-weapon-shield-hand-loses-ac
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: shield-hand-used
            maximum: 0
      - add-card: shield-hand-traded # the weapon that says it is in a buckler's or contoured shield's hand made a primary attack beside the off-hand one, or one that doesn't say so made the off-hand attack: that other one is in the shield's hand this round (equipment/armor/Buckler)
        deck: buffs
        prerequisites:
          - query: query-shield-hand-holds-firearm # a buckler or contoured shield is on the arm
            minimum: 1
          - query: query-weapon-trades-shield-hand
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: shield-hand-traded
            maximum: 0
      - add-card: no-hand-off-hand-active # with a weapon in each hand beside a buckler or contoured shield, a two-weapon round's first attack says what the off-hand attack will be: a kick or armor spikes (combat/Combat Special Attacks)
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
      - add-card: weapon-attack-made # natural attacks later this turn are secondary
        deck: buffs
        prerequisites:
          - query: query-weapon-natural
            about: hit
            maximum: 0
          - query: query-weapon-has-tag # an attack of opportunity isn't part of the full attack
            query-params:
              tag: attack-of-opportunity
            about: hit
            maximum: 0
          - query: query-natural-attacks
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: weapon-attack-made
            maximum: 0
      - add-card: no-full-attack-made # an attack with a weapon that can't make full attacks (the pike at full reach): no other attack this turn
        deck: buffs
        prerequisites:
          - query: query-weapon-no-full-attack
            about: hit
            minimum: 1
          - query: query-weapon-has-tag # an attack of opportunity isn't part of the full attack
            query-params:
              tag: attack-of-opportunity
            about: hit
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: no-full-attack-made
            maximum: 0
      - add-card: claw-blades-struck # an attack with claw blades is a claw's, so no claw can be turned after it (class-options/aspects/Aspects)
        deck: buffs
        prerequisites:
          - query: query-weapon-has-tag
            query-params:
              tag: claw-attack
            about: hit
            minimum: 1
          - query: query-weapon-has-tag
            query-params:
              tag: attack-of-opportunity
            about: hit
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: claw-blades-struck
            maximum: 0
      - add-card: glove-struck # a blow with a glove weapon takes the place of its hand's claw this turn (equipment/Equipment Weapons)
        deck: buffs
        prerequisites:
          - query: query-weapon-costs-claw
            about: hit
            minimum: 1
          - query: query-weapon-off-hand
            about: hit
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: glove-struck
            maximum: 0
      - add-card: glove-struck-off-hand
        deck: buffs
        prerequisites:
          - query: query-weapon-costs-claw
            about: hit
            minimum: 1
          - query: query-weapon-off-hand
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: glove-struck-off-hand
            maximum: 0
      - add-card: charging # a charge's attack, hit or miss: -2 to AC until the charger's next turn (combat/Combat Special Attacks)
        deck: penalties
        prerequisites:
          - query: query-weapon-charging
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: charging
            maximum: 0
  - id: action-attack
    base: action-attack-steps
    tags: [starts-full-attack, first-attack, full-attack, iterative-attack] # its attack can be a full attack's first, or the full-bonus attack after an off-hand first (the game offers each card once)
    action-type: standard
  - id: action-full-attack-second # a later attack of a full attack, from base attack bonus +6, five lower than the one before
    base: action-attack-steps
    name: "Full Attack: Second Attack"
    tags: [full-attack, iterative-attack]
    action-type: full
    effects:
      - on: Attack
        type: penalty
        magnitude: -5
        for: self
      - on: Attack Barred # a weapon that can't make full attacks (the pike at full reach)
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-no-full-attack
    actor-prerequisites:
      - query: query-base-attack-bonus
        minimum: 6
  - id: action-full-attack-third # from base attack bonus +11
    base: action-attack-steps
    name: "Full Attack: Third Attack"
    tags: [full-attack, iterative-attack]
    action-type: full
    effects:
      - on: Attack
        type: penalty
        magnitude: -10
        for: self
      - on: Attack Barred # a weapon that can't make full attacks (the pike at full reach)
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-no-full-attack
    actor-prerequisites:
      - query: query-base-attack-bonus
        minimum: 11
  - id: action-full-attack-fourth # from base attack bonus +16
    base: action-attack-steps
    name: "Full Attack: Fourth Attack"
    tags: [full-attack, iterative-attack]
    action-type: full
    effects:
      - on: Attack
        type: penalty
        magnitude: -15
        for: self
      - on: Attack Barred # a weapon that can't make full attacks (the pike at full reach)
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-no-full-attack
    actor-prerequisites:
      - query: query-base-attack-bonus
        minimum: 16
  - id: attack-form-fight-defensively # a choice made with the Attack, as a standard action or as a full attack's first: -4 on all attacks for +2 dodge to AC until the next turn
    name: "Fight Defensively"
    tags: [attack-form]
    action-tags: starts-full-attack
    effects:
      - on: Attack
        type: penalty
        magnitude: -4
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: fighting-defensively
        maximum: 0
      - query: query-card-by-id # "You can't combine total defense with fighting defensively"
        query-params:
          id: total-defense-active
        maximum: 0
    recoil:
      - add-card: fighting-defensively # its state: the later attacks of a full attack and any attack of opportunity take it too
        deck: buffs
  - id: fighting-defensively # until the start of the character's next turn: -4 on all attacks, +2 dodge to AC (+3 with 2 Acrobatics ranks)
    name: "Fighting Defensively"
    tags: [buff, unique]
    effects:
      - on: Attack
        type: penalty
        magnitude: -4
      - on: AC
        type: dodge
        magnitude: 2
      - on: AC # the 3rd point with 2 or more ranks in Acrobatics; dodge bonuses add up
        type: dodge
        magnitude: 1
        conditional-when-query: query-acrobatics-fighting-defensively
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: action-total-defense # "You can defend yourself as a standard action"; not beside fighting defensively
    name: "Total Defense"
    tags: [action]
    action-type: standard
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: fighting-defensively
        maximum: 0
    recoil:
      - add-card: total-defense-active
        deck: buffs
  - id: total-defense-active # until the start of the character's next turn: +4 dodge to AC (+6 with 2 Acrobatics ranks), no attacks of opportunity
    name: "Total Defense (active)"
    tags: [buff, unique]
    effects:
      - on: AC
        type: dodge
        magnitude: 4
      - on: AC # 2 more with 2 or more ranks in Acrobatics; dodge bonuses add up
        type: dodge
        magnitude: 2
        conditional-when-query: query-acrobatics-fighting-defensively
      - on: No Attacks Of Opportunity # query-no-attacks-of-opportunity, combat/Combat Initiative and Attacks of Opportunity
        type: base
        magnitude: 1
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: no-full-attack-made # until the turn ends: the attack made was with a weapon that can't make full attacks, so no other follows it (an attack of opportunity isn't part of the turn's attacks). One left on another's turn (a readied attack, not built yet) would last through its maker's next turn
    name: "No Full Attack"
    tags: [buff, unique]
    on: Attack Barred
    type: base
    magnitude: 1
    for-query: query-weapon-not-attack-of-opportunity
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: query-weapon-no-full-attack # 1 for an attack with a weapon that can't make full attacks; asked about an attack
    name: "No Full Attack"
    tags: [query]
    steps:
      - count-subject-tags: no-full-attacks
  - id: query-weapon-not-attack-of-opportunity # 1 for an attack that isn't an attack of opportunity
    name: "Not an Attack of Opportunity"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-has-tag
        query-params:
          tag: attack-of-opportunity
      - at-least: 0
  - id: action-move
    name: "Move"
    tags: [action]
    action-type: move
    moves: query-speed
    # Up to `query-speed` feet (`moves`); the path is the game's. An overloaded character moves 5 feet as a full action
    # instead (Move 5 Feet below).
    actor-prerequisites:
      - query: query-overloaded
        maximum: 0
      - query: query-card-by-id # prone, he moves only by crawling (Crawl)
        query-params:
          id: prone
        maximum: 0
  - id: action-five-foot-step
    name: "Take 5-Foot Step"
    tags: [action]
    action-type: five-foot-step
    moves: 5
    # When it can be taken (a round with no other movement, never at 5 feet of speed or less) is the game's.
    actor-prerequisites:
      - query: query-prone-bars-five-foot-step # crawling has no speed to step with, but for Rogue Crawl
        maximum: 0
  - id: query-prone-bars-five-foot-step # 1 while prone, unless a card lets him take the step crawling (Rogue Crawl)
    name: "Prone Bars 5-Foot Step"
    tags: [query]
    steps:
      - add-value: Five-Foot Step While Prone
        best-of: [base]
      - multiply: -1
      - add-query: query-card-by-id
        query-params:
          id: prone
      - at-least: 0
  - id: action-withdraw
    name: "Withdraw"
    tags: [action, withdraw]
    action-type: full
    moves: query-withdraw-speed
    # Up to query-withdraw-speed (double speed; 5 feet while overloaded): the square it starts in isn't threatened by a
    # foe he can see, every later square is as normal; no 5-foot step that round, and only by a form of movement he has
    # a speed for. Sight, the path and the 5-foot step are the game's (Card Frontmatter, Actions).
    actor-prerequisites:
      - query: query-blinded # "you can't withdraw from combat if you're blinded"
        maximum: 0
      - query: query-card-by-id # prone, he moves only by crawling (Crawl)
        query-params:
          id: prone
        maximum: 0
  - id: action-restricted-withdraw
    base: action-withdraw
    name: "Withdraw (Restricted)"
    action-type: standard
    moves: query-sprinting-speed
    # For a turn limited to a single action (staggered, disabled, a surprise round), the game's to know: up to the
    # character's sprinting speed (query-sprinting-speed), never beside a normal turn's standard action.
  - id: query-withdraw-multiplier # 2, or 1 while overloaded: 5 feet a round is all he moves
    name: "Withdraw Multiplier"
    tags: [query]
    steps:
      - add: 2
      - multiply-query: query-not-overloaded
      - add-query: query-overloaded
  - id: query-withdraw-speed
    name: "Withdraw Speed"
    tags: [query]
    steps:
      - add-query: query-sprinting-speed
      - multiply-query: query-withdraw-multiplier
  - id: action-run
    name: "Run"
    tags: [action, run]
    action-type: full
    moves: query-running-speed
    # In a straight line (query-run-direction-changes: Fleet of Foot's one turn, no wider than query-run-turn-degrees),
    # never across difficult terrain; no 5-foot step that round. Rounds in a row and the check to go on:
    # query-constitution, query-run-constitution-check and query-run-constitution-check-dc, counted and rolled by the
    # game (Card Frontmatter).
    actor-prerequisites:
      - query: query-can-run
        minimum: 1
    recoil:
      - add-card: running
        deck: penalties
  - id: running # until the runner's next round; takes the Dexterity bonus to AC unless the Run feat (query-running-loses-dexterity-bonus)
    name: "Running"
    tags: [penalty]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-running-loses-dexterity-bonus # 1 while running without the Run feat
    name: "Running Loses Dexterity Bonus"
    tags: [query]
    steps:
      - count-cards-by-template: running
      - at-most: 1
      - subtract-query: query-card-by-id
        query-params:
          id: run
      - at-least: 0
  - id: query-run-constitution-check # the Constitution check to keep running after Constitution rounds, against query-run-constitution-check-dc
    name: "Run Constitution Check"
    tags: [query]
    steps:
      - add-query: query-constitution-check
      - add-value: Constitution Check To Continue Running
        sum-of: [untyped]
  - id: query-run-constitution-check-dc # "a DC 10 Constitution check", 1 more for each check already made in this run
    name: "DC to Continue Running"
    tags: [query]
    params: [checks-made]
    steps:
      - add: 10
      - add: $checks-made
      - add-value: DC to Continue Running
        sum-of: [untyped]
  - id: resting-after-running # run to his limit: no running for 1 minute (10 rounds); added by the game
    name: "Resting after Running"
    tags: [penalty, cannot-run]
    scalars:
      - id: duration-remaining
        start: 10
    each-round:
      - count-down: duration-remaining
  - id: query-run-direction-changes # 1 while a run may turn once (Fleet of Foot) in light or no armor and a light load, else 0
    name: "Run Direction Changes"
    tags: [query]
    steps:
      - add-value: Run Direction Changes
        sum-of: [untyped]
      - at-most: 1
      - multiply-query: query-light-or-no-armor
  - id: query-run-turn-degrees # the widest turn a run may make: 90 while Fleet of Foot allows one, else 0 (a straight line)
    name: "Run Turn Degrees"
    tags: [query]
    steps:
      - add-query: query-run-direction-changes
      - at-most: 1
      - multiply-value: Run Turn Degrees
        best-of: [base]
  - id: action-move-5-feet
    name: "Move 5 Feet"
    tags: [action, minimum-movement]
    action-type: full
    moves: 5
    # Taken when movement is too hampered for 5 feet (on the game's map), or when overloaded, and it moves 5 feet in
    # any direction. It provokes as moving does (attacks of opportunity are the game's to call); it isn't Take 5-Foot Step.
    actor-prerequisites:
      - query: query-card-by-id # prone, he moves only by crawling (Crawl 5 Feet)
        query-params:
          id: prone
        maximum: 0
  - id: action-crawl-5-feet # in Prone's Actions deck: a prone character's Move 5 Feet, and all an overloaded one can do
    name: "Crawl 5 Feet"
    tags: [action, provokes, minimum-movement]
    action-type: full
    moves: 5
  - id: action-crawl # in Prone's Actions deck
    name: "Crawl"
    tags: [action, provokes] # "from any attackers who threaten you at any point of your crawl": one opportunity each, shared with his other movement that round
    action-type: move
    moves: query-crawling-distance
    # He stays prone. An overloaded character moves only as a full action (Crawl 5 Feet).
    actor-prerequisites:
      - query: query-overloaded
        maximum: 0
  - id: query-crawling-distance # 5 feet, or half speed with Rogue Crawl when that is more
    name: "Crawling Distance"
    tags: [query]
    steps:
      - add-value: Half Speed While Prone
        best-of: [base]
      - at-most: 1
      - multiply-query: query-speed
      - divide: 2
      - at-least: 5
  - id: action-stand-up
    name: "Stand Up"
    tags: [action, provokes, stands-up] # "requires a move action and provokes attacks of opportunity"
    action-type: move
    recoil:
      - remove-card: prone
  - id: action-drop-prone
    name: "Drop Prone"
    tags: [action]
    action-type: free
    recoil:
      - add-card: prone
        deck: penalties
  - id: query-item-held-weapon # 1 for a weapon held in the hand, a shield never; asked about an item, held or not. What the actions below may move
    name: "Held Weapon"
    tags: [query]
    steps:
      - count-subject-tags: [weapon, held]
      - at-most: 1
      - subtract-query: query-weapon-has-tag
        query-params:
          tag: shield
      - at-least: 0
  - id: action-draw-weapon # a weapon in easy reach (directly in Carried) into a free hand; "Draw a weapon: No"
    name: "Draw a Weapon"
    tags: [action]
    action-type: move
    recoil:
      - move-item: query-item-held-weapon
        from-deck: carried
        deck: equipped
  - id: action-draw-weapon-moving # "If you have a base attack bonus of +1 or higher, you may draw a weapon as a free action combined with a regular move"
    base: action-draw-weapon
    name: "Draw a Weapon (While Moving)"
    tags: [with-regular-move]
    action-type: free
    actor-prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
  - id: action-retrieve-weapon # one "stored in a pack or otherwise out of easy reach"; "Retrieve a stored item: Yes"
    name: "Retrieve a Stored Weapon"
    tags: [action, provokes]
    action-type: move
    recoil:
      - move-item: query-item-held-weapon
        from-deck: inventory
        deck: equipped
  - id: action-sheathe-weapon # "Sheathe a weapon: Yes"; the free draw with a move doesn't cover it
    name: "Put Away a Weapon"
    tags: [action, provokes]
    action-type: move
    recoil:
      - move-item: query-item-held-weapon
        from-deck: equipped
        deck: carried
  - id: action-pick-up-weapon # one of his own that lies in Dropped; whether it is within reach is the game's. "Pick up an item: Yes"
    name: "Pick Up a Weapon"
    tags: [action, provokes]
    action-type: move
    recoil:
      - move-item: query-item-held-weapon
        from-deck: dropped
        deck: equipped
  - id: action-drop-weapon # "Drop an item: No"
    name: "Drop a Weapon"
    tags: [action]
    action-type: free
    recoil:
      - move-item: query-item-held-weapon
        from-deck: equipped
        deck: dropped
  - id: dropped-items # where the character's own items go once let go of (a weapon thrown or dropped): no longer carried, still theirs to pick up
    name: "Dropped Items"
    tags: [container]
    applies-to-parent: false
    decks:
      - id: dropped
        name: "Dropped"
        capacity:
          - tag: item
            value: unlimited
      - id: destroyed # items at 0 hit points: only the pieces are left, to be mended or left behind
        name: "Destroyed"
        capacity:
          - tag: item
            value: unlimited
  - id: query-weapon-considered-armed # 1 for an attack whose wielder is considered armed (Improved Unarmed Strike, a worn cestus); asked about an attack
    name: "Considered Armed"
    tags: [query]
    steps:
      - add-value: Considered Armed
        best-of: [base]
      - at-most: 1
  - id: query-weapon-provokes # 1 for an attack that provokes from everyone who threatens its attacker: a ranged one, thrown ones and a supernatural or spell-like ability's included (Table: Actions in Combat; Ranged Touch Spells in Combat), and a whip's ("just as if you had used a ranged weapon"); asked about an attack
    name: "Provokes"
    tags: [query]
    steps:
      - count-subject-tags: whip
      - subtract-value: Whip Without Provoking # Whip Mastery
        best-of: [base]
      - at-least: 0
      - add-query: query-weapon-ranged-provokes # its own query, so lifting it doesn't take the whip's part off
      - at-most: 1
  - id: query-weapon-ranged-provokes # 1 for a ranged attack that provokes: not with a weapon that says it doesn't (Point Blank Master, Close-Quarters Thrower); asked about an attack
    name: "Ranged Provokes"
    tags: [query]
    steps:
      - count-subject-tags: ranged
      - subtract-value: Ranged Without Provoking
        best-of: [base]
      - at-least: 0
  - id: query-cast-provokes # 1 for a spell that provokes from everyone who threatens its caster when cast (Cast a Spell), unless something lifts it for this one (Safe Curing); asked about the spell. A swift or immediate one never provokes: the code reads the type, which a query can't see
    name: "Casting Provokes"
    tags: [query]
    steps:
      - add: 1
      - subtract-value: Casting Without Provoking
        best-of: [base]
      - at-least: 0
  - id: query-weapon-provokes-target # 1 for an unarmed attack whose attacker isn't considered armed: it provokes from its target alone, when she is armed (Unarmed Attacks); asked about an attack
    name: "Provokes from Target"
    tags: [query]
    steps:
      - count-subject-tags: unarmed
      - subtract-query: query-weapon-considered-armed
      - at-least: 0
      - add-query: query-maneuver-provokes # a combat maneuver (combat/Combat Maneuvers)
---

## Combat

### Actions in Combat

##### The Combat Round

Each round represents 6 seconds in the game world. A round presents an opportunity for each character involved in a combat situation to take an action.

Each round’s activity begins with the character with the highest initiative result and then proceeds, in order, from there. Each round of a combat uses the same initiative order. When a character’s turn comes up in the initiative sequence, that character performs his entire round’s worth of actions. (For exceptions, see Attacks of Opportunity and Special Initiative Actions.)

For almost all purposes, there is no relevance to the end of a round or the beginning of a round. A round can be a segment of game time starting with the first character to act and ending with the last, but it usually means a span of time from one round to the same initiative count in the next round. Effects that last a certain number of rounds end just before the same initiative count that they began on.

##### Action Types

An action’s type essentially tells you how long the action takes to perform (within the framework of the 6-second combat round) and how movement is treated. There are six types of actions: standard actions, move actions, full actions, swift actions, immediate actions, and free actions.

In a normal round, you can perform a standard action and a move action, or you can perform a full action. You can also perform one swift action and one or more free actions. You can always take a move action in place of a standard action.

In some situations (such as in a surprise round), you may be limited to taking only a single move action or standard action.

**Standard Action**: A standard action allows you to do something, most commonly make an attack or cast a spell. See Table: Actions in Combat for other standard actions. ^standard-action

**Move Action**: A move action allows you to move your speed or perform an action that takes a similar amount of time. See Table: Actions in Combat. ^move-action

You can take a move action in place of a standard action. If you move no actual distance in a round (commonly because you have swapped your move for one or more equivalent actions), you can take one 5-foot step either before, during, or after the action.

**Full Action**: A full action consumes all your effort during a round. The only movement you can take during a full action is a 5-foot step before, during, or after the action. You can also perform free and swift actions (see below). ^full-action

Some full actions do not allow you to take a 5-foot step.

Some full actions can be taken as standard actions, but only in situations when you are limited to performing only a standard action during your round. The descriptions of specific actions, below, detail which actions allow this option.

**Free Action**: Free actions consume a very small amount of time and effort. You can perform one or more free actions while taking another action normally. However, there are reasonable limits on what you can really do for free. ^free-action

**Swift Action**: Swift actions are under [[rangoric-srd/combat/Swift Action|Swift Action]].

**Immediate Action**: Immediate actions are under [[rangoric-srd/combat/Immediate Action|Immediate Action]].

**Not an Action**: Some activities are so minor that they are not even considered free actions. They literally don’t take any time at all to do and are considered an inherent part of doing something else. ^not-an-action

**Restricted Activity**: In some situations, you may be unable to take a full round’s worth of actions. In such cases, you are restricted to taking only a single standard action or a single move action (plus free and swift actions as normal). You can’t take a full action (though you can start or complete a full action by using a standard action; see below). ^restricted-activity

**Table: Actions in Combat** ^table-actions-in-combat

| Standard Action                                                                         | Attack of Opportunity (1) |
| --------------------------------------------------------------------------------------- | ------------------------- |
| Attack (melee)                                                                          | No                        |
| Attack (ranged)                                                                         | Yes                       |
| Attack (unarmed)                                                                        | Yes                       |
| Activate a magic item other than a potion or oil                                        | No                        |
| Aid another                                                                             | Maybe (2)                 |
| Cast a spell (1 standard action casting time)                                           | Yes                       |
| Concentrate to maintain an active spell                                                 | No                        |
| Dismiss a spell                                                                         | No                        |
| Draw a hidden weapon (see Sleight of Hand skill)                                        | No                        |
| Drink a potion or apply an oil                                                          | Yes                       |
| Escape a grapple                                                                        | No                        |
| Feint                                                                                   | No                        |
| Light a torch with a tindertwig                                                         | Yes                       |
| Lower spell resistance                                                                  | No                        |
| Make a dying friend stable (see [[rangoric-srd/actions/Stabilize (Action)\|Stabilize]]) | Yes                       |
| Read a scroll                                                                           | Yes                       |
| Ready (triggers a standard action)                                                      | No                        |
| Sunder an object (attack)                                                               | Maybe (3)                 |
| Total defense                                                                           | No                        |
| Channel energy                                                                          | No                        |
| Use extraordinary ability                                                               | No                        |
| Use skill that takes 1 action                                                           | Usually                   |
| Use spell-like ability                                                                  | Yes                       |
| Use supernatural ability                                                                | No                        |

| Move Action                            | Attack of Opportunity (1) |
| -------------------------------------- | ------------------------- |
| Move                                   | Yes                       |
| Control a frightened mount             | Yes                       |
| Direct or redirect an active spell     | No                        |
| Draw a weapon (4)                      | No                        |
| Load a hand crossbow or light crossbow | Yes                       |
| Open or close a door                   | No                        |
| Mount a horse or dismount              | No                        |
| Move a heavy object                    | Yes                       |
| Pick up an item                        | Yes                       |
| Sheathe a weapon                       | Yes                       |
| Stand up from prone                    | Yes                       |
| Ready or loose a shield (4)            | No                        |
| Retrieve a stored item                 | Yes                       |

| Full Action                              | Attack of Opportunity (1) |
| ---------------------------------------- | ------------------------- |
| Full attack                              | No                        |
| Charge (5)                               | No                        |
| Deliver coup de grace                    | Yes                       |
| Escape from a net                        | Yes                       |
| Extinguish flames                        | No                        |
| Light a torch                            | Yes                       |
| Load a heavy or repeating crossbow       | Yes                       |
| Lock or unlock weapon in locked gauntlet | Yes                       |
| Prepare to throw splash weapon           | Yes                       |
| Run                                      | Yes                       |
| Use skill that takes 1 round             | Usually                   |
| Use touch spell on up to six friends     | Yes                       |
| Withdraw (5)                             | No                        |

| Free Action                                  | Attack of Opportunity (1) |
| -------------------------------------------- | ------------------------- |
| Cease concentration on a spell               | No                        |
| Drop an item                                 | No                        |
| Drop to the floor                            | No                        |
| Prepare spell components to cast a spell (6) | No                        |
| Speak                                        | No                        |

| Swift Action           | Attack of Opportunity (1) |
| ---------------------- | ------------------------- |
| Cast a quickened spell | No                        |

| No Action   | Attack of Opportunity (1) |
| ----------- | ------------------------- |
| Delay       | No                        |
| 5-foot step | No                        |

| Action Type Varies                                                      | Attack of Opportunity (1) |
| ----------------------------------------------------------------------- | ------------------------- |
| Perform a [[rangoric-srd/combat/Combat Maneuvers\|combat maneuver]] (7) | Yes                       |
| Use feat (8)                                                            | Varies                    |

1 _Regardless of the action, if you move out of a threatened square, you usually provoke an attack of opportunity. This column indicates whether the action itself, not moving, provokes an attack of opportunity._

2 _If you aid someone performing an action that would normally provoke an attack of opportunity, then the act of aiding another provokes an attack of opportunity as well._

3 _If the object is being held, carried, or worn by a creature, yes. If not, no._

4 _If you have a base attack bonus of +1 or higher, you can combine one of these actions with a regular move. If you have the Two-Weapon Fighting feat, you can draw two light or one-handed weapons in the time it would normally take you to draw one._

5 _May be taken as a standard action if you are limited to taking only a single action in a round._

6 _Unless the component is an extremely large or awkward item._

7 _Some combat maneuvers substitute for a melee attack, not an action. As melee attacks, they can be used once in an attack or charge action, one or more times in a full attack action, or even as an attack of opportunity. Others are used as a separate action._

8 _The description of a feat defines its effect._

##### Standard Actions

###### Attack

Making an attack is a standard action.

**Melee Attacks**: With a normal melee weapon, you can strike any opponent within 5 feet. (Opponents within 5 feet are considered adjacent to you.) Some melee weapons have reach, as indicated in their descriptions. With a typical reach weapon, you can strike opponents 10 feet away, but you can’t strike adjacent foes (those within 5 feet). ^melee-attacks

**Unarmed Attacks**: Striking for damage with punches, kicks, and head butts is much like attacking with a melee weapon, except for the following: ^unarmed-attacks

_Attacks of Opportunity_: Attacking unarmed provokes an attack of opportunity from the character you attack, provided she is armed. The attack of opportunity comes before your attack. An unarmed attack does not provoke attacks of opportunity from other foes nor does it provoke an attack of opportunity from an unarmed foe. ^unarmed-attacks-and-attacks-of-opportunity

An unarmed character can’t take attacks of opportunity (but see “Armed” Unarmed Attacks, below).

_“Armed” Unarmed Attacks_: Sometimes a character’s or creature’s unarmed attack counts as an armed attack. A monk, a character with the Improved Unarmed Strike feat, a spellcaster delivering a touch attack spell, and a creature with natural physical weapons all count as being armed. Note that being armed counts for both offense and defense (the character can make attacks of opportunity)

_Unarmed Strike Damage_: An unarmed strike from a Medium character deals 1d3 points of damage (plus your Strength modifier, as normal). A Small character’s unarmed strike deals 1d2 points of damage, while a Large character’s unarmed strike deals 1d4 points of damage. All damage from unarmed strikes is nonlethal damage. Unarmed strikes count as light weapons (for purposes of two-weapon attack penalties and so on). ^unarmed-strike-damage

_Dealing Lethal Damage_: You can specify that your unarmed strike will deal lethal damage before you make your attack roll, but you take a –4 penalty on your attack roll. If you have the Improved Unarmed Strike feat, you can deal lethal damage with an unarmed strike without taking a penalty on the attack roll. ^dealing-lethal-damage

**Ranged Attacks**: With a ranged weapon, you can shoot or throw at any target that is within the weapon’s maximum range and in line of sight. The maximum range for a thrown weapon is five range increments. For projectile weapons, it is ten range increments. Some ranged weapons have shorter maximum ranges, as specified in their descriptions. ^ranged-attacks

**Attack Rolls**: An attack roll represents your attempts to strike your opponent. ^attack-rolls

Your attack roll is 1d20 + your attack bonus with the weapon you’re using. If the result is at least as high as the target’s AC, you hit and deal damage.

**Automatic Misses and Hits**: A natural 1 (the d20 comes up 1) on the attack roll is always a miss. A natural 20 (the d20 comes up 20) is always a hit. A natural 20 is also a threat—a possible critical hit. This doesn’t apply to a [[rangoric-srd/combat/Combat Actions#^critical-hits|critical roll]]. ^automatic-misses-and-hits

**Damage Rolls**: If the attack roll result equals or exceeds the target’s AC, the attack hits and you deal damage. Roll the appropriate damage for your weapon. Damage is deducted from the target’s current hit points. ^damage-rolls

**Multiple Attacks**: A character who can make more than one attack per round must use the full attack action (see Full Actions, below) in order to get more than one attack. ^multiple-attacks

**Shooting or Throwing into a Melee**: If you shoot or throw a ranged weapon at a target engaged in melee with a friendly character, you take a –4 penalty on your attack roll. Two characters are engaged in melee if they are enemies of each other and either threatens the other. (An unconscious or otherwise immobilized character is not considered engaged unless he is actually being attacked.) ^shooting-or-throwing-into-melee

If your target (or the part of your target you’re aiming at, if it’s a big target) is at least 10 feet away from the nearest friendly character, you can avoid the –4 penalty, even if the creature you’re aiming at is engaged in melee with a friendly character. If your target is two size categories larger than the friendly characters it is engaged with, this penalty is reduced to –2. There is no penalty for firing at a creature that is three size categories larger than the friendly characters it is engaged with.

_Precise Shot_: If you have the Precise Shot feat you don’t take this penalty. ^precise-shot

**Fighting Defensively as a Standard Action**: You can choose to fight defensively when attacking. If you do so, you take a –4 penalty on all attacks in a round to gain a +2 dodge bonus to AC until the start of your next turn. ^fighting-defensively-as-a-standard-action

**Critical Hits**: When you make an attack roll and get a natural 20 (the d20 shows 20), you hit regardless of your target’s Armor Class, and you have scored a threat. The hit might be a critical hit (or “crit”). To find out if it’s a critical hit, you immediately make a critical roll — another attack roll with all the same modifiers as the attack roll you just made. If the critical roll’s total also equals or beats the same defense the attack roll was compared with (the target’s AC, unless the attack names another), your original hit is a critical hit. (The critical roll just needs to reach that defense. A natural 20 on it doesn’t confirm by itself, and a natural 1 doesn’t fail by itself.) If the critical roll is a miss, then your hit is just a regular hit. ^critical-hits

A critical hit means that you roll your damage more than once, with all your usual bonuses, and add the rolls together. Unless otherwise specified, the threat range for a critical hit on an attack roll is 20, and the multiplier is x2.

_Exception_: Extra damage over and above a weapon’s normal damage is not multiplied when you score a critical hit. Precision damage (such as from a rogue’s sneak attack) and additional damage dice from special weapon abilities (such as _flaming_) are not multiplied. ^critical-hit-exception

_Increased Threat Range_: Sometimes your threat range is greater than 20. That is, you can score a threat on a lower number. In such cases, a roll of lower than 20 is not an automatic hit. Any attack roll that doesn’t result in a hit is not a threat. ^increased-threat-range

_Increased Critical Multiplier_: Some weapons deal better than double damage on a critical hit. ^increased-critical-multiplier

_Spells and Critical Hits_: A spell that requires an attack roll can score a critical hit. A spell attack that requires no attack roll cannot score a critical hit. If a spell causes ability damage or drain, the damage or drain is doubled on a critical hit. ^spells-and-critical-hits

###### Cast a Spell

Most spells require 1 standard action to cast. You can cast such a spell either before or after you take a move action.

_Note_: You retain your Dexterity bonus to AC while casting.

**Spell Components**: To cast a spell with a verbal (V) component, your character must speak in a firm voice. If you’re gagged or in the area of a silence spell, you can’t cast such a spell. A spellcaster who has been deafened has a 20% chance to spoil any spell he tries to cast if that spell has a verbal component. ^spell-components

To cast a spell with a somatic (S) component, you must gesture freely with at least one hand. You can’t cast a spell of this type while bound, [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]], or with both your hands full or occupied. While [[rangoric-srd/rules/conditions/Grappled (Condition)|grappled]], you can, with a successful [[rangoric-srd/rules/Concentration (Check)|Concentration check]].

A psychic spellcaster provides thought and emotion components instead of verbal and somatic ones, and can cast while pinned or paralyzed; see [[rangoric-srd/spells/Magic Overview#^psychic-components|Psychic Components]].

To cast a spell with a material (M) or focus (F) component, you have to have the proper materials, as described by the spell. A divine spell also takes a [[rangoric-srd/spells/Magic Overview#^divine-focus|divine focus]]. Unless these materials are elaborate preparing these materials is a free action. For material components and focuses whose costs are not listed, you can assume that you have them if you have your spell component pouch.

Some spells have an experience point (XP) component and entail an experience point cost to you; see [[rangoric-srd/spells/Magic Overview#^xp-cost|XP Cost]].

**Concentration**: You must concentrate to cast a spell. If you can’t concentrate you can’t cast a spell. If you start casting a spell but something interferes with your concentration you must make a Concentration check or lose the spell. The check’s DC depends on what is threatening your concentration (see [[rangoric-srd/rules/Concentration (Check)|Concentration (Check)]]). If you fail, the spell fizzles with no effect. If you prepare spells, it is lost from preparation. If you cast at will, it counts against your daily limit of spells even though you did not cast it successfully. ^concentration

**Concentrating to Maintain a Spell**: Some spells require continued concentration to keep them going. Concentrating to maintain a spell is a standard action that doesn’t provoke an attack of opportunity. Anything that could break your concentration when casting a spell can keep you from concentrating to maintain a spell. If your concentration breaks, the spell ends.

**Casting Time**: Most spells have a casting time of 1 standard action. A spell cast in this manner immediately takes effect. ^casting-time

**Attacks of Opportunity**: Generally, if you cast a spell, you provoke attacks of opportunity from threatening enemies. If you take damage from an attack of opportunity, you must make a [[rangoric-srd/rules/Concentration (Check)|Concentration check]] or lose the spell. Spells that require only a swift action to cast don’t provoke attacks of opportunity. ^casting-a-spell-and-attacks-of-opportunity

**Casting on the Defensive**: Casting a spell while on the defensive does not provoke an attack of opportunity. It does, however, require a [[rangoric-srd/rules/Concentration (Check)|Concentration check]] to pull off. Failure means that you lose the spell. ^casting-on-the-defensive

**Touch Spells in Combat**: Many spells have a range of touch. To use these spells, you cast the spell and then touch the subject, either in the same round or any time later. In the same round that you cast the spell, you may also touch (or attempt to touch) the target. You may take your move before casting the spell, after touching the target, or between casting the spell and touching the target. You can automatically touch one friend or use the spell on yourself, but to touch an opponent, you must succeed on an attack roll. ^touch-spells-in-combat

_Touch Attacks_: Touching an opponent with a touch spell is considered to be an armed attack and therefore does not provoke attacks of opportunity. However, the act of casting a spell does provoke an attack of opportunity. Touch attacks come in two types: melee touch attacks and ranged touch attacks. You can score critical hits with either type of attack. Your opponent’s AC against a touch attack does not include any armor bonus, shield bonus, or natural armor bonus. His size modifier, Dexterity modifier, and deflection bonus (if any) all apply normally. ^touch-attacks

_Holding the Charge_: If you don’t discharge the spell in the round when you cast the spell, you can hold the discharge of the spell (hold the charge) indefinitely. You can continue to make touch attacks round after round. You can touch one friend as a standard action or up to six friends as a full action. If you touch anything or anyone while holding a charge, even unintentionally, the spell discharges. If you cast another spell, the touch spell dissipates. Alternatively, you may make a normal unarmed attack (or an attack with a natural weapon) while holding a charge. In this case, you aren’t considered armed and you provoke attacks of opportunity as normal for the attack. (If your unarmed attack or natural weapon attack doesn’t provoke attacks of opportunity, neither does this attack.) If the attack hits, you deal normal damage for your unarmed attack or natural weapon and the spell discharges. If the attack misses, you are still holding the charge. ^holding-the-charge

_Ranged Touch Spells in Combat_: Some spells allow you to make a ranged touch attack as part of the casting of the spell. These attacks are made as part of the spell and do not require a separate action. Ranged touch attacks provoke an attack of opportunity, even if the spell that causes the attacks was cast defensively. Unless otherwise noted, ranged touch attacks cannot be held until a later turn. ^ranged-touch-spells-in-combat

_Dismiss a Spell_: Dismissing an active spell is a standard action that doesn’t provoke attacks of opportunity. ^dismiss-a-spell

###### Activate Magic Item

Many magic items don’t need to be activated. However, certain magic items need to be activated, especially potions, scrolls, wands, rods, and staffs. Activating a magic item is a standard action (unless the item description indicates otherwise).

**Spell Completion Items**: Activating a spell completion item is the equivalent of casting a spell. It requires concentration and provokes attacks of opportunity. You lose the spell if your concentration is broken, and you can attempt to activate the item while on the defensive, as with casting a spell. ^spell-completion-items

**Spell Trigger, Command Word, or Use-Activated Items**: Activating any of these kinds of items does not require concentration and does not provoke attacks of opportunity. ^spell-trigger-command-word-or-use-activated-items

###### Use Special Ability

Using a special ability is usually a standard action, but whether it is a standard action, a full action, or not an action at all is defined by the ability.

**Spell-Like Abilities**: Using a spell-like ability works like casting a spell in that it requires concentration and provokes attacks of opportunity. Spell-like abilities can be disrupted. If your concentration is broken, the attempt to use the ability fails, but the attempt counts as if you had used the ability. The casting time of a spell-like ability is 1 standard action, unless the ability description notes otherwise. ^using-spell-like-abilities

_Using a Spell-Like Ability on the Defensive_: You may attempt to use a spell-like ability on the defensive, just as with casting a spell. If the [[rangoric-srd/rules/Concentration (Check)|Concentration check]] fails, you can’t use the ability, but the attempt counts as if you had used the ability. ^using-a-spell-like-ability-on-the-defensive

**Supernatural Abilities**: Using a supernatural ability is usually a standard action (unless defined otherwise by the ability’s description). Its use cannot be disrupted, does not require concentration, and does not provoke attacks of opportunity.

**Extraordinary Abilities**: Using an extraordinary ability is usually not an action because most extraordinary abilities automatically happen in a reactive fashion. Those extraordinary abilities that are actions are usually standard actions that cannot be disrupted, do not require concentration, and do not provoke attacks of opportunity. ^using-extraordinary-abilities

###### Total Defense

You can defend yourself as a standard action. You get a +4 dodge bonus to your AC for 1 round. Your AC improves at the start of this action. You can’t combine total defense with fighting defensively or with the benefit of the [[rangoric-srd/feats/Combat Expertise|Combat Expertise]] feat (since both of those require you to declare an attack or full attack). You can’t make attacks of opportunity while using total defense.

###### Start/Complete Full Action

The “start full action” standard action lets you start undertaking a full action, which you can complete in the following round by using another standard action. You can’t use this action to start or complete a full attack, charge, run, or withdraw.

##### Move Actions

With the exception of specific movement-related skills, most move actions don’t require a check.

###### Move

The simplest move action is moving your speed. If you take this kind of move action during your turn, you can’t also take a 5-foot step.

Many nonstandard modes of movement are covered under this category, including climbing (up to one-quarter of your speed) and swimming (up to one-quarter of your speed).

**Accelerated Climbing**: You can climb one-half your speed as a move action by accepting a –5 penalty on your Athletics check. ^accelerated-climbing

**Crawling**: You can crawl 5 feet as a move action. Crawling incurs attacks of opportunity from any attackers who threaten you at any point of your crawl. A crawling character is considered prone and must take a move action to stand up. ^crawling

###### Draw or Sheathe a Weapon

Drawing a weapon so that you can use it in combat, or putting it away so that you have a free hand, requires a move action. This action also applies to weapon-like objects carried in easy reach, such as wands. If your weapon or weapon-like object is stored in a pack or otherwise out of easy reach, treat this action as retrieving a stored item.

If you have a base attack bonus of +1 or higher, you may draw a weapon as a free action combined with a regular move. If you have the Two-Weapon Fighting feat, you can draw two light or one-handed weapons in the time it would normally take you to draw one.

Drawing ammunition for use with a ranged weapon (such as arrows, bolts, sling bullets, or shuriken) is a free action.

###### Ready or Loose a Shield

Strapping a shield to your arm to gain its shield bonus to your AC, or unstrapping and dropping a shield so you can use your shield hand for another purpose, requires a move action. If you have a base attack bonus of +1 or higher, you can ready or loose a shield as a free action combined with a regular move.

Dropping a carried (but not worn) shield is a free action.

###### Manipulate an Item

In most cases, moving or manipulating an item is a move action. This includes retrieving or putting away a stored item, picking up an item, moving a heavy object, and opening a door. Examples of this kind of action, along with whether they incur an attack of opportunity, are given in Table: Actions in Combat.

###### Direct or Redirect a Spell

Some spells allow you to redirect the effect to new targets or areas after you cast the spell. Redirecting a spell requires a move action and does not provoke attacks of opportunity or require concentration.

###### Stand Up

Standing up from a prone position requires a move action and provokes attacks of opportunity.

###### Mount/Dismount a Steed

Mounting or dismounting from a steed requires a move action.

**Fast Mount or Dismount**: See the [[rangoric-srd/actions/Fast Mount or Dismount|Fast Mount or Dismount]] action. ^fast-mount-or-dismount

##### Full Actions

A full action requires an entire round to complete. Thus, it can’t be coupled with a standard or a move action, though if it does not involve moving any distance, you can take a 5-foot step.

###### Full Attack

If you get more than one attack per round because your base attack bonus is high enough, because you fight with two weapons or a double weapon or for some special reason you must use a full action to get your additional attacks. You do not need to specify the targets of your attacks ahead of time. You can see how the earlier attacks turn out before assigning the later ones.

The only movement you can take during a full attack is a 5-foot step. You may take the step before, after, or between your attacks.

If you get multiple attacks because your base attack bonus is high enough, you must make the attacks in order from highest bonus to lowest. If you are using two weapons, you can strike with either weapon first. If you are using a double weapon, you can strike with either part of the weapon first.

**Deciding between an Attack or a Full Attack**: After your first attack, you can decide to take a move action instead of making your remaining attacks, depending on how the first attack turns out and assuming you have not already taken a move action this round. If you’ve already taken a 5-foot step, you can’t use your move action to move any distance, but you could still use a different kind of move action. ^deciding-between-an-attack-or-a-full-attack

**Fighting Defensively as a Full Action**: You can choose to fight defensively when taking a full attack action. If you do so, you take a –4 penalty on all attacks in a round to gain a +2 dodge bonus to AC until the start of your next turn. ^fighting-defensively-as-a-full-action

**Cleave**: The extra attack granted by the Cleave feat or Great Cleave feat can be taken whenever they apply. This is an exception to the normal limit to the number of attacks you can take when not using a full attack action. ^cleave

###### Cast a Spell

A spell that takes 1 round to cast is a full action. It comes into effect just before the beginning of your turn in the round after you began casting the spell. You then act normally after the spell is completed.

A spell that takes 1 minute to cast comes into effect just before your turn 1 minute later (and for each of those 10 rounds, you are casting a spell as a full action). These actions must be consecutive and uninterrupted, or the spell automatically fails.

When you begin a spell that takes 1 round or longer to cast, you must continue the invocations, gestures, and concentration from one round to just before your turn in the next round (at least). If you lose concentration after starting the spell and before it is complete, you lose the spell.

You only provoke attacks of opportunity when you begin casting a spell, even though you might continue casting for at least one full round. While casting a spell, you don’t threaten any squares around you.

This action is otherwise identical to the cast a spell action described under Standard Actions.

**Casting a Metamagic Spell**: Spontaneous casters must take more time to cast a metamagic spell (one enhanced by a metamagic feat) than a regular spell. If a spell’s normal casting time is 1 standard action, casting a metamagic version of the spell is a full action for a spontaneous caster. Note that this isn’t the same as a spell with a 1-round casting time — the spell takes effect in the same round that you begin casting, and you aren’t required to continue the invocations, gestures, and concentration until your next turn. For spells with a longer casting time, it takes an extra full action to cast the metamagic spell. ^casting-a-metamagic-spell

Anyone who casts a spell spontaneously can apply the metamagic feats they have to it.

###### Use Special Ability

Using a special ability is usually a standard action, but some may be full actions, as defined by the ability.

###### Withdraw

Withdrawing from melee combat is a full action. When you withdraw, you can move up to double your speed. The square you start out in is not considered threatened by any opponent you can see, and therefore visible enemies do not get attacks of opportunity against you when you move from that square. (Invisible enemies still get attacks of opportunity against you, and you can’t withdraw from combat if you’re blinded.) You can’t take a 5-foot step during the same round in which you withdraw.

If, during the process of withdrawing, you move out of a threatened square (other than the one you started in), enemies get attacks of opportunity as normal.

You may not withdraw using a form of movement for which you don’t have a listed speed.

Note that despite the name of this action, you don’t actually have to leave combat entirely.

**Restricted Withdraw**: If you are limited to taking only a standard action each round you can withdraw as a standard action. In this case, you may move up to your speed (rather than up to double your speed). ^restricted-withdraw

###### Run

You can run as a full action. (If you do, you do not also get a 5-foot step.) When you run, you can move up to four times your speed in a straight line (or three times your speed if you’re in heavy armor). You lose any Dexterity bonus to AC unless you have the Run feat.

You can run for a number of rounds equal to your Constitution score, but after that you must make a DC 10 Constitution check to continue running. You must check again each round in which you continue to run, and the DC of this check increases by 1 for each check you have made. When you fail this check, you must stop running. A character who has run to his limit must rest for 1 minute (10 rounds) before running again. During a rest period, a character can move no faster than a normal move action.

You can’t run across difficult terrain or if you can’t see where you’re going.

A run represents a speed of about 12 miles per hour for an unencumbered human.

###### Move 5 Feet through Difficult Terrain

In some situations, your movement may be so hampered that you don’t have sufficient speed even to move 5 feet (a single square). In such a case, you may spend a full action to move 5 feet (1 square) in any direction, even diagonally. Even though this looks like a 5-foot step, it’s not, and thus it provokes attacks of opportunity normally.

##### Free Actions

Free actions don’t take any time at all, though there may be limits to the number of free actions you can perform in a turn. Free actions rarely incur attacks of opportunity. Some common free actions are described below.

###### Drop an Item

Dropping an item in your space or into an adjacent square is a free action.

###### Drop Prone

Dropping to a prone position in your space is a free action.

###### Speak

In general, speaking is a free action that you can perform even when it isn’t your turn. Speaking more than few sentences is generally beyond the limit of a free action.

###### Cease Concentration on Spell

You can stop concentrating on an active spell as a free action.

##### Swift Actions

###### Cast a Quickened Spell

Spells with a casting time of 1 swift action are under [[rangoric-srd/spells/Magic Overview#Casting Time|Casting Time]] in Magic Overview.

##### Miscellaneous Actions

###### Take 5-Foot Step

You can move 5 feet in any round when you don’t perform any other kind of movement. Taking this 5-foot step never provokes an attack of opportunity. You can’t take more than one 5-foot step in a round, and you can’t take a 5-foot step in the same round when you move any distance.

You can take a 5-foot step before, during, or after your other actions in the round.

You can only take a 5-foot-step if your movement isn’t hampered by difficult terrain or darkness. Any creature with a speed of 5 feet or less can’t take a 5-foot step, since moving even 5 feet requires a move action for such a slow creature.

You may not take a 5-foot step using a form of movement for which you do not have a listed speed.

###### Use Feat

Certain feats let you take special actions in combat. Other feats do not require actions themselves, but they give you a bonus when attempting something you can already do. Some feats are not meant to be used within the framework of combat. The individual feat descriptions tell you what you need to know about them.

###### Use Skill

Most skill uses are standard actions, but some might be move actions, full actions, free actions, or something else entirely. The individual skill descriptions tell you what sorts of actions are required to perform skills.

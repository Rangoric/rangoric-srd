---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Dhampir|Dhampir]]"
replaces: "spell-like ability"
status: draft
pi-review: 2026-11-10
cards:
  - id: dhampir-fangs
    name: "Fangs"
    tags: [ancestry-slot/dhampir-spell-like-ability]
    decks:
      - id: actions
        name: "Actions"
        cards: [dhampir-fangs-bite]
  - id: dhampir-fangs-bite
    base: action-attack-steps
    name: "Fangs: Bite"
    action-type: standard
    decks:
      - id: dhampir-fangs-attack
        name: "Fangs"
        cards: [dhampir-fangs-weapon]
    do:
      - id: hit
        attack: dhampir-fangs-attack
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
    target-prerequisites:
      - query: query-is-unconscious
        minimum: 1
  - id: dhampir-fangs-weapon
    name: "Fangs"
    counts-as: bite
    tags: [weapon, melee, light-weapon, natural-weapon, weapon-group/natural]
    size-query: query-size-steps
    die-count: 1
    die-sides: 3
    damage-types: [bludgeoning, piercing, slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Proficient # these fangs count as a bite; they carry no kind tag, so they are no natural attack of their own
        type: base
        magnitude: 1
        for: bite
---

# Fangs

**Ancestry**: [[rangoric-srd/ancestries/Dhampir|Dhampir]]. **Replaces**: spell-like ability.

On occasion, a dhampir may inherit his father's lengthy canines. Whenever the dhampir makes a [[rangoric-srd/combat/Combat Maneuvers#Grapple|grapple combat maneuver check]] to damage an opponent, he can choose to bite his opponent, dealing 1d3 points of damage as if using a natural bite attack. As a standard action, the dhampir can bite a creature that is bound, [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]], [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed|paralyzed]], or similarly unable to defend itself.

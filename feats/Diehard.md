---
srd-type: "feat"
section: "Feats"
prerequisites: "Endurance."
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "When your hit point total is below 0, but you aren’t dead, you automatically become stable. You don’t have to make a Constitution check each round to avoid losing hit points."
cssclasses: [srd-card, srd-feat]
cards:
  - id: diehard
    name: "Diehard"
    tags: [bloodrager-bonus/destined, bloodrager-bonus/undead, feat, sorcerer-bonus/boreal, sorcerer-bonus/destined, sorcerer-bonus/imperious, sorcerer-bonus/undead, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance
        count: 1
        as-of: levels
    on: Stabilizes Automatically # no check to become stable (query-stabilizes-automatically, combat/Injury and Death)
    type: base
    magnitude: 1
    decks:
      - id: actions
        name: "Actions"
        cards: [action-diehard]
  - id: action-diehard # he "may choose" as he drops, so offered while dying and unconscious (taken-while-dying); that it is only then is the game's to keep. Nonlethal damage would knock him out at once
    name: "Diehard: Act as Disabled"
    tags: [action, purely-mental, taken-while-dying]
    actor-prerequisites:
      - query: query-is-dying
        minimum: 1
      - query: query-is-unconscious # one kept conscious by ferocity has nothing to choose
        minimum: 1
      - query: query-nonlethal-damage
        maximum: 0
      - query: query-mind-gone # Intelligence, Wisdom or Charisma lost to 0: nothing wakes him (combat/Injury and Death)
        maximum: 0
    recoil:
      - add-card: diehard-acting-disabled
        deck: buffs
  - id: diehard-acting-disabled # disabled below 0 hit points, with no end but healing to 0 or more
    name: "Acting as Disabled (Diehard)"
    tags: [buff, stable, conscious, unique]
---

# Diehard

_Feat_

- **Prerequisites** Endurance

**Benefit**: When your hit point total is below 0, but you aren’t dead, you automatically become [[rangoric-srd/rules/conditions/Stable (Condition)|stable]]. You don’t have to make a [[rangoric-srd/combat/Injury and Death#^stabilizing|Constitution check]] each round to avoid losing hit points.

When reduced to negative hit points, you may choose to act as if you were disabled, rather than dying. You must make this decision as soon as you are reduced to negative hit points (even if it isn’t your turn). If you do not choose to act as if you were disabled, you immediately fall unconscious.

When using this feat, you are [[rangoric-srd/rules/conditions/Staggered (Condition)|staggered]]. You can take a move action without further injuring yourself, but if you perform any standard action (or any other action deemed as strenuous, including some free or swift actions, such as casting a quickened spell) you take 1 point of damage after completing the act. If your hit points fall low enough to [[rangoric-srd/combat/Injury and Death#^death|kill you]], you immediately die.

**Normal**: A character without this feat who is reduced to negative hit points is unconscious and dying.

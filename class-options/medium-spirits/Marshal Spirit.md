---
srd-type: "class-option"
section: "Class Options"
option-type: "medium-spirit"
class: ["Medium"]
tags: [option-type/medium-spirit]
status: draft
pi-review: 2026-11-17
cards:
  - id: marshal-spirit
    name: "Marshal Spirit"
    tags: [option-type/medium-spirit]
    decks:
      - id: medium-spirit-power-lesser
        name: "Lesser Spirit Power"
        cards: [marshal-spirit-marshals-order]
      - medium-spirit-power-intermediate
      - medium-spirit-power-greater
      - medium-spirit-power-supreme
  - id: marshal-spirit-marshals-order
    name: "Marshal’s Order"
    tags: [medium-spirit-power/lesser]
  - id: marshal-spirit-inspiring-call
    name: "Inspiring Call"
    tags: [medium-spirit-power/intermediate]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marshal-spirit-marshals-order
        count: 1
  - id: marshal-spirit-decisive-strike
    name: "Decisive Strike"
    tags: [medium-spirit-power/greater]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marshal-spirit-inspiring-call
        count: 1
  - id: marshal-spirit-legendary-marshal
    name: "Legendary Marshal"
    tags: [medium-spirit-power/supreme]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marshal-spirit-decisive-strike
        count: 1
---

# Marshal Spirit

_A legend of [[rangoric-srd/classes/Medium (Class)#^medium-spirit|spirits]] for the [[rangoric-srd/classes/Medium (Class)|medium]]._ A marshal spirit is a towering presence and an inspiration to others.

**Spirit Bonus**: When you channel a marshal, your spirit bonus applies on Charisma checks and Charisma-based skill checks, as well as on spirit surge rolls. This allows the bonus to apply twice to the total result if you use a spirit surge on a Charisma check or on a Charisma-based skill check. ^marshal-spirit-bonus

**Seance Boon**: Choose a seance boon from any of the other legends to benefit from. When using the [[rangoric-srd/classes/Medium (Class)#^medium-shared-seance|shared seance]] class feature, each participant can choose a different boon. ^marshal-seance-boon

**Favored Locations**: Council rooms, stages, theaters, throne rooms.

**Influence Penalty**: You take a penalty equal to your spirit bonus on Wisdom checks and Wisdom-based skill checks. Additionally, if you are not at least nominally in charge of your present allies, you lose the marshal’s spirit bonus and seance boon. ^marshal-influence-penalty

**Taboos**: Choose one: you may not allow yourself or your allies to prevent a fleeing enemy from escaping (this applies only to enemies seeking to escape, not to those retreating to alert others or fight again from a better position); you may never leave an ally behind or allow yourself or your allies to sacrifice another ally, even a summoned creature; you must embrace any opportunity to spread the legend of yourself and your allies, even when a low profile would be helpful. ^marshal-taboos

## Spirit Powers

**Marshal’s Order (Lesser, Su)**: You can use your spirit surge on attack rolls, defenses, ability checks, [[rangoric-srd/rules/Concentration (Check)|concentration checks]], and skill checks rolled by you or any allies who participated in your seance as long as you have line of sight and line of effect, and are within 30 feet of the chosen ally. You can still use spirit surge only once per round. ^marshals-order

**Inspiring Call (Intermediate, Su)**: As a standard action, you can grant all allies who can see and hear you a competence bonus equal to your spirit bonus on either defenses or attack and damage rolls. You choose which bonus to grant each time you use inspiring call. This ability lasts for 1 round. If you have the decisive strike greater spirit power, you can use inspiring call as a move action. If you have the legendary marshal supreme spirit power, you can use inspiring call as a swift action. ^inspiring-call

**Decisive Strike (Greater, Su)**: You can allow the marshal to gain 1 point of influence over you as a swift action to allow an ally within 30 feet who can see and hear you to make a single melee or ranged attack during your turn. You can use this ability as a standard action to instead allow the ally to perform any standard action. ^decisive-strike

**Legendary Marshal (Supreme, Su)**: You can use a lesser spirit surge without incurring influence. This lesser surge adds a maximum of 1d6 to the roll and does not apply your spirit bonus, regardless of other effects or abilities you have that alter your spirit surge. A lesser surge still counts as a spirit surge for the purpose of the limit of one spirit surge per round, but it does not consume any free uses of spirit surge you may have from effects such as taboo. ^legendary-marshal

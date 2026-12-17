---
srd-type: "class-option"
section: "Class Options"
option-type: "psychic-discipline"
class: ["Psychic"]
phrenic-pool-ability: "Wisdom"
tags: [option-type/psychic-discipline]
status: draft
pi-review: 2026-11-17
cards:
  - id: faith-discipline
    name: "Faith Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: faith-discipline-powers
        name: "Discipline Powers"
        cards: [faith-discipline-deity, faith-discipline-divine-energy]
      - id: faith-discipline-power-resilience-of-the-faithful
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/resilience-of-the-faithful
            value: query-psychic-discipline-power-5
      - id: faith-discipline-power-prayer-aura
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/prayer-aura
            value: query-psychic-discipline-power-13
  - id: faith-discipline-deity
    name: "Deity"
    tags: [psychic-discipline-power]
  - id: faith-discipline-divine-energy
    name: "Divine Energy"
    tags: [psychic-discipline-power]
  - id: faith-discipline-resilience-of-the-faithful
    name: "Resilience of the Faithful"
    tags: [psychic-discipline-power, psychic-discipline-power/resilience-of-the-faithful]
  - id: faith-discipline-prayer-aura
    name: "Prayer Aura"
    tags: [psychic-discipline-power, psychic-discipline-power/prayer-aura]
---

# Faith Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

Your belief in a higher power fuels your psychic abilities. Whether your mental abilities truly come to you as a divine gift or are simply enhanced by the power of your belief, none can say. In many ways, you resemble a divine caster, and prayers often factor into your casting of psychic spells.

**Phrenic Pool Ability**: Wisdom.

**Bonus Spells**: _[[rangoric-srd/spells/Bless|bless]]_ (1st), _[[rangoric-srd/spells/Spiritual Weapon|spiritual weapon]]_ (4th), _[[rangoric-srd/spells/Magic Vestment|magic vestment]]_ (6th), _[[rangoric-srd/spells/Guardian of Faith|guardian of faith]]_ (8th), _[[rangoric-srd/spells/Commune|commune]]_ (10th), _[[rangoric-srd/spells/Psychic Surgery|psychic surgery]]_ (12th), _[[rangoric-srd/spells/Scrying, Greater|greater scrying]]_ (14th), _[[rangoric-srd/spells/Planar Ally, Greater|greater planar ally]]_ (16th), _[[rangoric-srd/spells/Miracle|miracle]]_ (18th).

## Discipline Powers

Your powers serve to protect or cure you and your allies.

**Deity (Ex)**: At 1st level, choose a deity to worship. Your alignment must remain within one step of your deity’s or you lose access to all this discipline’s bonus spells and discipline powers.

**Divine Energy**: You can channel spell energy into cure or inflict spells. This ability functions similarly to the [[rangoric-srd/classes/Cleric|cleric]]’s ability to spontaneously cast cure or inflict spells, and the type of spells you can convert depends on your alignment in the same way. The cure or inflict spells don’t count as being on your psychic spell list for the purposes of any other effects. Each day, you can convert up to one spell from each spell level you can cast. Each time you use this ability to convert a spell, you regain 1 point in your phrenic pool. The maximum number of points you can regain in this way per day is equal to your Wisdom modifier.

**Resilience of the Faithful (Su)**: At 5th level, you gain a +2 resistance bonus on all defenses. This bonus increases by 1 for every 5 levels you possess beyond 5th.

**Prayer Aura (Su)**: At 13th level, as a free action, you can extend an aura around you to bolster your allies and make your enemies less effective. You can use this aura for a number of rounds per day equal to your psychic level. These rounds don’t need to be consecutive. This functions as the _[[rangoric-srd/spells/Prayer|prayer]]_ spell, granting your allies a +1 luck bonus on attack rolls, weapon damage rolls, defenses, and skill checks and imposing a –1 penalty on your enemies’ rolls and defenses of those types. If you are chaotic, lawful, good, or evil, the penalty from your aura changes to –2 against creatures of an opposing alignment. The penalty doesn’t change further for a creature that opposes you on two alignment axes (such as a chaotic evil creature fighting a lawful good psychic).

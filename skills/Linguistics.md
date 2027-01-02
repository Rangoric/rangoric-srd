---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-22
tags: [flavor]
cards:
  - id: linguistics-rank
    name: "Linguistics Rank"
    tags: [skill-rank, flavor]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: linguistics-rank
        minimum: 1
    on: Linguistics
    type: ranks
    magnitude: 1
  - id: query-skill-linguistics-trained
    name: "Linguistics Trained"
    tags: [query]
    steps:
      - add-value: Linguistics
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-linguistics-class-bonus
    name: "Linguistics Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-linguistics-trained
      - multiply: 3
  - id: query-skill-linguistics-ability
    name: "Linguistics Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-linguistics
    name: "Linguistics"
    tags: [query]
    steps:
      - add-value: Linguistics
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-linguistics-ability
      - add-query: query-skill-linguistics-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-linguistics
    name: "Class Skill: Linguistics"
    tags: [flavor-class-skill]
    on: Linguistics
    type: flavor-class-skill
    magnitude: 2
  - id: query-bonus-languages
    name: "Bonus Languages"
    tags: [query]
    steps:
      - add-value: Bonus Languages
        sum-of: [untyped]
      - add-query: query-intelligence-bonus-languages
  - id: query-intelligence-bonus-languages
    name: "Bonus Languages from Intelligence"
    tags: [query]
    steps:
      - add-value: Intelligence
        best-of: [base]
        sum-of: [ancestry]
      - divide: 2
      - subtract: 5
      - at-least: 0
  - id: query-linguistics-languages
    name: "Linguistics Languages"
    tags: [query]
    steps:
      - add-value: Linguistics
        sum-of: [ranks]
      - divide-query: query-linguistics-ranks-per-language
  - id: query-linguistics-ranks-per-language
    name: "Linguistics Ranks per Language"
    tags: [query]
    steps:
      - add-value: Linguistics Ranks per Language
        best-of: [base]
      - at-least: 2
  - id: bonus-language
    name: "Bonus Language"
    tags: [bonus-language, unique]
    pick-tags: [language]
    prerequisites:
      - query: query-bonus-language-option
        about: pick
        minimum: 1
      - query: query-language-known
        about: pick
        maximum: 0
      - query: query-secret-language
        about: pick
        maximum: 0
    on: Known Language
    type: base
    magnitude: 1
    for: pick
  - id: linguistics-language
    name: "Linguistics Language"
    tags: [linguistics-language, unique]
    pick-tags: [language]
    prerequisites:
      - query: query-language-known
        about: pick
        maximum: 0
      - query: query-secret-language
        about: pick
        maximum: 0
    on: Known Language
    type: base
    magnitude: 1
    for: pick
  - id: query-bonus-language-option
    name: "Bonus Language Option"
    tags: [query]
    steps:
      - add-value: Bonus Language Option
        best-of: [base]
  - id: query-language-known
    name: "Known Language"
    tags: [query]
    steps:
      - add-value: Known Language
        best-of: [base]
  - id: query-secret-language
    name: "Secret Language"
    tags: [query]
    steps:
      - count-subject-tags: secret-language
---

# Linguistics

Linguistics covers languages: speaking them, reading them, reading lips, and working out writing in a language you don’t know or in an old or incomplete form. It joins Decipher Script and Speak Language.

## Deciphering Scripts

**Check**: You can decipher writing in an unfamiliar language or a message written in an incomplete or archaic form. The base DC is 20 for the simplest messages, 25 for standard texts, and 30 or higher for intricate, exotic, or very old writing.

If the check succeeds, you understand the general content of a piece of writing about one page long (or the equivalent). If the check fails, make a DC 5 Wisdom check to see if you avoid drawing a false conclusion about the text. (Success means that you do not draw a false conclusion; failure means that you do.)

Both the Linguistics check and (if necessary) the Wisdom check are made secretly, so that you can’t tell whether the conclusion you draw is true or false.

**Action**: Deciphering the equivalent of a single page of script takes 1 minute (ten consecutive full actions).

**Try Again**: No.

### Advanced Uses

The character can decipher magic scrolls.

| Task                                                                                   | DC                       |
| -------------------------------------------------------------------------------------- | ------------------------ |
| Decipher a written spell (such as a scroll) without using read magic. One try per day. | 50 + 5 times spell level |

## Reading Lips

**Check**: To understand what someone is saying by reading lips, you must be within 30 feet of the speaker, be able to see him or her speak, and understand the speaker’s language. The base DC is 15, but it increases for complex speech or an inarticulate speaker. You must maintain a line of sight to the lips being read.

If the check succeeds, you can understand the general content of a minute’s worth of speaking, but you usually still miss certain details. If the check fails by 4 or less, you can’t read the speaker’s lips. If the check fails by 5 or more, you draw some incorrect conclusion about the speech. The check is rolled secretly, so that you don’t know whether you succeeded or missed by 5.

**Action**: You must concentrate for a full minute before making the check, and you can’t perform any other action (other than moving at up to half speed) during this minute.

**Try Again**: Yes. You can attempt to read lips once per minute.

### Advanced Uses

| Task                                       | DC Modifier |
| ------------------------------------------ | ----------- |
| Read lips while moving at up to full speed | +20         |
| Pronounce unfamiliar language              | +20         |

_Pronounce Unfamiliar Language_: This use of the skill allows a character to repeat the speech of an observed creature, potentially allowing a comrade to translate the speech. It doesn’t grant the character any ability to understand the language spoken.

## Languages

Languages work as follows.

- You start at 1st level knowing one or two languages (based on your ancestry), plus an additional number of languages equal to your starting Intelligence bonus.
- Every second rank you have in Linguistics (2nd, 4th, 6th, and so on) also gives you a new language that you can speak.
- There are no checks to speak a language. You either know it or you don’t.
- Every character can read and write any language they speak. Each language has an alphabet, though sometimes several spoken languages share a single alphabet.

**Table: Common Languages and Their Alphabets**

| Language           | Typical Speakers                                                                                                                               | Alphabet      |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| Aboleth            | Aboleths                                                                                                                                       | —             |
| Abyssal            | Demons, chaotic evil outsiders                                                                                                                 | Infernal      |
| Adlet              | Adlets                                                                                                                                         | —             |
| Aklo               | Derros, inhuman or otherworldly monsters, evil fey                                                                                             | —             |
| Aquan              | Water-based creatures                                                                                                                          | Elven         |
| Asherake           | [[rangoric-srd/monsters/Asherake\|Asherakes]]                                                                                                  | —             |
| Auran              | Air-based creatures                                                                                                                            | Draconic      |
| Boggard            | Boggards                                                                                                                                       | —             |
| Catfolk            | Catfolk                                                                                                                                        | —             |
| Celestial          | Good outsiders                                                                                                                                 | Celestial     |
| Common             | Humans, halflings, half-elves, half-orcs                                                                                                       | Common        |
| Cyclops            | Cyclopes                                                                                                                                       | —             |
| Dover              | [[rangoric-srd/monsters/Dover\|Dover]]                                                                                                         | —             |
| Draconic           | Kobolds, troglodytes, lizardfolk, dragons                                                                                                      | Draconic      |
| Drow Sign Language | Drow                                                                                                                                           | None (signed) |
| Druidic            | Druids, shifters, [[rangoric-srd/monsters/leshys/Leshy\|leshys]] (only)                                                                        | Druidic       |
| Dwarven            | Dwarves                                                                                                                                        | Dwarven       |
| Elven              | Elves                                                                                                                                          | Elven         |
| Fae                | Fey (their own dialect of Sylvan)                                                                                                              | Elven         |
| Garuda             | Garudas                                                                                                                                        | —             |
| Giant              | Ogres, giants                                                                                                                                  | Dwarven       |
| Gnome              | Gnomes                                                                                                                                         | Dwarven       |
| Goblin             | Goblins, hobgoblins, bugbears                                                                                                                  | Dwarven       |
| Gnoll              | Gnolls                                                                                                                                         | Common        |
| Grimlock           | Grimlocks                                                                                                                                      | —             |
| Grippli            | Gripplis                                                                                                                                       | —             |
| Grump              | [[rangoric-srd/monsters/Grumpet\|Grumpets]]                                                                                                    | —             |
| Halfling           | Halflings                                                                                                                                      | Common        |
| Ignan              | Fire-based creatures                                                                                                                           | Draconic      |
| Infernal           | Devils, lawful evil outsiders                                                                                                                  | Infernal      |
| Ith'n Ya'roo       | [[rangoric-srd/monsters/Ith'n Ya'roo\|Ith'n ya'roo]]                                                                                           | —             |
| Kasatha            | Kasathas                                                                                                                                       | —             |
| Knük               | [[rangoric-srd/monsters/Knük\|Knük]]                                                                                                           | —             |
| Maenad             | Maenads                                                                                                                                        | —             |
| Nightling          | [[rangoric-srd/monsters/Nightling\|Nightlings]]                                                                                                | —             |
| Orc                | Orcs                                                                                                                                           | Dwarven       |
| Picker             | [[rangoric-srd/monsters/Picker\|Pickers]]                                                                                                      | —             |
| Protean            | Proteans, chaotic neutral outsiders                                                                                                            | —             |
| Sahuagin           | Sahuagin                                                                                                                                       | —             |
| Shadow             | Bogies                                                                                                                                         | —             |
| Shae               | Shaes                                                                                                                                          | —             |
| Sphinx             | Sphinxes, maftets                                                                                                                              | —             |
| Strix              | Strix                                                                                                                                          | —             |
| Sylvan             | [[rangoric-srd/monsters/nymphs/Dryad\|Dryads]], [[rangoric-srd/monsters/Brownie\|brownies]], [[rangoric-srd/monsters/Leprechaun\|leprechauns]] | Elven         |
| Tengu              | Tengus                                                                                                                                         | —             |
| Terran             | Xorns and other earth-based creatures                                                                                                          | Dwarven       |
| Undercommon        | Drow                                                                                                                                           | Elven         |
| Valco              | Valcos                                                                                                                                         | —             |
| Vanaran            | Vanaras                                                                                                                                        | —             |
| Vishkanya          | Vishkanyas                                                                                                                                     | —             |
| Vogel              | [[rangoric-srd/monsters/Vogel\|Vogels]]                                                                                                        | —             |
| Xeph               | Xephs                                                                                                                                          | —             |
| Yithian            | Yithians                                                                                                                                       | —             |

**Fae** is the fey’s own dialect of Sylvan. A character who knows Sylvan but not Fae can make out the nuances of Fae with a DC 18 Linguistics check. ^fae

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: You can use Linguistics instead of Sense Motive to intercept and interpret secret messages (as the Deception skill). You gain a +1 insight bonus on Perception and Engineering checks to detect or disarm written magical traps*.* This bonus increases by 1 for every 5 ranks beyond 5 you possess in Linguistics.

**10 Ranks**: If you succeed at a Linguistics check by at least 10 when examining writing, you can learn the precise meaning rather than general content, and you never draw false conclusions on a failed check. A successful DC 30 Linguistics check reveals the general meaning of speech, a successful DC 35 check reveals 1d4 pieces of specific information, and a successful DC 40 check reveals exact meaning.

**15 Ranks**: You can decipher magical writings (as read magic) by succeeding at a Linguistics check (DC = 25 + caster level). If you identify a written magical trap in this way, you gain a +2 circumstance bonus on Engineering checks to disarm it.

**20 Ranks**: You can attempt to decipher magical or nonmagical text at a rate of one page per round. If you instead spend 1 minute per page, [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the better result]].

## Occult Unlocks

Occult skill unlocks need the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat; see [[rangoric-srd/skills/Skills Overview#^occult-unlocks|Occult Skill Unlocks]] for who can use them and how often.

### Automatic Writing

You can produce mysterious writing about the immediate future, under the influence of enigmatic guiding spirits or by unleashing your subconscious intuition.

**Items that help**: an [[rangoric-srd/equipment/gear/Automatic Writing Planchette|automatic writing planchette]], a [[rangoric-srd/equipment/gear/Talking Board|talking board]], [[rangoric-srd/equipment/alchemical-items/Magnetized Paper|magnetized paper]], a [[rangoric-srd/magic-items/wondrous-items/Magic Talking Board|magic talking board]], a [[rangoric-srd/magic-items/wondrous-items/Sensory Deprivation Hood|sensory deprivation hood]].

**Check**: Once per week, you can spend 1 hour posing questions while your hand unconsciously scribbles messages of varying legibility and accuracy. At the end of the hour, you attempt a Linguistics check to decipher their meanings. If you succeed, you gain information as though you had cast _[[rangoric-srd/spells/Augury|augury]]_. If you have 10 or more ranks in Linguistics, you can attempt a higher DC check to gain information as though you had cast _[[rangoric-srd/spells/Divination|divination]]_ instead. The chance of producing coherent or meaningful writing equals 60% plus 5% for every 1 by which your check result exceeds the DC (to a maximum of 90%). You choose which DC you’re trying to meet before you attempt the check. The GM rolls the check and the d% roll secretly, so you can’t tell whether the messages are accurate.

| Writing Results | Ranks Required | DC  |
| --------------- | -------------- | --- |
| As _augury_     | 1              | 20  |
| As _divination_ | 10             | 30  |

**Action**: Automatic writing takes 1 hour.

**Try Again**: Yes. You can try to learn more about a subject, but you can still attempt only one check per week.

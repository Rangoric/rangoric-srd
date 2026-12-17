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
  - id: lore-discipline
    name: "Lore Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: lore-discipline-powers
        name: "Discipline Powers"
        cards: [lore-discipline-illuminating-answers, lore-discipline-mnemonic-cache]
      - id: lore-discipline-power-superior-automatic-writing
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/superior-automatic-writing
            value: query-psychic-discipline-power-5
      - id: lore-discipline-power-memory-palace
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/memory-palace
            value: query-psychic-discipline-power-13
  - id: lore-discipline-illuminating-answers
    name: "Illuminating Answers"
    tags: [psychic-discipline-power]
  - id: lore-discipline-mnemonic-cache
    name: "Mnemonic Cache"
    tags: [psychic-discipline-power]
  - id: lore-discipline-superior-automatic-writing
    name: "Superior Automatic Writing"
    tags: [psychic-discipline-power, psychic-discipline-power/superior-automatic-writing]
  - id: lore-discipline-memory-palace
    name: "Memory Palace"
    tags: [psychic-discipline-power, psychic-discipline-power/memory-palace]
---

# Lore Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

By collecting expert information and reading all sorts of treatises and chapbooks on occult subjects, you learn proper techniques and rituals to empower your mental abilities. Your abilities become stronger through study and science, not instinct.

**Phrenic Pool Ability**: Wisdom.

**Bonus Spells**: _[[rangoric-srd/spells/Comprehend Languages|comprehend languages]]_ (1st), _[[rangoric-srd/spells/Hypercognition (Spell)|hypercognition]]_ (4th), _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ (6th), _[[rangoric-srd/spells/Mind Probe (Spell)|mind probe]]_ (8th), _[[rangoric-srd/spells/Retrocognition|retrocognition]]_ (10th), _[[rangoric-srd/spells/Legend Lore|legend lore]]_ (12th), _[[rangoric-srd/spells/Arcane Sight, Greater|greater arcane sight]]_ (14th), _[[rangoric-srd/spells/Moment of Prescience|moment of prescience]]_ (16th), _[[rangoric-srd/spells/Divide Mind|divide mind]]_ (18th).

## Discipline Powers

Your powers relate to your extensive knowledge and your ability to alter and adapt your memory.

**Illuminating Answers (Su)**: You can glean deeper truths from advice you magically obtain, even if the information itself is specious. When you use a spell or spell-like ability that allows you to get answers to questions (such as _[[rangoric-srd/spells/Augury|augury]]_, _[[rangoric-srd/spells/Blood Biography|blood biography]]_, or _[[rangoric-srd/spells/Contact Other Plane|contact other plane]]_) and get at least one answer, you regain 1 point in your phrenic pool. You regain this point even if the answer is false or vague. The maximum number of points you can regain in this way per day is equal to your Wisdom modifier.

**Mnemonic Cache (Su)**: You can memorize a piece of information and later recall it perfectly. Your mnemonic cache can hold roughly 10 pages of written information, including images and maps, or 30 minutes’ worth of speech or music. (Memorizing music doesn’t confer the ability to perform it properly.) The amount you can store increases by 5 pages and 5 minutes at 2nd level, and at every psychic level thereafter. You can hold only one piece of information in your mnemonic cache at a time. The information doesn’t go away when you recall it, but when you put a new piece of information in the cache, the old piece becomes as imperfect as any other memory. Memorizing magical writing (such as a scroll or a page from a spellbook) doesn’t confer the ability to borrow, duplicate, or retain any of the magic in the writing. You could reproduce the spell in writing to allow someone who prepares spells from a spellbook to prepare it, though this functions as using a borrowed spellbook for anyone other than you. If you’re in telepathic contact with another creature (through _[[rangoric-srd/spells/Telepathic Bond|telepathic bond]]_, for example), you can transfer the information directly into its mind as a free action. For this creature, the information functions like a normal memory, not one with perfect clarity.

You can attempt to sequester a written magical trap (such as _[[rangoric-srd/spells/Explosive Runes|explosive runes]]_ or _[[rangoric-srd/spells/Sepia Snake Sigil|sepia snake sigil]]_) in your mnemonic cache and destroy it. Treat this as an [[rangoric-srd/skills/Engineering|Engineering]] check to disarm a magical trap (as though you had the [[rangoric-srd/classes/Rogue#^rogue-trapfinding|trapfinding]] class feature). Your bonus on this roll is equal to either your Engineering modifier or the sum of 5 + your psychic level + your Wisdom modifier, whichever is higher. If you succeed, instead of being disabled, the trap is erased and destroyed. This ability can’t destroy symbol traps; it functions only if written text is involved.

**Superior Automatic Writing (Ex)**: At 5th level, when attempting checks for the [[rangoric-srd/skills/Linguistics#Automatic Writing|automatic writing]] occult skill unlock, you can treat your psychic level + your Wisdom bonus as your number of [[rangoric-srd/skills/Linguistics|Linguistics]] skill ranks. At 8th level, you gain an additional option when using automatic writing, and can attempt a DC 35 check to gain information as though you’d used _[[rangoric-srd/spells/Commune|commune]]_ instead of _[[rangoric-srd/spells/Augury|augury]]_ or _[[rangoric-srd/spells/Divination|divination]]_. This type of _commune_ requires no material component, and the duration equals 1 round per psychic class level you possess. You connect to a distant being of great intellect, a fragment of the Akashic Record, or a similar bastion of knowledge instead of to a deity.

**Memory Palace (Su)**: At 13th level, you mentally construct an extradimensional library to house mental constructs representing the volumes of lore you’ve studied. This ability functions as _[[rangoric-srd/spells/Mage’s Magnificent Mansion|mage’s magnificent mansion]]_, with the following adjustments: the memory palace is limited in size to a number of 10-foot cubes equal to your psychic level; your memory palace doesn’t contain any furniture other than bookcases and a few desks and sofas where you and your visitors can study; and there is no food within, though the memory palace does contain a number of unseen servants equal to 1/2 your psychic level, which function solely as librarians. The library keeps the same layout each time you summon it, though you can alter its appearance each time you gain a level or by spending 15 minutes concentrating. You can reshape the memory palace in your mind, so it doesn’t need to currently be in effect for you to alter it. You can create your memory palace once per day.

Choose one [[rangoric-srd/skills/Knowledge|Knowledge skill]] when you gain this ability. Consulting your memory palace gives anyone who studies within—including you—a +4 circumstance bonus on checks with that skill, and the memory palace counts as an extensive library for people attempting checks with that skill untrained. You gain a +2 circumstance bonus on checks with the chosen skill when you’re not consulting the palace (including when the palace isn’t in effect). At 14th level and at each additional level thereafter, choose another Knowledge skill to which your memory palace’s library bonuses apply.

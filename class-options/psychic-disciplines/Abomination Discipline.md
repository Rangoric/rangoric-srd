---
srd-type: "class-option"
section: "Class Options"
option-type: "psychic-discipline"
class: ["Psychic"]
phrenic-pool-ability: "Charisma"
tags: [option-type/psychic-discipline]
status: draft
pi-review: 2026-11-17
cards:
  - id: abomination-discipline
    name: "Abomination Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: abomination-discipline-powers
        name: "Discipline Powers"
        cards: [abomination-discipline-dark-half]
      - id: abomination-discipline-power-morphic-form
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/morphic-form
            value: query-psychic-discipline-power-5
      - id: abomination-discipline-power-psychic-safeguard
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/psychic-safeguard
            value: query-psychic-discipline-power-13
  - id: abomination-discipline-dark-half
    name: "Dark Half"
    tags: [psychic-discipline-power]
  - id: abomination-discipline-morphic-form
    name: "Morphic Form"
    tags: [psychic-discipline-power, psychic-discipline-power/morphic-form]
  - id: abomination-discipline-psychic-safeguard
    name: "Psychic Safeguard"
    tags: [psychic-discipline-power, psychic-discipline-power/psychic-safeguard]
---

# Abomination Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

Your mind is impure, tainted by outside forces. These might be monstrous ancestors whose blood still flows within you, or powerful and unknowable psychic forces that intrude upon your mind. Like a psychic disease, this influence consumes part of your brain, creating a dark counterpart to your normal self. Every time you call forth a psychic spell, you’re drawing on this dangerous force—and potentially giving it a greater hold on you. This malign influence might stem from creatures like rakshasas and aboleths, or perhaps malign entities that dwell in the voids between the stars.

**Phrenic Pool Ability**: Charisma.

**Bonus Spells**: _[[rangoric-srd/spells/Ray of Enfeeblement|ray of enfeeblement]]_ (1st), _[[rangoric-srd/spells/Alter Self|alter self]]_ (4th), _[[rangoric-srd/spells/Excruciating Deformation|excruciating deformation]]_ (6th), _[[rangoric-srd/spells/Black Tentacles|black tentacles]]_ (8th), _[[rangoric-srd/spells/Explode Head|explode head]]_ (10th), _[[rangoric-srd/spells/Repulsion|repulsion]]_ (12th), _[[rangoric-srd/spells/Insanity (Spell)|insanity]]_ (14th), _[[rangoric-srd/spells/Orb of the Void|orb of the void]]_ (16th), _[[rangoric-srd/spells/Telekinetic Storm|telekinetic storm]]_ (18th).

## Discipline Powers

Your powers allow the dark influences to take over, and it can be difficult to come back from the brink.

**Dark Half (Su)**: By allowing the dark forces to overcome you, you can enter a state of instinctual cruelty as a swift action. While you’re manifesting your dark half, you increase the DCs of your psychic spells by 1, gain a +2 morale bonus on Will Defense, and become immune to fear effects. Whenever you cast a spell that deals damage while manifesting your dark half, you can cause one creature that took damage from the spell to also take 1 point of [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]] damage. The amount of bleed damage increases to 2 points at 5th level and to 1d6 points at 13th level. While manifesting your dark half, you can’t use any Charisma-, Dexterity-, or Intelligence-based skills (except [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Animal Handling|Animal Handling]] and [[rangoric-srd/skills/Intimidation|Intimidation]]) or any ability that requires patience or concentration other than casting spells using psychic magic, using phrenic amplifications, or attempting to return to normal. You can attempt to return to your normal self as a free action, but must succeed at a [[rangoric-srd/rules/Concentration (Check)|concentration check]] with a DC equal to 10 + your caster level. If you fail, you continue to manifest your dark half and can’t attempt to change back for 1 round. You can manifest your dark half for a number of rounds per day equal to 3 + 1/2 your psychic level + your Charisma modifier; when these rounds are expended, you return to your normal self without requiring a concentration check.

**Morphic Form (Ex)**: At 5th level, while manifesting your dark half, you gain [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|DR]] 5. This damage reduction can be overcome by a random type of damage each time you manifest your dark half, determined by rolling on the table below.

| d%     | Damage Reduction |
| ------ | ---------------- |
| 1–35   | DR 5/bludgeoning |
| 36–60  | DR 5/cold iron   |
| 61–100 | DR 5/magic       |

**Psychic Safeguard (Su)**: At 13th level, you project constant mental defenses, gaining [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]] equal to 8 + your caster level. While manifesting your dark half, this spell resistance increases to 16 + your caster level.

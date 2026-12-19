---
srd-type: "spell"
section: "Spells"
school: "Abjuration"
level:
  - "Psy 8"
  - "Sor/Wiz 8"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Close (25 ft. + 5 ft./2 levels)"
effect: "Wall 4 ft./level wide, 2 ft./level high"
duration: "10 min./level (D)"
defense: "See text"
spell-resistance: "See text"
tags: [school/abjuration]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: spell-prismatic-wall
    base: spell
    name: "Prismatic Wall"
    tags: [spell-level/psychic-8, spell-level/sorcerer-wizard-8, school/abjuration]
    action-type: standard
---

# Prismatic Wall

_Abjuration_

- **Level**: Psy 8, Sor/Wiz 8
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Effect**: Wall 4 ft./level wide, 2 ft./level high
- **Duration**: 10 min./level (D)
- **Defense**: See text
- **Spell Resistance**: See text

Prismatic wall creates a vertical, opaque wall—a shimmering, multicolored plane of light that protects you from all forms of attack. The wall flashes with seven colors, each of which has a distinct power and purpose. The wall is immobile, and you can pass through and remain near the wall without harm. Any other creature with less than 8 HD that is within 20 feet of the wall is [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]] by the colors for 2d4 rounds if it looks at the wall.

The wall’s maximum proportions are 4 feet wide per caster level and 2 feet high per caster level. A prismatic wall spell cast to materialize in a space occupied by a creature is disrupted, and the spell is wasted.

Each color in the wall has a special effect. The accompanying table shows the seven colors of the wall, the order in which they appear, their effects on creatures trying to attack you or pass through the wall, and the magic needed to negate each color.

The wall can be destroyed, color by color, in consecutive order, by casting the specified spells on the wall; however, the first color must be brought down before the second can be affected, and so on. A rod of cancellation or a mage’s disjunction spell destroys a prismatic wall, but an antimagic field fails to penetrate it. Dispel magic and greater dispel magic can only be used on the wall once all the other colors have been destroyed. Spell resistance is effective against a prismatic wall, but the caster level check must be repeated for each color present.

Prismatic wall can be made permanent with a permanency spell.

| Color  | Order | Effect of Color                                                                                                                                                                            | Negated By                           |
| ------ | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------ |
| Red    | 1st   | Stops nonmagical ranged weapons. Deals 20 points of fire damage (vs Reflex; a miss halves).                                                                                                | Cone of cold                         |
| Orange | 2nd   | Stops magical ranged weapons. Deals 40 points of acid damage (vs Reflex; a miss halves).                                                                                                   | Gust of wind                         |
| Yellow | 3rd   | Stops poisons, gases, and petrification. Deals 80 points of electricity damage (vs Reflex; a miss halves).                                                                                 | Disintegrate                         |
| Green  | 4th   | Stops breath weapons. [[rangoric-srd/rules/afflictions/Green Prismatic Poison\|Poison]] (frequency 1/round for 6 rounds; effect death/1 Con damage; cure 2 consecutive Fortitude Defense). | Passwall                             |
| Blue   | 5th   | Stops divination and mental attacks. Turned to stone (vs Fortitude).                                                                                                                       | Magic missile                        |
| Indigo | 6th   | Stops all spells. Become insane, as insanity spell (vs Will).                                                                                                                              | Daylight                             |
| Violet | 7th   | Energy field destroys all objects and effects. (1) Creatures sent to another plane (vs Will).                                                                                              | Dispel magic or greater dispel magic |

1 _The violet effect makes the special effects of the other six colors redundant, but these six effects are included here because certain magic items can create prismatic effects one color at a time, and spell resistance might render some colors ineffective (see above)._

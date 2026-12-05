---
tags: [overview]
started: 2026-10-30
---

# Tag Register

Every name the SRD uses to sort its notes and cards, and what it is for. Each name has one note in `tags/`, and the base below lists them all. A new name is added by adding its note, in the same change that first uses it: the "Check notes" check fails a note that uses a name with no note (its `srd-type`, a tag or a card tag). How Obsidian handles tags is in [Tags - Obsidian Help](https://obsidian.md/help/tags); its Tags pane shows how many notes carry each one.

## How names are written

- **One name, one meaning, everywhere** (2026-12-04): a name means the same thing as a note's `srd-type`, as a note tag and as a card tag. The `feat` kind of note and the `feat` card tag are the same idea. Two different ideas never share a name.
- **`srd-type` is the note's kind**; tags say what else it is or belongs to. A note that is two kinds at once takes the second as a tag (a bear trap is `srd-type: trap` with the tag `gear`).
- **Lowercase, no prefix**: `knowledge`, not `Knowledge` or `rangoric/knowledge`. Game tags are only used in this SRD.
- **In rule text, with a capital**: "Knowledge skills", "Flavor skills".
- **No spaces.** A name with two words takes a hyphen, such as `item-creation`.
- **Nested tags make a family**: `weapon-group/axes`. A family has one note, listing its values.
- **A slot names the part of the body**, not the form of the item: an item worn at the waist has the slot `waist` and, as a belt, `belt`. A slot and a form share a name only when they are the same thing (`ring`, `armor`).
- **Card tags come from the same list** ([[Card Frontmatter]]): a card's tags, a deck's `accepts`, and the tags in capacity rows and `for-tags` all use these names.
- **A name that carries a rule** gets a home note that sets the rule out, linked from its tag note.
- **No counts**: they went stale (2026-12-04). Obsidian's Tags pane counts live.

## Keep an eye on

- **Overlaps.** If two names mean nearly the same thing, merge them.
- **Families.** If a word starts meaning different things on different kinds of notes, it splits into names of its own or a family.

## Tags

![[rangoric-srd/tags/Tags Index.base#All tags]]

## Candidates for later

Every note is to get its tags (Wilson, 2026-12-05). Spells, occult rituals, stars, constellations and words of power have tags for their school, subschool and descriptors, powers for their discipline, subdiscipline and descriptors, monsters for their type and subtypes, and class options, traits, afflictions, traps and monster abilities for the property that sorts them (`option-type/archetype`, `ability-type/su`). Notes with nothing to sort them by yet, such as classes, races and rules text, have none.

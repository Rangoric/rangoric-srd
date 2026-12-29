# Rangoric SRD

Wilson's combined rules for a series of games: one version of each rule, drawn from Open Game Content and adjusted
piecemeal.
It's an Obsidian vault folder; start at [Rangoric SRD.md](Rangoric%20SRD.md).

The content is Open Game Content under the Open Game License 1.0a, except what is declared Product Identity. The
license, each source's Section 15 notice and Rangoric's Product Identity declaration are in
[legal/Legal.md](legal/Legal.md).

Changes arrive as pull requests, one per batch of work, each reviewed before it's merged. The commit history records
every change.

## Note rules

Every note has these, except the root notes (this README, Rangoric SRD, the Tag Register and Card Frontmatter) and `legal/`. What each key means is in [Rangoric SRD's Properties](Rangoric%20SRD.md#properties). Each folder's
`<Folder> Note Rules.md` says what its own notes look like, and the "Check notes" workflow checks both. A note that
doesn't meet them yet is marked `sweep: failing`, with one line per problem under `sweep-issues`, and its folder's
Note Rules note lists it.

| Key                     | Required                    | Values                                             |
| ----------------------- | --------------------------- | -------------------------------------------------- |
| `srd-type`              | yes                         | `text`                                             |
| `status`                | yes                         | `base`, `draft`, `playtest`, `settled`, `replaced` |
| `change`                | never                       | `copied`, `modified`, `new`                        |
| `pi-review`             | yes                         |                                                    |
| `tags`                  | no                          | list of names from the Tag Register                |
| `based-on`              | never                       |                                                    |
| `replaced-by`           | when `status` is `replaced` |                                                    |
| `saving-throw`          | never                       |                                                    |
| `saves`                 | never                       |                                                    |
| `save`                  | never                       |                                                    |
| `save-dc`               | never                       |                                                    |
| `book`                  | never                       |                                                    |
| `page`                  | never                       |                                                    |
| `shared_core_supported` | no                          | `false`                                            |

Any note can also carry a `cards` list, the game cards it defines, and a top-level `decks` list, decks those cards share ([Card Frontmatter](Card%20Frontmatter.md)). A note
without one has no way into the Shared Core or the other games. `shared_core_supported: false` marks a note the
Shared Core doesn't handle yet ([Card Frontmatter](Card%20Frontmatter.md#notes-shared-core-doesnt-handle)).

Defenses replace saving throws ([Saving Throws](rules/Saving%20Throws.md)), so no note has the keys marked never, and no
note says "save DC", "DC 15 Reflex save", "Reflex DC 15", "Reflex save for half" or "makes a saving throw": an
effect attacks a defense instead. Saving Throws itself and `unearthed-arcana/` are excepted; base save progressions
("good Fortitude saves") are fine. No note has a creature roll its own Reflex, Will or Fortitude check: what acts
on it attacks its defense, or the GM rolls.

Source books aren't named in an SRD note, in its text or its frontmatter. Source links are kept in the workshop, not
in SRD notes. Legal and the sources table in Rangoric SRD are the exceptions.

An overview lists notes by embedding a view of an Index base, not by a written list, when they share a tag or
property a view can filter on. A list of notes that share none may stay written.

No two links run together (`]][[`) in a note's text; "Check notes" flags it in the notes a change touches.

Light comes in four levels, bright, normal, dim light and darkness ([Vision and Light](rules/Carrying,%20Movement,%20and%20Exploration.md#vision-and-light)), so no note but `unearthed-arcana/` says "shadowy illumination", "shadowy light", "clearly illuminates", "clear illumination", "dim illumination", "dimly illuminates", "bright illumination" or "clearly lit".

Fortune and misfortune are the one name for rolling a d20 twice and taking the better or worse result ([Fortune and Misfortune](rules/Basics.md#fortune-and-misfortune)), so no note but `unearthed-arcana/` says "**disadvantage**", "with disadvantage", "disadvantage on" an attack, roll or check, or that something "has", "have", "gains", "gives", "grants" or "takes" disadvantage.

Ability damage is always temporary ([Ability Damaged](rules/Special%20Abilities%20and%20Conditions.md)), so no note says "temporary Strength damage" (or another ability's), "temporary ability damage" or "permanent ability damage": it is "Strength damage", "ability damage" and ability drain.

Ki pools share one note, [Ki Pool](rules/Ki%20Pool.md): no note but it and `unearthed-arcana/` restates how a ki pool refills or how pools from several classes combine, and a feat's prerequisites or an item's construction line that needs a ki pool links Ki Pool, not a class's ki pool.

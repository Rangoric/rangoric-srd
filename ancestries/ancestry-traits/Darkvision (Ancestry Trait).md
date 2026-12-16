---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Elf|Elf]], [[rangoric-srd/ancestries/Gnome|Gnome]], [[rangoric-srd/ancestries/Half-Orc|Half-Orc]], [[rangoric-srd/ancestries/Merfolk|Merfolk]]"
replaces: "low-light vision (half-orc: orc ferocity)"
status: draft
pi-review: 2026-11-10
cards:
  - id: elf-darkvision
    name: "Darkvision"
    tags: [ancestry-slot/low-light-vision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elf
        minimum: 1
    decks:
      - id: elf-darkvision-light-sensitivity
        name: "Light Sensitivity"
        cards: [light-sensitivity]
  - id: gnome-darkvision
    name: "Darkvision"
    tags: [ancestry-slot/low-light-vision, ancestry-slot/gnome-keen-senses]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gnome
        minimum: 1
  - id: half-orc-acute-darkvision
    name: "Acute Darkvision"
    tags: [ancestry-slot/half-orc-orc-ferocity]
  - id: merfolk-darkvision
    name: "Darkvision"
    tags: [ancestry-slot/low-light-vision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: merfolk
        minimum: 1
    decks:
      - id: merfolk-darkvision-light-sensitivity
        name: "Light Sensitivity"
        cards: [light-sensitivity]
---

# Darkvision

**Ancestry**: [[rangoric-srd/ancestries/Elf|Elf]], [[rangoric-srd/ancestries/Gnome|Gnome]], [[rangoric-srd/ancestries/Half-Orc|Half-Orc]], [[rangoric-srd/ancestries/Merfolk|Merfolk]]. **Replaces**: low-light vision (for the gnome, low-light vision and keen senses; for the half-orc, orc ferocity).

Some members of these ancestries are born with [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] rather than low-light vision, or with sharper darkvision than the rest of their ancestry. Darkvision works the same for every ancestry, but an ancestry can have it at a range other than the usual 60 feet, as the half-orc's acute darkvision reaches 90 feet; each ancestry below gives its range and anything that comes with it.

- **[[rangoric-srd/ancestries/Elf|Elf]]** (60 feet): Though uncommon, some groups of elves are born with darkvision. In many cases this is taken as a sign of a drow in the elf's ancestry, and can lead to persecution within the elf's home community. These elves also gain [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]].
- **[[rangoric-srd/ancestries/Gnome|Gnome]]** (60 feet): Some gnome strains have lived in the underground depths for so long they have given up on light entirely. This also replaces the gnome's keen senses.
- **[[rangoric-srd/ancestries/Half-Orc|Half-Orc]]** (Acute Darkvision, 90 feet): Some half-orcs have exceptionally sharp darkvision, gaining darkvision 90 feet in place of their usual 60 feet. This replaces orc ferocity.
- **[[rangoric-srd/ancestries/Merfolk|Merfolk]]** (60 feet): Some merfolk favor the lightless depths over shallower waters. These merfolk also gain [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]].

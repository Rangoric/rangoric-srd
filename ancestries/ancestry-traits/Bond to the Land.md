---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Gnome|Gnome]]"
replaces: "defensive training and hatred"
ancestry-points: 2
status: draft
pi-review: 2026-11-08
tags: [ancestry-trait/defense, ancestry-trait/standard]
cards:
  - id: gnome-bond-to-the-land
    name: "Bond to the Land"
    tags: [ancestry-slot/defensive-training, ancestry-slot/gnome-hatred]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gnome
        minimum: 1
---

# Bond to the Land

**Ancestry**: [[rangoric-srd/ancestries/Gnome|Gnome]]. **Replaces**: defensive training and hatred.

Some gnomes have strong ties to specific kinds of terrain, as a holdover from their fey origins. These gnomes gain a +2 dodge bonus to AC when in a specific terrain type selected from the [[rangoric-srd/classes/Ranger#^table-ranger-favored-terrains|ranger list of favored terrains]]. This choice is made at character creation, and cannot be changed.

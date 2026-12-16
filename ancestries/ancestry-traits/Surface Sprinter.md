---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Ratfolk|Ratfolk]]"
replaces: "darkvision and the base speed of 20 feet"
status: draft
pi-review: 2026-11-23
cards:
  - id: ratfolk-surface-sprinter
    name: "Surface Sprinter"
    tags: [ancestry-slot/ratfolk-base-speed, ancestry-slot/darkvision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ratfolk
        minimum: 1
    on: Speed
    type: base
    magnitude: 30
    decks:
      - id: ratfolk-surface-sprinter-low-light-vision
        name: "Low-Light Vision"
        cards: [low-light-vision]
---

# Surface Sprinter

**Ancestry**: [[rangoric-srd/ancestries/Ratfolk|Ratfolk]]. **Replaces**: darkvision and the base speed of 20 feet.

Some ratfolk spend as much time as they can aboveground and become very fast runners. This comes at the cost of their night vision, which becomes less acute after years of sunlight. These ratfolk gain [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]] and have a base speed of 30 feet. This ancestry trait replaces darkvision and the base speed of 20 feet.

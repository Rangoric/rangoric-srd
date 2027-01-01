---
srd-type: "trait"
section: "Traits"
trait-type: "bloodline"
tags: [trait-type/bloodline]
status: draft
pi-review: 2026-11-24
kind: "Bloodline ancestral trait"
summary: "Choose one of the following: gain a +1 trait bonus on Perception checks, gain low-light vision, or gain a +2 trait bonus on defenses against effects that cause sleep or paralysis."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-blood-of-dragons
    name: "Blood of Dragons"
    tags: [trait, trait-type/bloodline, trait-type/ancestral]
    decks:
      - id: trait-blood-of-dragons-choice
        name: "Choice"
        capacity:
          - tag: trait-choice/blood-of-dragons
            value: 1
  - id: trait-blood-of-dragons-perception
    name: "Blood of Dragons (Perception)"
    short-name: "Perception"
    tags: [trait-choice/blood-of-dragons]
    on: Perception
    type: trait
    magnitude: 1
  - id: trait-blood-of-dragons-low-light-vision
    name: "Blood of Dragons (Low-Light Vision)"
    short-name: "Low-Light Vision"
    tags: [trait-choice/blood-of-dragons]
    decks:
      - id: trait-blood-of-dragons-senses
        name: "Senses"
        cards: [low-light-vision]
  - id: trait-blood-of-dragons-sleep-and-paralysis
    name: "Blood of Dragons (Sleep and Paralysis)"
    short-name: "Sleep and Paralysis"
    tags: [trait-choice/blood-of-dragons]
---

# Blood of Dragons

_[[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|Bloodline ancestral trait]]_

Long ago, your ancestors' blood mixed with that of dragons. Choose one of the following: gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Perception|Perception]] checks, gain low-light vision, or gain a +2 trait bonus on defenses against effects that cause sleep or paralysis.

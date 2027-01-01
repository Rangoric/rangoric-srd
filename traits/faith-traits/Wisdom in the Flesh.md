---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
kind: "Religion trait"
summary: "Your hours of meditation on inner perfection and the nature of strength and speed allows you to focus your thoughts to achieve things your body might not normally be able to do on its own."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-wisdom-in-the-flesh
    name: "Wisdom in the Flesh"
    tags: [trait, trait-type/religion]
    pick-tags: [trait-skill/wisdom-in-the-flesh]
    prerequisites:
      - query: query-patron-deity
        count: 1
    effects:
      - on: pick
        type: class-skill
        magnitude: 1
      - on: pick # Wisdom in place of the skill's own ability, higher or lower
        type: uses-wisdom
        magnitude: 1
---

# Wisdom in the Flesh

_[[rangoric-srd/traits/Character Traits#Religion Traits|Religion trait]]_

Your hours of meditation on inner perfection and the nature of strength and speed allows you to focus your thoughts to achieve things your body might not normally be able to do on its own. Select any Strength, Constitution, or Dexterity-based skill. You make checks with that skill using your Wisdom modifier instead of the skill's normal ability score. That skill is always a class skill for you.

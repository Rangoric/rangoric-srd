---
srd-type: "feat"
section: "Feats"
prerequisites: "Background (herbalist) 9 ranks, ability to cast 3rd-level spells."
status: draft
pi-review: 2026-11-10
tags: [metamagic]
kind: "Metamagic feat"
summary: "Just as clerics and paladins can redirect spell slots into healing spells, you can change the effects of any abjuration, conjuration, enchantment, evocation, or transmutation spells and force the energy into a plant to speed it through seasonal growth and changes."
cssclasses: [srd-card, srd-feat]
cards:
  - id: flourish-spell
    name: "Flourish Spell"
    tags: [feat, magus-bonus, metamagic, unique, wizard-bonus]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Background (herbalist)
        minimum: 9
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting
          spell-level: 3
        minimum: 1
        as-of: levels
---

# Flourish Spell

_Metamagic feat_

- **Prerequisites** [[rangoric-srd/skills/Background|Background]] (herbalist) 9 ranks, ability to cast 3rd-level spells

Your understanding of plants and herbs allows you to redirect spell energies into the healing and restoration of any plant.

**Benefit**: Just as clerics and paladins can redirect spell slots into healing spells, you can change the effects of any abjuration, conjuration, enchantment, evocation, or transmutation spells and force the energy into a plant to speed it through seasonal growth and changes. Any original effects of the spell are negated in favor of the energy’s use in reviving and affecting plant tissues.

For each level of the original spell, the plant undergoes the changes of one season. For example, in order for a fruit-bearing tree to produce mature fruit in winter it must magically undergo three seasons of change (winter to spring to summer to autumn/harvest).

If the plant is damaged or dying, it can be partially healed by sacrificing one spell level to heal it rather than force a season of growth upon it. If two spell levels are used, the plant is completely healed and healthy according to its current season.

Also, the plant’s size affects how the energies influence it. For plants of size Small, add one to the spell level to determine how many seasons of change can be forced upon the plant. For plants of size Large, subtract one from the spell level for determining effects. If a plant is size Huge, subtract two spell levels, and three levels are subtracted for any plant larger than Huge. (Example: it takes the sacrifice of a 5<sup>th</sup> level spell to completely heal a size Colossal treant or oak tree of dry rot.)

This feat is used in emergencies to produce food for starving adventurers or to find the necessary ingredients for an herbal creation despite the current season. It is also used by high-ranking herbalists and spellcasters to aid the forests by healing sick trees, ensuring that saplings survive their first winter by speeding up their growth, etc.

This feat is part of [[rangoric-srd/rules/alchemy-and-herbalism/Alchemy and Herbalism|alchemy and herbalism]].

---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: ghoul-bloodline
    name: "Ghoul Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: ghoul-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-stealth]
      - id: ghoul-bloodline-features
        name: "Bloodline Features"
        cards: [ghoul-bloodline-arcana, ghoul-bloodline-ghoulish-claws]
      - id: ghoul-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/ghoul
            value: query-sorcerer-bloodline-feats
  - id: ghoul-bloodline-arcana
    name: "Ghoul Bloodline Arcana"
  - id: ghoul-bloodline-ghoulish-claws
    name: "Ghoulish Claws"
    tags: [sorcerer-bloodline-power/1, action]
    action-type: free
    on: Proficient # always, not only while they are grown
    type: base
    magnitude: 1
    for-tags: natural-weapon/claw
    actor-prerequisites:
      - query: query-claws-chosen
        maximum: 0
    scalars:
      - id: rounds-spent
        max: query-bloodline-claw-rounds
    recoil:
      - add-card: ghoul-bloodline-ghoulish-claws-grown
        deck: buffs
      - spend: rounds-spent
  - id: ghoul-bloodline-ghoulish-claws-grown
    base: bloodline-claws-grown
    name: "Ghoulish Claws (grown)"
    each-round:
      - spend: rounds-spent
        of: ghoul-bloodline-ghoulish-claws
    decks:
      - id: actions
        cards: [ghoul-bloodline-ghoulish-claws-end]
  - id: ghoul-bloodline-ghoulish-claws-end
    name: "Retract Ghoulish Claws"
    tags: [action]
    recoil:
      - remove-card: ghoul-bloodline-ghoulish-claws-grown
  - id: ghoul-bloodline-leathery-skin
    name: "Leathery Skin"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ghoul-bloodline
        count: 1
  - id: ghoul-bloodline-ravenous-frenzy
    name: "Ravenous Frenzy"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ghoul-bloodline
        count: 1
  - id: ghoul-bloodline-earth-crawler
    name: "Earth Crawler"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ghoul-bloodline
        count: 1
  - id: ghoul-bloodline-ghoulish-aspect
    name: "Ghoulish Aspect"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ghoul-bloodline
        count: 1
    on: Nonlethal Immunity # not subject to nonlethal damage (query-nonlethal-immune)
    type: base
    magnitude: 1
---

# Ghoul Bloodline

Sorcerers whose ancestors were afflicted by [[rangoric-srd/rules/afflictions/Ghoul Fever|ghoul fever]] but somehow survived often end up with this bloodline.

Your connection to the hungering undead shapes your magic.

**Class Skill**: [[rangoric-srd/skills/Stealth|Stealth]].

**Bonus Spells**: _[[rangoric-srd/spells/Ray of Enfeeblement|ray of enfeeblement]]_ (3rd), _[[rangoric-srd/spells/Feast of Ashes|feast of ashes]]_ (5th), _[[rangoric-srd/spells/Vampiric Touch|vampiric touch]]_ (7th), _[[rangoric-srd/spells/Fear|fear]]_ (9th), _[[rangoric-srd/spells/Hungry Earth|hungry earth]]_ (11th), _[[rangoric-srd/spells/Move Earth|move earth]]_ (13th), _[[rangoric-srd/spells/Control Undead|control undead]]_ (15th), _[[rangoric-srd/spells/Unholy Aura|unholy aura]]_ (17th), _[[rangoric-srd/spells/Wail of the Banshee|wail of the banshee]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Arcane Strike|Arcane Strike]], [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Spell Focus|Spell Focus]] (necromancy), [[rangoric-srd/feats/Toughness|Toughness]], [[rangoric-srd/feats/Warren Digger|Warren Digger]], [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell of the necromancy school that deals hit point damage, you are healed of 1 hit point per spell level.

## Bloodline Powers

The dark energies that fuel your existence and undying hunger form the basis of your power.

**Ghoulish Claws (Su)**: Starting at 1st level, you can grow claws as a free action. These claws are treated as natural weapons, allowing you to make two claw attacks as a full attack using your full base attack bonus. Each of these attacks deals 1d4 points of damage + your Strength modifier (1d3 if you are Small). At 5th level, creatures damaged with your claw attack are paralyzed for 1 round, as the ghoul ability (vs Fortitude). At 7th level, the duration of the paralysis increases to 1d4+1 rounds, and the claws are considered magic weapons for the purpose of overcoming DR. You can use your claws for a number of rounds per day equal to 3 + your Charisma modifier. These rounds do not need to be consecutive.

If you're a ghoul with this bloodline, instead of gaining this ability, your levels in sorcerer stack with your ancestry Hit Dice when determining the DC of your paralysis and disease special abilities.

**Leathery Skin (Ex)**: At 3rd level, you gain cold resistance 5 and a +1 natural armor bonus to AC. At 9th level, your cold resistance increases to 10 and natural armor bonus increases to +2. At 15th level, your natural armor bonus increases to +4.

**Ravenous Frenzy (Ex)**: At 9th level, you gain the benefits of _[[rangoric-srd/spells/Haste|haste]]_ for a number of rounds per day equal to your sorcerer level. These rounds don't need to be consecutive. Each time you hit a creature with two or more claw attacks during a full attack while affected by this ability, that creature takes 1d4 points of [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]] damage.

**Earth Crawler (Su)**: At 15th level, you gain a burrow speed of 30 feet. Additionally, as long as you are surrounded by at least 5 feet of dirt or natural stone on all sides, you gain fast healing 10. You can heal a number of hit points per day equal to 10 × your sorcerer level with this ability.

**Ghoulish Aspect (Su)**: At 20th level, you take on aspects of the nature and appearance of ghouls. You no longer feel the need to eat and are immune to hunger (though you are still able to consume flesh if you choose to). You gain immunity to cold, nonlethal damage, paralysis, and sleep. You also gain DR 5/—. Additionally, you gain the stench ability with a radius of 10 feet. Creatures the stench hits are sickened for 1d6+4 minutes. Use half your sorcerer level instead of half your ancestry Hit Dice to determine its attack bonus.

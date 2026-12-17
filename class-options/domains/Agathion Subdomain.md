---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Good"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: agathion-subdomain
    name: "Agathion Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/good, unique]
    decks:
      - id: agathion-subdomain-powers
        name: "Granted Powers"
        cards: [good-domain-touch-of-good]
      - id: agathion-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/protective-aura
            value: query-domain-power-8
  - id: agathion-subdomain-protective-aura
    name: "Protective Aura"
    tags: [domain-power, domain-power/protective-aura]
---

# Agathion Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Good Domain|Good]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Good Domain#Granted Powers|holy lance]] power of the [[rangoric-srd/class-options/domains/Good Domain|Good]] domain. Agathions are a race of neutral good outsiders.

**Protective Aura (Su)**: At 8th level, you can emit a 30-foot protective aura as a standard action. Allies in this aura receive a +2 deflection bonus to AC and a +2 resistance bonus on all defenses. In addition, allies in the area gain the benefits of _[[rangoric-srd/spells/Protection from Evil|protection from evil]]_ (although the AC bonus and defense bonus do not stack with those granted by this effect). You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not have to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                             | Brief Description                          |
| ----- | ----------------------------------------------------------------- | ------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Shield of Faith\|Shield of Faith]] (M)      | Aura grants +2 or higher deflection bonus. |
| 3rd   | [[rangoric-srd/spells/Tongues\|Tongues]]                          | Speak any language.                        |
| 6th   | [[rangoric-srd/spells/Planar Ally\|Planar Ally]] (agathions only) | As lesser planar ally, but up to 12 HD.    |

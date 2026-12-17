---
srd-type: "overview"
section: "Class Options"
status: draft
pi-review: 2026-11-07
cards:
  - id: query-domain-level
    name: "Domain Level"
    tags: [query]
    steps:
      - add-query: query-cleric-level
      - add-query: query-inquisitor-level
      - add-query: query-domain-level-druid
  - id: query-domain-power-3
    name: "Domain Power from 3rd Level"
    tags: [query]
    steps:
      - add-query: query-domain-level
      - subtract: 2
      - at-least: 0
      - at-most: 1
  - id: query-domain-power-4
    name: "Domain Power from 4th Level"
    tags: [query]
    steps:
      - add-query: query-domain-level
      - subtract: 3
      - at-least: 0
      - at-most: 1
  - id: query-domain-power-6
    name: "Domain Power from 6th Level"
    tags: [query]
    steps:
      - add-query: query-domain-level
      - subtract: 5
      - at-least: 0
      - at-most: 1
  - id: query-domain-power-8
    name: "Domain Power from 8th Level"
    tags: [query]
    steps:
      - add-query: query-domain-level
      - subtract: 7
      - at-least: 0
      - at-most: 1
---

# Domains

The [[rangoric-srd/classes/Cleric|cleric]]’s domains, one note each. The class note has the rules for choosing domains and preparing domain spells; the [[rangoric-srd/classes/Druid|druid]] can take one of [[rangoric-srd/class-options/domains/Air Domain|Air]], [[rangoric-srd/class-options/domains/Animal Domain|Animal]], [[rangoric-srd/class-options/domains/Earth Domain|Earth]], [[rangoric-srd/class-options/domains/Fire Domain|Fire]], [[rangoric-srd/class-options/domains/Plant Domain|Plant]], [[rangoric-srd/class-options/domains/Water Domain|Water]], or [[rangoric-srd/class-options/domains/Weather Domain|Weather]], one of their subdomains, or a [[#Druid Domains|druid domain]] through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]. The [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] chooses one domain from her deity (or an [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]] in its place) and gains only its granted powers, not its domain spells (see her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature).

Each domain has several granted powers. Where a domain has two versions of them, its powers and a single **Granted Power**, you choose one version when you take the domain. ^domains-choose-powers

Where a domain has two spells at a level, both are its domain spells (a spell listed at two levels is kept only at the lower one), and the cleric prepares either one in that level’s domain spell slot. ^domains-two-spells

A [[rangoric-srd/classes/Warpriest|warpriest]] chooses [[rangoric-srd/class-options/blessings/Blessings|blessings]] instead of domains: a deity grants the blessings with the same names as its domains (see his [[rangoric-srd/classes/Warpriest#^warpriest-blessings|Blessings]] feature). ^domains-warpriest-blessings

**Cleric domains**: [[rangoric-srd/class-options/domains/Air Domain|Air]], [[rangoric-srd/class-options/domains/Animal Domain|Animal]], [[rangoric-srd/class-options/domains/Artifice Domain|Artifice]], [[rangoric-srd/class-options/domains/Chaos Domain|Chaos]], [[rangoric-srd/class-options/domains/Charm Domain|Charm]], [[rangoric-srd/class-options/domains/Community Domain|Community]], [[rangoric-srd/class-options/domains/Creation Domain|Creation]], [[rangoric-srd/class-options/domains/Darkness Domain|Darkness]], [[rangoric-srd/class-options/domains/Death Domain|Death]], [[rangoric-srd/class-options/domains/Destruction Domain|Destruction]], [[rangoric-srd/class-options/domains/Earth Domain|Earth]], [[rangoric-srd/class-options/domains/Evil Domain|Evil]], [[rangoric-srd/class-options/domains/Fire Domain|Fire]], [[rangoric-srd/class-options/domains/Glory Domain|Glory]], [[rangoric-srd/class-options/domains/Good Domain|Good]], [[rangoric-srd/class-options/domains/Healing Domain|Healing]], [[rangoric-srd/class-options/domains/Knowledge Domain|Knowledge]], [[rangoric-srd/class-options/domains/Law Domain|Law]], [[rangoric-srd/class-options/domains/Liberation Domain|Liberation]], [[rangoric-srd/class-options/domains/Luck Domain|Luck]], [[rangoric-srd/class-options/domains/Madness Domain|Madness]], [[rangoric-srd/class-options/domains/Magic Domain|Magic]], [[rangoric-srd/class-options/domains/Nobility Domain|Nobility]], [[rangoric-srd/class-options/domains/Plant Domain|Plant]], [[rangoric-srd/class-options/domains/Protection Domain|Protection]], [[rangoric-srd/class-options/domains/Repose Domain|Repose]], [[rangoric-srd/class-options/domains/Rune Domain|Rune]], [[rangoric-srd/class-options/domains/Skalykind Domain|Skalykind]], [[rangoric-srd/class-options/domains/Strength Domain|Strength]], [[rangoric-srd/class-options/domains/Sun Domain|Sun]], [[rangoric-srd/class-options/domains/Travel Domain|Travel]], [[rangoric-srd/class-options/domains/Trickery Domain|Trickery]], [[rangoric-srd/class-options/domains/War Domain|War]], [[rangoric-srd/class-options/domains/Water Domain|Water]], and [[rangoric-srd/class-options/domains/Weather Domain|Weather]].

**Fey domains**: [[rangoric-srd/class-options/domains/Enchantment Domain|Enchantment]] and [[rangoric-srd/class-options/domains/Illusion Domain|Illusion]], with their one granted power each (see [[rangoric-srd/classes/Fey Class Adjustments|Fey Class Adjustments]]); [[rangoric-srd/class-options/domains/Dream Domain|Dream]] and [[rangoric-srd/class-options/domains/Fey Domain|Fey]], which the faemancer can also choose; and [[rangoric-srd/class-options/domains/Fey Roads Domain|Fey Roads]], for travel by the fey realm’s doorways and roads.

## Subdomains

A subdomain is a narrower focus within a domain. Each subdomain replaces one of its domain’s granted powers and some of its domain spells; the rest of the domain stays as it is. A cleric who chooses a subdomain must have access to both the domain and the subdomain from her deity, and can’t also choose its domain as her other domain (the subdomain takes the domain’s place). A subdomain counts as its domain for any effect or prerequisite based on domains. A subdomain with two domains can be chosen for only one of them, and replaces that domain’s power. A druid can take a subdomain of one of her domains through her nature bond, except Metal. An [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can take a subdomain if her deity allows it. ^subdomains

If a subdomain power attacks a defense, its attack bonus is 1/2 the cleric’s level + her Wisdom modifier.

| Domain                                                                 | Subdomains                                                                                                                                                                                              |
| ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[rangoric-srd/class-options/domains/Air Domain\|Air]]                 | [[rangoric-srd/class-options/domains/Cloud Subdomain\|Cloud]], [[rangoric-srd/class-options/domains/Wind Subdomain\|Wind]]                                                                              |
| [[rangoric-srd/class-options/domains/Animal Domain\|Animal]]           | [[rangoric-srd/class-options/domains/Feather Subdomain\|Feather]], [[rangoric-srd/class-options/domains/Fur Subdomain\|Fur]]                                                                            |
| [[rangoric-srd/class-options/domains/Artifice Domain\|Artifice]]       | [[rangoric-srd/class-options/domains/Construct Subdomain\|Construct]], [[rangoric-srd/class-options/domains/Toil Subdomain\|Toil]]                                                                      |
| [[rangoric-srd/class-options/domains/Chaos Domain\|Chaos]]             | [[rangoric-srd/class-options/domains/Azata Subdomain\|Azata]], [[rangoric-srd/class-options/domains/Demon Subdomain\|Demon]], [[rangoric-srd/class-options/domains/Protean Subdomain\|Protean]]         |
| [[rangoric-srd/class-options/domains/Charm Domain\|Charm]]             | [[rangoric-srd/class-options/domains/Love Subdomain\|Love]], [[rangoric-srd/class-options/domains/Lust Subdomain\|Lust]]                                                                                |
| [[rangoric-srd/class-options/domains/Community Domain\|Community]]     | [[rangoric-srd/class-options/domains/Family Subdomain\|Family]], [[rangoric-srd/class-options/domains/Home Subdomain\|Home]]                                                                            |
| [[rangoric-srd/class-options/domains/Darkness Domain\|Darkness]]       | [[rangoric-srd/class-options/domains/Loss Subdomain\|Loss]], [[rangoric-srd/class-options/domains/Night Subdomain\|Night]]                                                                              |
| [[rangoric-srd/class-options/domains/Death Domain\|Death]]             | [[rangoric-srd/class-options/domains/Murder Subdomain\|Murder]], [[rangoric-srd/class-options/domains/Undead Subdomain\|Undead]]                                                                        |
| [[rangoric-srd/class-options/domains/Destruction Domain\|Destruction]] | [[rangoric-srd/class-options/domains/Catastrophe Subdomain\|Catastrophe]], [[rangoric-srd/class-options/domains/Rage Subdomain\|Rage]]                                                                  |
| [[rangoric-srd/class-options/domains/Earth Domain\|Earth]]             | [[rangoric-srd/class-options/domains/Caves Subdomain\|Caves]], [[rangoric-srd/class-options/domains/Metal Subdomain\|Metal]]                                                                            |
| [[rangoric-srd/class-options/domains/Evil Domain\|Evil]]               | [[rangoric-srd/class-options/domains/Daemon Subdomain\|Daemon]], [[rangoric-srd/class-options/domains/Demon Subdomain\|Demon]], [[rangoric-srd/class-options/domains/Devil Subdomain\|Devil]]           |
| [[rangoric-srd/class-options/domains/Fire Domain\|Fire]]               | [[rangoric-srd/class-options/domains/Ash Subdomain\|Ash]], [[rangoric-srd/class-options/domains/Smoke Subdomain\|Smoke]]                                                                                |
| [[rangoric-srd/class-options/domains/Glory Domain\|Glory]]             | [[rangoric-srd/class-options/domains/Heroism Subdomain\|Heroism]], [[rangoric-srd/class-options/domains/Honor Subdomain\|Honor]]                                                                        |
| [[rangoric-srd/class-options/domains/Good Domain\|Good]]               | [[rangoric-srd/class-options/domains/Agathion Subdomain\|Agathion]], [[rangoric-srd/class-options/domains/Archon Subdomain\|Archon]], [[rangoric-srd/class-options/domains/Azata Subdomain\|Azata]]     |
| [[rangoric-srd/class-options/domains/Healing Domain\|Healing]]         | [[rangoric-srd/class-options/domains/Restoration Subdomain\|Restoration]], [[rangoric-srd/class-options/domains/Resurrection Subdomain\|Resurrection]]                                                  |
| [[rangoric-srd/class-options/domains/Knowledge Domain\|Knowledge]]     | [[rangoric-srd/class-options/domains/Memory Subdomain\|Memory]], [[rangoric-srd/class-options/domains/Thought Subdomain\|Thought]]                                                                      |
| [[rangoric-srd/class-options/domains/Law Domain\|Law]]                 | [[rangoric-srd/class-options/domains/Archon Subdomain\|Archon]], [[rangoric-srd/class-options/domains/Devil Subdomain\|Devil]], [[rangoric-srd/class-options/domains/Inevitable Subdomain\|Inevitable]] |
| [[rangoric-srd/class-options/domains/Liberation Domain\|Liberation]]   | [[rangoric-srd/class-options/domains/Freedom Subdomain\|Freedom]], [[rangoric-srd/class-options/domains/Revolution Subdomain\|Revolution]]                                                              |
| [[rangoric-srd/class-options/domains/Luck Domain\|Luck]]               | [[rangoric-srd/class-options/domains/Curse Subdomain\|Curse]], [[rangoric-srd/class-options/domains/Fate Subdomain\|Fate]]                                                                              |
| [[rangoric-srd/class-options/domains/Madness Domain\|Madness]]         | [[rangoric-srd/class-options/domains/Insanity Subdomain\|Insanity]], [[rangoric-srd/class-options/domains/Nightmare Subdomain\|Nightmare]]                                                              |
| [[rangoric-srd/class-options/domains/Magic Domain\|Magic]]             | [[rangoric-srd/class-options/domains/Arcane Subdomain\|Arcane]], [[rangoric-srd/class-options/domains/Divine Subdomain\|Divine]]                                                                        |
| [[rangoric-srd/class-options/domains/Nobility Domain\|Nobility]]       | [[rangoric-srd/class-options/domains/Leadership Subdomain\|Leadership]], [[rangoric-srd/class-options/domains/Martyr Subdomain\|Martyr]]                                                                |
| [[rangoric-srd/class-options/domains/Plant Domain\|Plant]]             | [[rangoric-srd/class-options/domains/Decay Subdomain\|Decay]], [[rangoric-srd/class-options/domains/Growth Subdomain\|Growth]]                                                                          |
| [[rangoric-srd/class-options/domains/Protection Domain\|Protection]]   | [[rangoric-srd/class-options/domains/Defense Subdomain\|Defense]], [[rangoric-srd/class-options/domains/Purity Subdomain\|Purity]]                                                                      |
| [[rangoric-srd/class-options/domains/Repose Domain\|Repose]]           | [[rangoric-srd/class-options/domains/Ancestors Subdomain\|Ancestors]], [[rangoric-srd/class-options/domains/Souls Subdomain\|Souls]]                                                                    |
| [[rangoric-srd/class-options/domains/Rune Domain\|Rune]]               | [[rangoric-srd/class-options/domains/Language Subdomain\|Language]], [[rangoric-srd/class-options/domains/Wards Subdomain\|Wards]]                                                                      |
| [[rangoric-srd/class-options/domains/Strength Domain\|Strength]]       | [[rangoric-srd/class-options/domains/Ferocity Subdomain\|Ferocity]], [[rangoric-srd/class-options/domains/Resolve Subdomain\|Resolve]]                                                                  |
| [[rangoric-srd/class-options/domains/Sun Domain\|Sun]]                 | [[rangoric-srd/class-options/domains/Day Subdomain\|Day]], [[rangoric-srd/class-options/domains/Light Subdomain\|Light]]                                                                                |
| [[rangoric-srd/class-options/domains/Travel Domain\|Travel]]           | [[rangoric-srd/class-options/domains/Exploration Subdomain\|Exploration]], [[rangoric-srd/class-options/domains/Trade Subdomain\|Trade]]                                                                |
| [[rangoric-srd/class-options/domains/Trickery Domain\|Trickery]]       | [[rangoric-srd/class-options/domains/Deception Subdomain\|Deception]], [[rangoric-srd/class-options/domains/Thievery Subdomain\|Thievery]]                                                              |
| [[rangoric-srd/class-options/domains/War Domain\|War]]                 | [[rangoric-srd/class-options/domains/Blood Subdomain\|Blood]], [[rangoric-srd/class-options/domains/Tactics Subdomain\|Tactics]]                                                                        |
| [[rangoric-srd/class-options/domains/Water Domain\|Water]]             | [[rangoric-srd/class-options/domains/Ice Subdomain\|Ice]], [[rangoric-srd/class-options/domains/Oceans Subdomain\|Oceans]]                                                                              |
| [[rangoric-srd/class-options/domains/Weather Domain\|Weather]]         | [[rangoric-srd/class-options/domains/Seasons Subdomain\|Seasons]], [[rangoric-srd/class-options/domains/Storms Subdomain\|Storms]]                                                                      |

## Druid Domains

Domains only a druid can take, through her nature bond; clerics can’t take them. They work like any other domain, with the druid’s level as her cleric level. ^druid-domains

**Terrain domains**: [[rangoric-srd/class-options/domains/Aquatic Domain|Aquatic]], [[rangoric-srd/class-options/domains/Arctic Domain|Arctic]], [[rangoric-srd/class-options/domains/Cave Domain|Cave]], [[rangoric-srd/class-options/domains/Desert Domain|Desert]], [[rangoric-srd/class-options/domains/Jungle Domain|Jungle]], [[rangoric-srd/class-options/domains/Mountain Domain|Mountain]], [[rangoric-srd/class-options/domains/Plains Domain|Plains]], and [[rangoric-srd/class-options/domains/Swamp Domain|Swamp]].

**Animal domains**: [[rangoric-srd/class-options/domains/Eagle Domain|Eagle]], [[rangoric-srd/class-options/domains/Frog Domain|Frog]], [[rangoric-srd/class-options/domains/Monkey Domain|Monkey]], [[rangoric-srd/class-options/domains/Serpent Domain|Serpent]], [[rangoric-srd/class-options/domains/Vermin Domain|Vermin]], and [[rangoric-srd/class-options/domains/Wolf Domain|Wolf]].

**Other druid domains**: [[rangoric-srd/class-options/domains/Erosion Domain|Erosion]].

---
srd-type: "rule"
section: "Traits"
status: draft
pi-review: 2026-11-24
decks:
  - id: character-traits
    name: "Traits"
    capacity:
      - tag: trait
        value: query-traits
      - tag: trait-type/combat
        value: 1
      - tag: trait-type/faith
        value: 1
      - tag: trait-type/magic
        value: 1
      - tag: trait-type/social
        value: 1
      - tag: trait-type/campaign
        value: 1
      - tag: trait-type/ancestral
        value: query-ancestral-trait-room # Adopted gives one from this list
      - tag: trait-type/regional
        value: 1
      - tag: trait-type/religion
        value: 1
      - tag: trait-type/drawback
        value: 1
  - id: patron-deity
    name: "Patron Deity"
    capacity:
      - tag: patron-deity
        value: 1
  - id: home-regions # the lands a character has lived in for a year or more
    name: "Home Regions"
    capacity:
      - tag: home-region
        value: unlimited
cards:
  - id: query-traits
    name: "Traits"
    tags: [query]
    steps:
      - add: 2
      - add-value: Traits
        sum-of: [untyped]
      - count-cards-by-tags: trait-type/drawback
  - id: query-ancestral-traits
    name: "Ancestral Traits"
    tags: [query]
    steps:
      - count-cards-by-tags: trait-type/ancestral
  - id: query-ancestral-trait-room # 1, less the one Adopted gave
    name: "Ancestral Trait Room"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-adopted-ancestral-traits
      - at-least: 0
  - id: patron-deity # one deity, named by the player: divine/Pantheons' or the campaign's own
    name: "Patron Deity"
    tags: [patron-deity]
    settable-values: [deity]
  - id: query-patron-deity
    name: "Patron Deity"
    tags: [query]
    find:
      - cards-by-tags: patron-deity
  - id: home-region # a land of the campaign's, by the terrain it is: the ranger's favored terrains (classes/Ranger)
    name: "Home Region"
    tags: [home-region, abstract]
    settable-values: [region]
  - id: home-region-cold
    base: home-region
    name: "Home Region: Cold"
    short-name: "Cold"
  - id: home-region-desert
    base: home-region
    name: "Home Region: Desert"
    short-name: "Desert"
  - id: home-region-forest
    base: home-region
    name: "Home Region: Forest"
    short-name: "Forest"
  - id: home-region-jungle
    base: home-region
    name: "Home Region: Jungle"
    short-name: "Jungle"
  - id: home-region-mountain
    base: home-region
    name: "Home Region: Mountain"
    short-name: "Mountain"
  - id: home-region-plains
    base: home-region
    name: "Home Region: Plains"
    short-name: "Plains"
  - id: home-region-plane
    base: home-region
    name: "Home Region: Another Plane"
    short-name: "Another Plane"
  - id: home-region-swamp
    base: home-region
    name: "Home Region: Swamp"
    short-name: "Swamp"
  - id: home-region-underground
    base: home-region
    name: "Home Region: Underground"
    short-name: "Underground"
  - id: home-region-urban # a settlement of any size, a village as much as a city
    base: home-region
    name: "Home Region: Urban"
    short-name: "Urban"
  - id: home-region-water
    base: home-region
    name: "Home Region: Water"
    short-name: "Water"
  - id: query-home-regions
    name: "Home Regions"
    tags: [query]
    find:
      - cards-by-tags: home-region
---

# Character Traits

Character traits are abilities that are not tied to your character's ancestry or class. They can enhance your character's skills, ancestry abilities, class abilities, or other statistics, enabling you to further customize him. At its core, a character trait is approximately equal in power to half a feat, so two character traits are roughly equivalent to a bonus feat. Yet a character trait isn't just another kind of power you can add on to your character—it's a way to quantify (and encourage) building a character background that fits into your campaign world. Think of character traits as “story seeds” for your background; after you pick your two traits, you'll have a point of inspiration from which to build your character's personality and history. Alternatively, if you've already got a background in your head or written down for your character, you can view picking his traits as a way to quantify that background, just as picking ancestry and class and ability scores quantifies his other strengths and weaknesses.

Many traits grant a new type of bonus: a “trait” bonus. Trait bonuses do not stack—they're intended to give player characters a slight edge, not a secret backdoor way to focus all of a character's traits on one type of bonus and thus gain an unseemly advantage. It's certainly possible, for example, that somewhere down the line, a “Courageous” trait might be on the list of dwarf ancestral traits, but just because this trait is on both the dwarf ancestral traits list and the basic combat traits list doesn't mean you're any more brave if you choose both versions than if you choose only one. ^trait-bonus

Character traits are only for player characters. If you want an NPC to have traits, that NPC must “buy” them with the [[rangoric-srd/feats/Additional Traits|Additional Traits]] feat. Player characters are special; they're the stars of the game, after all, and it makes sense that they have an advantage over the NPCs of the world in this way.

**Gaining Traits**: When you create your character for a campaign, ask your GM how many traits you can select. In most cases, a new PC should gain two traits, effectively gaining what amounts to a bonus feat at character creation. Some GMs may wish to adjust this number somewhat, depending upon their style of play; you may only be able to pick one trait, or your GM might allow three or more. Even if your GM normally doesn't allow bonus traits, you might still be able to pick up some with the [[rangoric-srd/feats/Additional Traits|Additional Traits]] feat.

## Types of Traits

There are five types of character traits to choose from: basic (split among four categories: Combat, Faith, Magic, and Social), campaign, ancestry, regional, and religion. Drawbacks, below, are traits in reverse.

**Basic Traits**: Basic traits are split among the categories of Combat, Faith, Magic, and Social. Note that each of these four categories roughly equates to the four modes of adventuring, but aren't tied to specific classes. It's perfectly possible to have a religious rogue, for example, or a magic-obsessed fighter. Basic traits are “generic,” and should be able to fit into any campaign setting with a minimum of customization.

**Campaign Traits**: These traits are specifically tailored to give new characters an instant hook into a new campaign.

**Ancestral Traits**: Ancestral traits are keyed to specific ancestries or ethnicities, which your character must belong to in order to select the trait. If your ancestry or ethnicity changes at some later point (perhaps as a result of polymorph magic or a _[[rangoric-srd/spells/Reincarnate|reincarnation]]_ spell), the benefits gained by your ancestral trait persist—only if your mind and memories change as well do you lose the benefits of an ancestral trait.

**Regional Traits**: Regional traits are keyed to specific regions, be they large (such as a nation or geographic region) or small (such as a city or a specific mountain). In order to select a regional trait, your PC must have spent at least a year living in that region. At 1st level, you can only select one regional trait (typically the one tied to your character's place of birth or homeland), despite the number of regions you might wish to write into your character's background.

**Religion Traits**: Religion traits indicate that your character has an established faith in a specific deity; you need not be a member of a class that can wield divine magic to pick a religion trait, but you do have to have a patron deity and have some amount of religion in your background to justify this trait. Unlike the other categories of traits, religion traits can go away if you abandon your religion, as detailed below under Restrictions on Trait Selection.

## Restrictions on Trait Selection

There are a few rules governing trait selection. To begin with, your GM controls how many bonus traits a PC begins with; the default assumption is two traits. When selecting traits, you may not select more than one from the same list of traits (the four basic traits each count as a separate list for this purpose). Certain types of traits may have additional requirements, as detailed in the section above.

Remember also that traits are intended to model events that were formative in your character's development, either events from before he became an adventurer, or (in the case of additional traits gained via the [[rangoric-srd/feats/Additional Traits|Additional Traits]] feat) ones that happened while adventuring. Even if your character becomes a hermit and abandons society, he'll still retain his legacy of growing up an aristocrat if he took the relevant social trait. The one exception to this is religion traits—since these traits require continued faith in a specific deity, your character can indeed lose the benefits of these traits if he switches religions. In this case, consult your GM for your options. She may simply rule that your character loses that trait, or she might allow him to pick a new religion trait tied to his new deity. Another option is that if your character abandons a religion, he loses the associated religion trait until he gains an experience level, at which point he may replace a lost religion trait with a basic faith trait.

## Basic Traits

Basic traits are broken down into four categories. Combat traits focus on martial and physical aspects of your character's background. Faith traits focus on his religious and philosophical leanings. Magic traits focus on any magical events or training he may have had in his past. And Social traits focus on your character's social class or upbringing.

### Combat Traits

These traits are associated with combat, battle, and physical prowess; they give characters minor bonuses in battle and represent conflicts and physical struggles in the character's backstory.

![[rangoric-srd/traits/Traits Index.base#Combat traits]]

### Faith Traits

These traits rely upon conviction of spirit, perception, and religion, but are not directly tied to the worship of a specific deity. You do not need a patron deity to gain a faith trait, as these traits can represent conviction in yourself or your philosophy just as easily as they can represent dedication to a deity.

![[rangoric-srd/traits/Traits Index.base#Faith traits]]

### Magic Traits

These traits are associated with magic and focus on spellcasting and manipulating magic. You need not be a spellcaster to take a magic trait (although several of these traits aren't as useful to non-spellcasters). Magic traits can represent a character's early exposure to magical effects or childhood studies of magic.

![[rangoric-srd/traits/Traits Index.base#Magic traits]]

### Social Traits

Social traits are a sort of catch-all category—these traits reflect the social upbringing of your character, your background in high society or lack thereof, and your history with parents, siblings, friends, competitors, and enemies.

![[rangoric-srd/traits/Traits Index.base#Social traits]]

## Campaign Traits

Campaign traits are specifically designed to tie your character into a campaign's storyline, and often give you a built-in reason to begin the first adventure. For this reason, GMs usually create their own campaign traits for their PCs. If your GM uses campaign traits, one of your starting traits must be a campaign trait. Your other trait can be chosen from one of the other types of traits.

![[rangoric-srd/traits/Traits Index.base#Campaign traits]]

## Ancestral Traits

Ancestral traits are tied to specific ancestries or ethnicities. In order to select an ancestral trait, your character must be of the specified ancestry or ethnicity. However, the [[rangoric-srd/unearthed-arcana/Character Background/Background Generator|background generator]] draws from all lists, letting you ignore these restrictions. If using the background generator, you can take any trait you gain access to through it.

![[rangoric-srd/traits/Traits Index.base#Ancestral traits]]

### Bloodline Ancestral Traits

Members of any ancestry can select one of these traits, as they represent distant bloodlines intermixed with or corrupting those of your ancestry.

![[rangoric-srd/traits/Traits Index.base#Bloodline ancestral traits]]

## Regional Traits

Regional traits are tied to particular regions, often specific nations, territories, or cities in a campaign. The following regional traits present several “generic” regions that can be used in most campaign settings.

![[rangoric-srd/traits/Traits Index.base#Regional traits]]

## Religion Traits

Religion traits are tied to specific deities. They are listed with the faith traits, above.

## Drawbacks

Drawbacks are traits in reverse. Instead of granting you a boon, they grant you a negative effect, typically in particular circumstances. If you choose to take a drawback, you can take a third trait that you have access to. You don't have to take a drawback. A [[rangoric-srd/traits/Character Traits#Benefit and Drawback Traits|benefit-and-drawback trait]] can be taken as your drawback; it is then also your third trait.

![[rangoric-srd/traits/Traits Index.base#Drawbacks]]

## Benefit and Drawback Traits

Another system of traits, an optional rule, pairs every trait's benefit with a drawback: see the optional [[rangoric-srd/unearthed-arcana/Traits|Traits]] rule.

![[rangoric-srd/traits/Traits Index.base#Benefit and drawback traits]]

## Flaws

Flaws, an optional rule, are entirely negative, like drawbacks, but each flaw you take buys a bonus feat instead of a trait: see the optional [[rangoric-srd/unearthed-arcana/Flaws|Flaws]] rule.

![[rangoric-srd/traits/Traits Index.base#Flaws]]

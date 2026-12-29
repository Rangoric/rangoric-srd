---
srd-type: "overview"
section: "Equipment"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: basic-equipment
    name: "Basic Equipment"
    tags: [container, unique]
    decks:
      - id: equipped
        name: "Equipped"
        cards: [unarmed-strike]
        capacity:
          - tag: held
            value: 2
          - tag: armor
            value: 1
          - tag: arms
            value: 1
          - tag: head
            value: 1
          - tag: body
            value: 1
          - tag: waist
            value: 1
          - tag: worn-on-hand # a gauntlet, a cestus or a set of claw blades on each hand; they leave the hand free
            value: 2
          - tag: worn-on-leg # a sea-knife on each leg
            value: 2
          - tag: hands # one pair of gloves or gauntlets
            value: 1
          - tag: ring
            value: 2
          - tag: slotless
            value: unlimited
          - tag: ammunition # arrows and rounds at hand beside the weapon that fires them
            value: unlimited
      - id: natural-weapons # worn over a natural weapon, whose attack it changes or takes the place of; the Attack action never makes it
        name: "Worn on Natural Weapons"
        capacity:
          - tag: tail
            value: 1
          - tag: horns
            value: 1
  - id: inventory
    name: "Inventory"
    tags: [container]
    applies-to-parent: false
    decks:
      - id: carried
        name: "Carried"
        capacity:
          - tag: item
            value: unlimited
  - id: copper-pieces
    name: "Copper Pieces"
    tags: [item, coin]
    coin-value: 1
    scalars:
      - id: quantity
        start: 0
  - id: silver-pieces
    name: "Silver Pieces"
    tags: [item, coin]
    coin-value: 10
    scalars:
      - id: quantity
        start: 0
  - id: gold-pieces
    name: "Gold Pieces"
    tags: [item, coin]
    coin-value: 100
    scalars:
      - id: quantity
        start: 0
  - id: platinum-pieces
    name: "Platinum Pieces"
    tags: [item, coin]
    coin-value: 1000
    scalars:
      - id: quantity
        start: 0
  - id: query-money
    name: "Money"
    tags: [query]
    within: query-gear-carried # the coins worn and carried, never those in Dropped Items
    steps:
      - count-coin-value-by-tags: coin # each coin's worth in copper pieces times how many
  - id: query-item-price # asked about an item: what it costs in copper pieces by the size and body it is made for (Armor for Unusual Creatures)
    name: "Item Price"
    tags: [query]
    params: [cost] # its cost, the Small and Medium figure
    steps:
      - add: $cost
      - multiply-subject: size
        size-weights: [1, 1, 1, 2, 2, 4, 8, 16, 32] # halves of the listed cost, fine to colossal
      - multiply-query: query-item-body-multiplier
      - divide: 2
      - add-subject: fixed-cost # its masterwork quality, the same at any size (magic-items/Magic Armor and Weapons)
  - id: query-item-body-multiplier # 2 for armor or a shield made for a nonhumanoid body, else 1
    name: "Item Body Price Multiplier"
    tags: [query]
    steps:
      - add-subject: nonhumanoid
      - at-least: 0
      - at-most: 1
      - add: 1
  - id: query-item-sale-price # asked about an item worn or carried: what it sells for in copper pieces
    name: "Item Sale Price"
    tags: [query]
    params: [price, quantity, price-per] # its price (query-item-price), how many it holds, and how many that price buys: 100, 13 and 20 for 13 arrows, 1 and 1 for an item that isn't a stack
    within: query-gear-carried # an item in a pack is priced as a worn one is
    steps:
      - add: 100 # percent of its price that it is worth
      - add-value: Item Value # a broken item's -25
        sum-of: [penalty]
      - at-least: 0
      - multiply: $price
      - multiply: $quantity
      - divide: $price-per
      - divide: 200 # the percent, and sold for half; divided last, so a price too big to work out never falls to 0
  - id: query-items-in-hands
    name: "Items in Hands"
    tags: [query]
    steps:
      - count-uses-by-tags: held
      - count-cards-by-tags: [shield, arms]
      - subtract-query: query-free-buckler-hand
---

## Equipment

Assume a character owns at least one outfit of normal clothes. Pick any one of the following [[rangoric-srd/equipment/Equipment Goods and Services#Clothing|clothing outfits]]: artisan’s outfit, entertainer’s outfit, explorer’s outfit, monk’s outfit, peasant’s outfit, scholar’s outfit, or traveler’s outfit, or any other outfit worth 10 gp or less.

### Wealth and Money

##### Coins

The most common coin is the gold piece (gp). A gold piece is worth 10 silver pieces. Each silver piece is worth 10 copper pieces (cp). In addition to copper, silver, and gold coins, there are also platinum pieces (pp), which are each worth 10 gp.

Coins weigh nothing: they don't count toward the weight a character carries.

**Table: Coins**

|                     |     | Exchange Value: CP | Exchange Value: SP | Exchange Value: GP | Exchange Value: PP |
| ------------------- | --- | ------------------ | ------------------ | ------------------ | ------------------ |
| Copper piece (cp)   | \=  | 1                  | 1/10               | 1/100              | 1/1,000            |
| Silver piece (sp)   | \=  | 10                 | 1                  | 1/10               | 1/100              |
| Gold piece (gp)     | \=  | 100                | 10                 | 1                  | 1/10               |
| Platinum piece (pp) | \=  | 1,000              | 100                | 10                 | 1                  |

##### Wealth Other than Coins

Merchants commonly exchange trade goods without using currency. As a means of comparison, some trade goods are detailed below.

**Table: Trade Goods**

| Cost   | Item                                                                               |
| ------ | ---------------------------------------------------------------------------------- |
| 1 cp   | One pound of wheat                                                                 |
| 2 cp   | One pound of flour, or one chicken                                                 |
| 1 sp   | One pound of iron                                                                  |
| 5 sp   | One pound of tobacco or copper                                                     |
| 1 gp   | One pound of cinnamon, or one goat                                                 |
| 2 gp   | One pound of ginger or pepper, or one sheep                                        |
| 3 gp   | One pig                                                                            |
| 4 gp   | One square yard of linen                                                           |
| 5 gp   | One pound of salt or silver                                                        |
| 10 gp  | One square yard of silk, or one cow                                                |
| 15 gp  | One pound of saffron or cloves, or one ox                                          |
| 50 gp  | One pound of gold                                                                  |
| 500 gp | One pound of platinum                                                              |
| 1 cp   | One guinea pig or rat                                                              |
| 2 cp   | One pound of beans, cheese, potatoes, or turnips                                   |
| 3 cp   | One pound of citrus or nuts; 20 pounds of charcoal or peat                         |
| 5 cp   | One pound of coffee beans, masonry stone, or sugar; 20 pounds of coal              |
| 5 sp   | One pound of garlic, mint, mustard, or oregano; one square yard of thin leather    |
| 1 gp   | One pound of allspice, basil, dill, glass, honey, maple syrup, nutmeg, or rosemary |
| 2 gp   | One pound of chilies, cardamom, cumin, fennel, or vanilla; one beaver pelt         |
| 3 gp   | One square yard of thick leather; one fox pelt or mink pelt                        |
| 4 gp   | One ermine pelt                                                                    |
| 5 gp   | One pound of marble; one seal pelt                                                 |
| 6 gp   | One pound or square yard of wool                                                   |
| 8 gp   | One pound or square yard of cotton                                                 |
| 10 gp  | One pound of chocolate or darkwood                                                 |
| 50 gp  | One pound of cold iron                                                             |
| 300 gp | One pound of adamantine                                                            |
| 500 gp | One pound of mithral                                                               |

###### Trade Goods

Trade goods are usually transported and sold in larger quantities than the amount listed. A farmer may have 10- and 20-pound sacks of potatoes to sell to a large family or restaurant, and be resistant to tearing open a bag just to sell a few individual potatoes.

Trade goods fall into several categories.

**Animals**: The listed price is for one live animal. For larger animals such as pigs and cows, the price includes a short length of cheap rope, allowing you to lead the creature away. For smaller animals such as chickens and geese, the purchase might include a bag for carrying them.

**Food**: Food items include staples such as wheat, nuts, or cheese, plus more exotic foods or ingredients such as chilies, coffee beans, or honey. Note that some of the food items here have different prices than in [[rangoric-srd/equipment/Equipment Goods and Services#Food, Drink, and Lodging|the section on food]], because purchasing that item as something ready to eat includes the cost (in money or labor) of preparing and cooking the food. For example, turnips as a trade good are 2 cp per pound, but a poor meal (which primarily consists of turnips) is 1 sp per day. You can buy a 10-pound bag of turnips for 2 sp, but you’d have to cut and boil them to turn them into a meal.

**Raw Materials**: Raw materials have little use as-is but can be made into other useful or valuable items. Iron, stone, darkwood, leather, cloth, and fur pelts are raw materials. Metals are usually sold as ingots or rough nuggets, but can be transported or sold as ore.

The value of metal ore depends on its grade—how much of it is valuable metal out of the total volume of common rock. For a typical fantasy campaign, an ore’s grade may be as high as 60% (for some particularly rich iron deposits) or as low as 5% (any less than this and it’s not cost-effective to mine it). For convenience, assume that typical ore is 25% grade. Multiply the pure metal’s price per pound by this grade percentage to determine the best value of the ore. For example, gold is 50 gp per pound, so a 25% grade ore is worth about 50 gp × 25% = 12-1/2 gp per pound. Given the cost of smelting, ore is usually worth one-half to three-quarters this value (so the 25% grade gold ore is actually bought and sold for about 6 gp to 9 gp per pound).

**Spices**: Spices such as garlic, cumin, fennel, salt, and ginger are used to flavor other foods. They are usually sold in jars, bottles, or waxed-cloth packets.

##### Selling Loot

In general, a character can sell something for half its listed price, including weapons, armor, gear, and magic items. This also includes character-created items.

Trade goods are the exception to the half-price rule. A trade good, in this sense, is a valuable good that can be easily exchanged almost as if it were cash itself.

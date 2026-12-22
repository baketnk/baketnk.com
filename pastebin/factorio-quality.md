# Factorio: Is recycling worth it for legendary quality modules?

**Faith is right about the underlying mechanic, and recycling is absolutely worth doing if your objective is to produce legendary modules.** In fact, the difference is considerably larger than I expected.

I checked your installed Factorio 2.1.28 game files and wrote a little mathematical model of a Space Age quality module 3 production line, including recycling, productivity, and repeatedly crafting with the recovered ingredients.

The headline result: **with fully kitted-out endgame machines, recycling can produce roughly 72 times as many legendary quality module 3s from the same fresh ingredients.**

And that's accounting for the fact that recycling destroys 75% of your ingredients.

## 1. How quality actually works

Faith said:

> so if im recycling my epic modules my chance is just a flat 10% instead of 30% --> 10% --> 10% --> 10%

Almost! It's actually **even better than that.**

The first upgrade roll uses the machine's quality bonus. Every *subsequent* upgrade roll has a 10% chance.

I verified this in the game's `quality/prototypes/quality.lua`, where the quality levels have:

```lua
next_probability = 1,
chain_probability = 0.1,
```

So, assuming a machine with a 30% quality bonus, your probability of producing legendary is:

| Starting quality | Required rolls | Legendary chance | Average outputs per legendary |
|---|---|---:|---:|
| ⚪ Normal | 30% × 10% × 10% × 10% | 0.03% | 3,333 |
| 🟢 Uncommon | 30% × 10% × 10% | 0.3% | 333 |
| 🔵 Rare | 30% × 10% | 3% | 33.3 |
| 🟣 Epic | 30% | **30%** | 3.33 |
| 🟠 Legendary | None | 100% | 1 |

The important thing is that **the first roll resets every time you perform another crafting or recycling operation.**

An epic item going through a machine with 30% quality has a 30% chance of upgrading, not 10%.

Consequently, an epic ingredient is 1,000 times as likely to produce a legendary output as a normal ingredient on the next craft.

That's what makes preserving intermediate qualities so powerful.

## 2. But doesn't recycling destroy 75% of everything?

Yes. This is the strongest argument against recycling, and it's a legitimate consideration.

From your installed game's `recycler/recycling.lua`:

```lua
local final_probability = 4 * result_count * (ingredient.result_count or 1)
```

For ordinary single-output recipes, you get back 25% of each ingredient on average.

However, quality module 3s can be made in an **electromagnetic plant**, which has:

- 50% inherent productivity
- 5 module slots
- 2 base crafting speed

And the recycler has:

- 4 module slots
- 0.5 base crafting speed
- A recycling recipe that takes 1/16th of the original recipe's crafting time

All verified from your game files.

This means that every time you recycle and recraft a batch of modules, you retain, on average:

$$
0.25 \times 1.5 = 0.375
$$

**37.5% of the previous generation's output**, assuming none were removed as legendary.

But those remaining outputs can be of substantially higher quality, and you get *two opportunities* to increase their quality per cycle: once in the recycler and once in the electromagnetic plant.

That's the tradeoff.

## 3. Let's actually make some legendary quality module 3s

The Space Age recipe for a quality module 3 is:

| Ingredient | Quantity |
|---|---:|
| Quality module 2 | 4 |
| Advanced circuit | 5 |
| Processing unit | 5 |
| Superconductor | 1 |

Let's give both competing factories exactly the same starting resources:

- 40,000 normal quality module 2s
- 50,000 normal red circuits
- 50,000 normal blue circuits
- 10,000 normal superconductors

That's enough for **10,000 fresh crafts**, or 15,000 output modules after the electromagnetic plant's productivity bonus.

We'll assume:
- All quality levels are researched.
- Electromagnetic plants and recyclers are filled with legendary quality module 3s.
- Approximately 31.25% crafting quality and 25% recycling quality.
- No speed beacons interfering with quality.
- Legendary outputs are removed immediately.
- Recovered ingredients are sorted by quality and pooled to craft more modules of the corresponding quality.
- Sufficient scale that fractional ingredient leftovers aren't a significant issue.

### Factory A: Just stamp out more production

Craft everything once. Keep the legendaries. Don't recycle.

The expected output is:

| Quality | Expected modules |
|---|---:|
| ⚪ Normal | 10,312.50 |
| 🟢 Uncommon | 4,218.75 |
| 🔵 Rare | 421.88 |
| 🟣 Epic | 42.19 |
| 🟠 Legendary | **4.69** |

Congratulations, you have somewhere between four and five legendary modules and an absolutely enormous pile of unwanted modules.

### Factory B: Recycle everything that's not legendary

Same starting ingredients, but we feed unwanted products into quality-equipped recyclers, sort the resulting ingredients, and recraft them until they're either legendary or lost to recycling.

```text
             Fresh normal ingredients
                        │
                        ▼
           ┌─────────────────────────┐
       ┌──►│  Electromagnetic plants │
       │   │  sorted by quality      │
       │   └────────────┬────────────┘
       │                │
       │                ├──── Legendary ───► OUTPUT
       │                │
       │                ▼
       │   ┌─────────────────────────┐
       │   │       Recyclers         │
       │   │   with quality modules  │
       │   └────────────┬────────────┘
       │                │
       └────────────────┘
          Recovered ingredients
          sorted by quality
```

The expected final result is **338.21 legendary quality module 3s.**

### Head-to-head comparison

| | No recycling | Full recycling |
|---|---:|---:|
| Fresh recipe ingredient sets | 10,000 | 10,000 |
| Total crafting operations | 10,000 | 15,865 |
| Total recycling operations | 0 | 23,459 |
| Legendary modules produced | 4.69 | **338.21** |
| Fresh ingredient sets per legendary | 2,133 | **29.57** |
| Relative legendary yield | 1× | **72.15×** |

This isn't a Monte Carlo simulation with a lucky seed, either. Those are calculated expected values, propagating the probability distribution through successive generations of recycling and crafting.

Using 31% and 24.8% instead to allow for module bonus rounding gives 71.45×, so the conclusion is effectively identical.

## 4. Okay, but it's a megabase. What if resources are practically infinite?

**This is the particularly interesting part of your argument.**

You might reasonably say:

> Who cares about resource efficiency? I'll just stamp out more electromagnetic plants. Recyclers take up space, power, UPS and modules too.

So let's account for the additional machinery.

With the speed penalties from the quality modules, using normal-quality buildings for the comparison:

- An electromagnetic plant takes 40 seconds per quality module 3 craft.
- A recycler takes 9.375 seconds to recycle one quality module 3.

For the previous example:

| | No recycling | Full recycling |
|---|---:|---:|
| Electromagnetic plant machine-seconds | 400,000 | 634,588 |
| Recycler machine-seconds | 0 | 219,927 |
| Total machine-seconds | 400,000 | 854,515 |
| Relative machine time | 1× | 2.14× |
| Relative legendary production | 1× | 72.15× |
| **Legendary output per machine-second** | **1×** | **33.77×** |

In other words, even if you completely ignore the cost of the raw ingredients, and treat an electromagnetic plant and a recycler as equally expensive pieces of machinery:

**The recycling factory produces approximately 34 times as many legendary modules per unit of production machinery.**

And that's before counting the enormous amount of additional upstream infrastructure required to supply the non-recycling factory with fresh quality module 2s, circuits, superconductors, etc.

That doesn't necessarily translate to 34× better UPS — sorting, logistics, inserters, partially utilized machines, and other overhead matter — but it makes a pretty compelling case against simply stamping out more conventional production.

## 5. What if you want to keep some of your modules?

This is where your intuition about using the lower-quality modules initially makes a lot of sense.

I also calculated the outcome of recycling only certain qualities.

Same 10,000 fresh crafts, same endgame setup:

| Recycling policy | Expected legendaries | Improvement |
|---|---:|---:|
| Recycle nothing | 4.69 | 1× |
| Only recycle epic | 14.19 | 3.03× |
| Recycle rare and epic | 53.62 | 11.44× |
| Recycle uncommon, rare and epic | 201.83 | 43.06× |
| Recycle everything except legendary | **338.21** | **72.15×** |

Notice that even recycling the normal modules is extremely valuable. It takes you from 202 to 338 legendary modules.

But if your factory still has a productive use for normal modules, there's a very good argument for keeping them until that demand is satisfied.

**I'd implement an overflow system.**

For example:

- Maintain a logistics network reserve of 2,000 normal quality module 3s.
- Maintain a smaller reserve of uncommon, rare and epic modules.
- Send any production above those thresholds to the upcycling loop.
- Never recycle legendary modules.
- Gradually replace the modules powering the upcycling loop itself with better ones.

That gets you the best of both worlds.

## 6. What about bootstrapping, before you have legendary modules?

It would be a bit circular to suggest you need legendary quality module 3s to make legendary quality module 3s.

So I ran the same calculations using **normal-quality quality module 3s** in both machines.

That's 12.5% quality in the electromagnetic plant and 10% in the recycler.

| | Normal QM3 setup | Legendary QM3 setup |
|---|---:|---:|
| Without recycling | 1.875 | 4.688 |
| With recycling | 40.69 | 338.21 |
| Improvement per fresh ingredient | **21.70×** | **72.15×** |
| Improvement per machine-second | **10.05×** | **33.77×** |

Recycling is still overwhelmingly worthwhile.

And improving the quality of your quality modules has a particularly powerful compounding effect because you're improving the odds on *every generation* of the recycling loop.

## 7. Why the maths works out so dramatically

The reason is essentially that the game's quality probabilities are extremely nonlinear.

Imagine you're trying to get from normal to legendary with a 30% quality machine.

Doing it in a single craft requires:

$$
0.30 \times 0.10 \times 0.10 \times 0.10
= 0.0003
$$

But if you can spread those four upgrades over four separate operations, the probability of getting at least one upgrade on each operation is:

$$
0.30^4 = 0.0081
$$

That's already 27 times as probable, before accounting for ingredient losses, differing machine quality bonuses, or the many other possible paths to legendary.

Recycling destroys most of your material, but it **preserves accumulated quality progress** on the material that survives and gives it fresh opportunities to upgrade.

That's the fundamental advantage.

## 8. Is recycling *ever* a waste?

There are some important qualifications.

Recycling unwanted modules is not necessarily the globally optimal way to manufacture legendary modules from raw ore.

For example, you could instead:

- Quality farm intermediate ingredients.
- Produce legendary circuits through other upcycling chains.
- Produce legendary superconductors separately.
- Assemble legendary modules directly from legendary ingredients.
- Exploit other recipes with more favourable productivity bonuses.

If somebody is arguing that **there are better ways to acquire legendary ingredients than recycling finished modules**, they could absolutely be right. That would require comparing entire production chains, rather than just the final manufacturing stage.

But if they're arguing that **once you have an unwanted pile of non-legendary modules, recycling them is a waste compared with simply making more normal modules**, the maths very strongly disagrees.

---

## Verdict

| Claim | Verdict |
|---|---|
| Higher-quality ingredients have fewer successive rolls to reach legendary | ✅ Correct |
| Epic items have a flat 10% chance to upgrade | ❌ It's the machine's full quality bonus |
| Recycling destroys most of your ingredients | ✅ Correct |
| Therefore recycling is inefficient for legendary production | ❌ Incorrect in this example |
| You should use lower-quality modules before recycling excess | ✅ Sensible |
| Infinite scalability makes recycling pointless | ❌ Recycling also wins on production machinery efficiency |
| Recycling finished products is always the best possible quality strategy | ⚠️ Not established |

**Faith wins this one.** If anything, she's underselling how good her approach is.

I left the calculation script in [`factorio-quality.py`](factorio-quality.py) if either of you wants to play with the numbers. It uses only standard Python, and you can change the crafting quality, recycling quality, and minimum quality to recycle.

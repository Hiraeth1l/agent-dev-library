# Pricing and bundles

Use when: you have sales, cost and competitor data and must find items priced too low, design bundles, or turn a one-off sale into a repeat plan.
Not for: setting software plan tiers from scratch, or price rules for regulated goods.
Checked: 2026-12-22

This is not legal advice. "House rule" means this guide's judgement, not research. Keep pocket price, costs and contribution net of sales tax or VAT, or the margins will be wrong. Only the customer price and competitor price in Step 1 include VAT and delivery.

## Why price comes first
In a study of the average economics of 2,463 companies, a 1% better price with no loss of volume raised operating profit by 11.1%. A 1% rise in volume gave 3.3% ([Marn and Rosiello, 1992, Exhibit 1](https://pages.charlotte.edu/wp-content/uploads/sites/868/2014/12/ManagingPrice.pdf)). It is an old average. Use your own numbers for any decision.

## Step 1. Build one row per item
| Column | Source | Trap |
|---|---|---|
| Units and orders, 12 months | Orders | Remove refunds and test orders |
| Pocket price | Money kept after discounts, rebates and freight you absorb | List price hides leaks. The gap from invoice price to pocket price is the "waterfall" in the [same article](https://pages.charlotte.edu/wp-content/uploads/sites/868/2014/12/ManagingPrice.pdf) |
| Unit cost | Latest landed cost, not the average from last year | Missing freight, duty, waste, packaging |
| Other variable cost | Payment fee, picking, labour, and delivery not already taken off the pocket price | Fees that grow with price. Counting delivery twice |
| Your customer price | What the customer pays, with VAT and delivery | Using pocket price here. That is for margin only |
| Competitor price | What their customer pays: same size and pack, in stock, same VAT and delivery basis | Comparing a sale price with a normal price |
| Date of last price change | Price history | Old prices with new costs |

Collect competitor prices only from public places, such as shelves and websites. Do not swap price information with a competitor. South Africa's Competition Commission says any discussion between competitors about current prices is likely to be treated as price fixing ([Guidelines, Government Gazette 48104, 24 February 2023, para 6.3.2.2](https://www.gov.za/sites/default/files/gcis_document/202302/48104gon3084.pdf)). Check the local rule elsewhere.

## Step 2. Margin maths
```
contribution (C)        = pocket price - all variable cost per unit
contribution margin %   = C / pocket price
markup %                = (price - cost) / cost      (cost 60, price 100: margin 40%, markup 67%)
price for target margin = fixed variable cost / (1 - target margin % - fee % of price)
                          (cost 60, fee 4%, target 40%: 60 / 0.56 = 107.14)

volume you can lose after a rise = 1 - (old C / new C)
extra volume needed after a cut  = (old C / new C) - 1
```

## Step 3. Flag underpriced items
Look first at items with two or more flags and the most units (house rules).

| Flag | Test |
|---|---|
| Cost moved, price did not | Unit cost up 5% or more since the last price change |
| Thin | Contribution margin 10 points or more below its own category median |
| Cheap | Your customer price 10% or more below the median of at least 3 like-for-like competitors |
| Never refused | Quote win rate above 80%, or it sells out before restock |
| Never discounted | Sells at full price in 95% or more of orders |
| Hidden work | Needs more staff time or support than the category norm |

Do not raise the price yet if: the item is what people compare you on, it brings in buyers of high-margin goods, stock is ageing, or a contract fixes the price.

## Step 4. Raise and check
1. Set the new price. Work out the volume you can lose.
2. Change a small group of items. Keep a similar group unchanged for comparison.
3. Run for at least two normal buying cycles. Avoid holidays and stock-outs.
4. Compare total contribution, not units. Watch the rest of the basket too.
5. Keep it if contribution is up against the unchanged group. Roll back if units fall by more than the limit. Honour quotes already accepted.

## Step 5. Find bundle candidates
For items A and B, using orders as the base ([formulas, mlxtend user guide](https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/association_rules/)):

| Measure | Formula | Meaning |
|---|---|---|
| Support | orders with A and B / all orders | How common the pair is |
| Confidence A to B | support(A and B) / support(A) | Of A buyers, how many took B. Not the same in reverse |
| Lift | confidence(A to B) / support(B) | 1 means unrelated. Above 1 means together more than chance |

```sql
-- PostgreSQL. order_lines(order_id, sku). Paid orders only.
WITH lines AS (SELECT DISTINCT order_id, sku FROM order_lines),
n AS (SELECT COUNT(DISTINCT order_id) AS orders FROM lines),
item AS (SELECT sku, COUNT(*) AS cnt FROM lines GROUP BY sku),
pair AS (
  SELECT a.sku AS a, b.sku AS b, COUNT(*) AS both_cnt
  FROM lines a JOIN lines b ON a.order_id = b.order_id AND a.sku < b.sku
  GROUP BY a.sku, b.sku)
SELECT pair.a, pair.b, pair.both_cnt,
       1.0 * both_cnt / n.orders AS support,
       1.0 * both_cnt / ia.cnt AS conf_a_to_b, 1.0 * both_cnt / ib.cnt AS conf_b_to_a,
       1.0 * both_cnt * n.orders / (ia.cnt * ib.cnt) AS lift
FROM pair CROSS JOIN n
JOIN item ia ON ia.sku = pair.a JOIN item ib ON ib.sku = pair.b
WHERE both_cnt >= 30 ORDER BY lift DESC, both_cnt DESC;
```

The query was tested in SQLite 3.50.4 on an invented 2,000-order table, and run again on PostgreSQL 18.6 (PGlite, an in-process build) with the same result.

House rules:
1. Ignore pairs seen in fewer than 30 orders. High lift on 3 orders is noise.
2. Exclude pairs that were already sold as a set or on promotion.
3. High lift with high confidence means many already buy both. A discount there mostly gives money away. Sell convenience instead.
4. The best discount target has lift above 1 but low confidence: they fit, yet most buyers miss one.
5. Lift shows a pattern, not a cause. Test it.

## Step 6. Choose the bundle type
| Type | Use when | Watch |
|---|---|---|
| Mixed: set and single items both sold | Default | Buyers who would have paid full price for both |
| Add-on at checkout | One main item, one small helper | Keep it to one offer |
| Any 3 for X | Many similar items at similar cost | Buyers choosing only the costliest |
| Pure: only sold as a set | Parts are useless alone | Legal limits below |

Pricing by bundle size alone came close to the profit of full mixed bundling in number tests and in one 8-product theatre company ([NBER working paper 13916](https://www.nber.org/papers/w13916)). So start simple: "any 3" before a price for every mix.

South Africa: a supplier may not force a consumer to buy other goods as a condition, unless it can show that convenience outweighs lost choice, or shows economic benefit to consumers, or also sells the items separately at individual prices ([Consumer Protection Act 68 of 2008, s13(1)](https://www.gov.za/sites/default/files/32186_467.pdf)). Selling the items separately too is the simple answer.

## Step 7. Bundle margin and cannibalisation
```
bundle contribution (Cb) = bundle price - all variable costs of the set
gain per bundle = Cb - (share_both x (Ca + Cbi)) - (share_A x Ca) - (share_B x Cbi)
```

`Ca` and `Cbi` are the contributions of A and B alone. The shares are what bundle buyers would have done without the bundle: bought both, only A, only B, or nothing. They add up to 100%.

1. Take first guesses for the shares from the pair data. If the gain is negative at a cautious guess, do not launch.
2. Test with a group that does not see the bundle. Compare contribution per visitor or per customer.
3. Stop if contribution per visitor is not higher, even if bundles sell well.

## Step 8. When a one-off sale can repeat
Say yes only if most of these hold (house rules):

| Check | Pass |
|---|---|
| Natural repeat | The item runs out, wears out, or needs service |
| Steady gap | Middle half of reorder gaps lies within about half to one and a half times the median |
| Already repeating | 25% or more of buyers reorder without a prompt |
| Money | Contribution per delivery stays positive after discount and handling |
| Real benefit | Never running out, priority or care. Not only a discount |

If the gap is uneven, use a reminder or a prepaid pack. If the item is bought once, sell care, refills or service.

```
deliveries needed = (orders per year now x C now) / C per plan delivery
```

Rules to check before charging repeatedly:

| Place | Position on 2026-12-22 |
|---|---|
| UK | New subscription rules cover consumer contracts made on or after 1 January 2027: clear details before sale, reminders roughly every six months for shorter renewals, plus reminders before a trial ends and before renewals of 12 months or more, a 14-day cooling-off period at the start and again after a trial or a 12-month renewal, and online exit if sign-up was online ([government guidance, December 2026](https://assets.publishing.service.gov.uk/media/6acf97da2de3184ccf8b814e/subscription-contracts-rules-guidance.pdf); [SI 2026/1275, regs 1 and 2](https://www.legislation.gov.uk/uksi/2026/1275/made)). Exclusions include utilities, telecoms, finance, and some local food deliveries by very small traders (guidance section 3) |
| EU | For online contracts with a right of withdrawal, a clearly labelled "withdraw from contract here" function must be available through the withdrawal period. Member States apply this from 19 June 2026 ([Directive (EU) 2023/2673](https://eur-lex.europa.eu/eli/dir/2023/2673/oj)). Check the national law |
| US | Online: show all material terms before taking billing details, get express informed consent, and give a simple way to stop ([15 USC 8403](https://www.law.cornell.edu/uscode/text/15/8403)). The FTC's 2024 rule was vacated and it asked for comment on a new one in March 2026 ([FTC, 2026-03-11](https://www.ftc.gov/news-events/news/press-releases/2026/03/ftc-seeks-public-comment-response-advance-notice-proposed-rulemaking-regarding-negative-option)). No newer proposed rule was found by 2026-12-22. State laws also apply |
| South Africa | Fixed-term consumer deals (not deals between two companies or other juristic persons): the consumer may cancel on 20 business days' notice, and you must warn them 40 to 80 business days before expiry. After expiry it runs month to month unless the consumer ends or renews it ([CPA s14](https://www.gov.za/sites/default/files/32186_467.pdf)). The maximum is 24 months unless a longer term is agreed and shows a financial benefit to the consumer ([Regulation 5, 1 April 2011](https://www.gov.za/sites/default/files/gcis_document/201409/34180rg9515gon293.pdf)). A reasonable cancellation penalty may apply |

Amendments checked: the one amending Act that [gov.za lists](https://www.gov.za/documents/consumer-protection-act) changes only s71 of the South African Act ([Act 19 of 2014, Schedule](https://www.parliament.gov.za/storage/app/media/Acts/2014/Act_19_of_2014_National_Credit_Amendment_Act.pdf)), and the [2026 amendment regulations](https://faolex.fao.org/docs/pdf/saf247485.pdf) leave regulation 5 alone. Unconfirmed: any other change between 2011 and 2026.

## Worked example
All numbers are invented, in currency units (CU), net of tax unless stated.

**Underpriced item.** Pocket price 100, cost 60, fee 4%. The customer pays 115: 15% VAT, free delivery, and the seller's delivery cost is ignored here. C = 100 - 60 - 4 = 36. Three competitors have a median of 132 on the same basis, so ours is 13% lower, and cost rose 9% since the last price change. Two flags. New pocket price 108 (customer pays 124.20): C = 108 - 60 - 4.32 = 43.68. Volume you can lose = 1 - 36 / 43.68 = 17.6%. At 1,000 units a year and a 5% loss: 950 x 43.68 = 41,496 against 36,000. Test it.

**Pair.** 2,000 orders. A is in 300, B in 400, both in 120. Support = 6%. Confidence A to B = 40%, B to A = 30%. Lift = 0.40 / 0.20 = 2.0. Chance alone would give 60 joint orders. Good fit, and 60% of A buyers still miss B.

**Bundle.** A: price 200, contribution 80. B: price 80, contribution 50. Set price 255 (9% off 280), costs 150, so Cb = 105.

| Without the bundle they would have bought | Cautious | Bad case |
|---|---|---|
| Both at full price | 30% | 60% |
| Only A | 55% | 30% |
| Only B | 5% | 0% |
| Nothing | 10% | 10% |
| Contribution replaced | 85.50 | 102.00 |
| **Gain per bundle** | **19.50** | **3.00** |

It works in both cases, but the bad case leaves almost nothing for extra packing. Set the stop rule at 60% "would have bought both".

**Repeat plan.** Buyers reorder 3.2 times a year at contribution 50 = 160. The plan gives 10% off a price of 120 and adds 2 handling, so contribution is 50 - 12 - 2 = 36. Deliveries needed = 160 / 36 = 4.4 a year. If subscribers stay for only 4 deliveries, the plan loses money. Offer free delivery slots or priority instead of 10% off.

## Sources
- Marn and Rosiello, Managing Price, Gaining Profit, Harvard Business Review, 1992 (university-hosted copy). https://pages.charlotte.edu/wp-content/uploads/sites/868/2014/12/ManagingPrice.pdf
- mlxtend user guide, association rules. No version shown, read 2026-12-22. https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/association_rules/
- Chu, Leslie and Sorensen, NBER working paper 13916, 2008 (abstract read). https://www.nber.org/papers/w13916
- Competition Commission of South Africa, Guidelines on exchange of competitively sensitive information, 2023-02-24. https://www.gov.za/sites/default/files/gcis_document/202302/48104gon3084.pdf
- South Africa, Consumer Protection Act 68 of 2008, as first published in 2009. https://www.gov.za/sites/default/files/32186_467.pdf
- South Africa, Consumer Protection Act Regulations, 2011-04-01. https://www.gov.za/sites/default/files/gcis_document/201409/34180rg9515gon293.pdf
- South Africa, Consumer Protection Act Amendment Regulations, GN R.7380, Gazette 54521, 2026-04-15 (FAO-hosted copy). https://faolex.fao.org/docs/pdf/saf247485.pdf
- South Africa, National Credit Amendment Act 19 of 2014, Schedule. https://www.parliament.gov.za/storage/app/media/Acts/2014/Act_19_of_2014_National_Credit_Amendment_Act.pdf
- UK, Guidance on the subscription contracts rules, December 2026. https://assets.publishing.service.gov.uk/media/6acf97da2de3184ccf8b814e/subscription-contracts-rules-guidance.pdf
- UK, SI 2026/1275, in force 2027-01-01. https://www.legislation.gov.uk/uksi/2026/1275/made
- EU, Directive (EU) 2023/2673, 2023-11-22. https://eur-lex.europa.eu/eli/dir/2023/2673/oj
- US, 15 USC 8403 (Cornell copy). https://www.law.cornell.edu/uscode/text/15/8403
- US FTC, press release on the Negative Option Rule, 2026-03-11. https://www.ftc.gov/news-events/news/press-releases/2026/03/ftc-seeks-public-comment-response-advance-notice-proposed-rulemaking-regarding-negative-option

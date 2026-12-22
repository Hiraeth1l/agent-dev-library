# Repeat business and loyalty

Use when: you want to score customers, win the second order, time reorder messages, or decide whether a loyalty programme would pay.
Not for: stopping cancellations on a software subscription, or writing the messages themselves.
Checked: 2026-12-22

Not legal or accounting advice. "House rule" means this guide's judgement, not research.
Order of work: score customers, fix the second order, time the reorder reminder. Only then ask whether a loyalty programme beats those three.

## Step 1. RFM scoring
RFM means recency (last order), frequency (number of orders) and monetary (money spent). Each is scored 1 to 5, where 5 is best.
Input table: `orders(customer_id, ordered_on date, net_amount numeric, status text)`. Change the two dates and the status value.

```sql
WITH params AS (SELECT DATE '2026-12-01' AS as_of, DATE '2024-12-01' AS window_start),
paid AS (
  SELECT o.customer_id, o.ordered_on, o.net_amount FROM orders o CROSS JOIN params p
  WHERE o.status = 'paid' AND o.customer_id IS NOT NULL AND o.ordered_on >= p.window_start AND o.ordered_on < p.as_of
    AND o.net_amount > 0),
per_customer AS (
  SELECT customer_id, MAX(ordered_on) AS last_order,
         COUNT(DISTINCT ordered_on) AS frequency, SUM(net_amount) AS monetary
  FROM paid GROUP BY customer_id),
ranked AS (
  SELECT c.*, p.as_of - c.last_order AS recency_days,
         PERCENT_RANK() OVER (ORDER BY last_order) AS r_pr,
         PERCENT_RANK() OVER (ORDER BY frequency)  AS f_pr,
         PERCENT_RANK() OVER (ORDER BY monetary)   AS m_pr
  FROM per_customer c CROSS JOIN params p),
scored AS (
  SELECT customer_id, recency_days, frequency, monetary,
         CAST(LEAST(5, 1 + FLOOR(r_pr * 5)) AS integer) AS r,
         CAST(LEAST(5, 1 + FLOOR(f_pr * 5)) AS integer) AS f,
         CAST(LEAST(5, 1 + FLOOR(m_pr * 5)) AS integer) AS m FROM ranked)
SELECT *, CASE
    WHEN r <= 2 AND frequency >= 2 AND (f >= 4 OR m >= 4) THEN 'Good, going quiet'
    WHEN r <= 2                                          THEN 'Lapsed'
    WHEN r >= 4 AND f >= 4 AND m >= 4                    THEN 'Best'
    WHEN frequency >= 2                                  THEN 'Repeat'
    WHEN r >= 4                                          THEN 'Recent, one order'
    ELSE 'One order, cooling'
  END AS segment FROM scored ORDER BY r DESC, f DESC, m DESC, customer_id;
```

Why `PERCENT_RANK` and not `NTILE(5)`: `NTILE` splits rows into equal groups, so customers with the same order count can get different scores. `PERCENT_RANK` depends on rank, so ties share one score ([PostgreSQL 19 window functions](https://www.postgresql.org/docs/current/functions-window.html)). If most customers have one order, they all get F = 1, which is right.

Traps: Same-day orders count as one. Before all three queries: take each refund off its original order, so a full refund becomes 0 and drops out; never keep a refund as its own row; merge duplicate customers; turn timestamps into local dates. "One order" here means one inside the window, so check all history before you send a second-order message.

Scores are relative. In a weak year, or with few customers, someone from 8 months ago can score R = 4. Once Step 3 is done, replace both `r <= 2` tests in the `CASE` with `recency_days >` your shop-wide p75 gap, and keep the branch order.

Under about 200 customers, also replace the three `CAST` lines with fixed cut-offs (house rule, starting values). Put your p75 gap in days in place of `60` and your usual order value in place of `500`:

```sql
         CASE WHEN recency_days <= 0.5 * 60 THEN 5 WHEN recency_days <= 60 THEN 4
              WHEN recency_days <= 1.5 * 60 THEN 3 WHEN recency_days <= 3 * 60 THEN 2 ELSE 1 END AS r,
         CAST(LEAST(5, frequency) AS integer) AS f,
         CAST(LEAST(5, GREATEST(1, FLOOR(monetary / 500.0))) AS integer) AS m FROM ranked)
```

| Segment | Do | Do not |
|---|---|---|
| Best | Early access, thanks, ask for a referral | Discount |
| Good, going quiet | Personal message, ask what changed | Mass coupon first |
| Repeat | Reorder reminder, matching item | Over-message |
| Recent, one order | Help them use it, then a second-order prompt | Ask for loyalty before delivery |
| One order, cooling; Lapsed | One useful offer, then stop | Keep paying to message |

## Step 2. Second order
Measure only customers who have had the full time to return. Otherwise new buyers drag the rate down falsely. Use all order history here, not a window, or old customers will look new. Change `2026-12-01` to the `as_of` date you used in step 1.

```sql
WITH days AS (
  SELECT DISTINCT customer_id, ordered_on FROM orders
  WHERE status = 'paid' AND customer_id IS NOT NULL AND net_amount > 0),
seq AS (
  SELECT customer_id, ordered_on,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY ordered_on) AS n,
         LEAD(ordered_on) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS next_on
  FROM days)
SELECT COUNT(*) AS first_buyers,
       SUM(CASE WHEN next_on - ordered_on <= 90 THEN 1 ELSE 0 END) AS came_back_90d,
       1.0 * SUM(CASE WHEN next_on - ordered_on <= 90 THEN 1 ELSE 0 END)
         / NULLIF(COUNT(*), 0) AS second_order_rate
FROM seq WHERE n = 1 AND ordered_on <= DATE '2026-12-01' - 91;
```

`value of a better rate = first buyers x rise in rate x contribution of a second order - cost of the prompts`
Send in this order: delivery check, help to use it, then the prompt. Send the prompt before the usual gap, not after it.

## Step 3. Reorder timing
This version works per product, for things that run out. It also needs `order_id` on `orders` and a table `order_lines(order_id, product_id)`. For product groups, swap `product_id` for your group column everywhere. For the shop-wide p75 that Step 1 needs, remove `product_id`, the join to `order_lines` and the final `GROUP BY`.

```sql
WITH days AS (
  SELECT DISTINCT l.product_id, o.customer_id, o.ordered_on
  FROM orders o JOIN order_lines l ON l.order_id = o.order_id
  WHERE o.status = 'paid' AND o.customer_id IS NOT NULL AND o.net_amount > 0),
gaps AS (
  SELECT product_id, ordered_on - LAG(ordered_on) OVER (
           PARTITION BY product_id, customer_id ORDER BY ordered_on) AS gap_days
  FROM days)
SELECT product_id, COUNT(gap_days) AS gaps,
       PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY gap_days) AS p25,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY gap_days) AS median,
       PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY gap_days) AS p75
FROM gaps GROUP BY product_id;
```

House rules: first reminder between p25 and the median, less delivery time. One follow-up near p75. Treat as "going quiet" after p75. With 3 or more gaps for one customer, time the first reminder from that customer's own median and call them quiet at twice that median.
Limit: gaps exist only for people who came back. This query says when, not how many. Step 2 says how many.

South Africa: an electronic marketing message to a customer without separate consent needs all of these: details collected during a sale, your own similar products, and a free, easy way to object at collection and in every message. Every message must also name the sender and give an opt-out contact ([POPIA s69](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf); the Information Regulator [restated the consent and customer rule in April 2026](https://inforegulator.org.za/wp-content/uploads/2026/04/MEDIA-STATEMENT-REGULATOR-NOTES-PUBLISHED-GAZETTE-OF-THE-CONSUMER-PROTECT-ACT-AMENDMENT-REGULATIONS-2026.pdf)). Check local law elsewhere.
Also in South Africa since 15 April 2026: a direct marketer may not contact consumers to promote goods unless it is on the National Consumer Commission's opt-out registry, must renew yearly, and must clean its list against the registry monthly. Fees in 2026: R2,574 to register, R1,930.50 to renew, R0.12 per entry cleaned ([GN R.7380, reg 4(7) and Annexure N](https://faolex.fao.org/docs/pdf/saf247485.pdf)). The text has no exception for messages to your own customers. Registration opened on 15 September 2026, cleaning is free until April 2027, and consumer blocks start from May 2027 ([government statement, 2026-10-07](https://www.gov.za/news/media-statements/national-consumer-commission-launches-national-opt-out-registry-07-oct-2026)). The registration deadline was moved to 31 January 2027 ([EWN, 2026-12-18](https://www.ewn.co.za/2026/12/18/national-consumer-commission-extends-spam-call-registration-deadline)). Unconfirmed: the Commission's own notice of that extension, and its final guidelines.

## Step 4. Would a loyalty programme pay?
What studies found:
- A convenience store chain: heavy buyers claimed the most rewards but did not change buying. Light and moderate buyers slowly bought more ([Liu, 2007](https://www.yupingliu.com/wordpress/research/loyalty-habit-research/long-term-impact-of-loyalty-programs/)).
- A golf course with a free round after ten: the heaviest users did not speed up near the reward. Only a small group of infrequent players did ([Stanford, 2006-10-01](https://www.gsb.stanford.edu/insights/loyalty-programs-can-be-waste-money)).

So the main cost is paying people for orders they would place anyway. Members spending more than non-members proves nothing, because keen buyers join.

```
e = reward value earned per 1 spent           (5% = 0.05)
r = share of rewards that will be used        (1 - r = breakage)
c = true cost of 1 of reward value            (1 if it replaces a full-price sale;
                                               item cost / price if they would not have bought it)
m = contribution margin       S = yearly spend per member without the programme
K = yearly running cost per member (software, staff, messages, share of setup)

reward cost rate = e x r x c
break-even rise in spend (u) = (e x r x c + K / S) / (m - e x r x c)
yearly profit per member at rise u = S x u x m - S x (1 + u) x e x r x c - K
```
If `m` is not larger than `e x r x c`, no rise in spend can save it.
Never plan on breakage for profit. Rewards that nobody uses do not change behaviour either. Test the sums at r = 100% as well.

### Liability
Points already earned are a debt to customers. Ask the accountant which standard applies.
- Working figure for cash planning: `points outstanding x value per point x expected use x c`.
- Under IFRS 15, points that give a "material right" are a separate promise. Part of the sale price is held back and counted as revenue when points are used or expire (para B40). Expected breakage is counted in proportion to the points used, if you expect to be entitled to it (B46) ([IFRS 15, 2026 issued text](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs15.html)).
- Official example: sales of 100,000 earn 10,000 points worth 1 each, 9,500 expected to be used. 8,676 is allocated to points. After 4,500 are used, 4,110 is revenue and 4,566 stays a liability ([Example 52](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs15-ie.html)).

### Design choices
| Choice | Start with | Reason |
|---|---|---|
| Reward | Something with high value to them and low cost to you | Lowers `c` |
| First reward | Reachable by the third order (house rule) | Light buyers can feel it |
| Head start | A small bonus with a stated reason | Bonus progress made people more likely to join and stay loyal ([news release, 2006](https://www.eurekalert.org/news-releases/904084)) |
| Expiry | Long, clear, with a reminder | Surprise expiry breaks trust |

South Africa, [Consumer Protection Act s35](https://www.gov.za/sites/default/files/32186_467.pdf): state the terms clearly; accept enough points whenever stock is open to other buyers; give the same quality; do not force another purchase; no handling fee if members already pay a periodic fee. Blocked periods need 20 business days' written notice and may total no more than 90 days in a calendar year. Unconfirmed: whether the three-year life of prepaid vouchers in s63 ever covers earned points. A paid membership that renews may also be a subscription: see [pricing-and-bundles.md](pricing-and-bundles.md).

### Do not run a programme when
- Break-even rise is above what a small test has shown.
- Customers buy once every few years, or leave because of poor service or empty stock.
- Most sales come from a few heavy buyers who already buy everything from you.
- You cannot fund the debt if everyone claims at once.

### Prove it
Hold back a random group that gets no programme. Compare contribution per customer across everyone in each group, not only those who joined. To detect a move from 25% to 30% reordering you need about 1,250 customers in each group (two-sided 5% error, 80% power). This uses the normal approximation, like the [NIST sample size method for proportions](https://www.itl.nist.gov/div898/handbook/prc/section2/prc242.htm), with both groups' variance added. With fewer customers, expect only a rough answer.

## Worked example
All numbers are invented, in currency units (CU). 2,000 members, S = 3,000, m = 35%, e = 5%, r = 70%. Fixed cost 60,000 plus 5 per member, so K = 35.

| | Reward replaces a full-price sale (c = 1) | Reward is an extra item at cost (c = 0.65) |
|---|---|---|
| Reward cost rate | 3.50% | 2.275% |
| K / S | 1.167% | 1.167% |
| Break-even rise | 4.667% / 31.5% = **14.8%** | 3.442% / 32.725% = **10.5%** |
| Profit per member at an 8% rise | 84 - 113.40 - 35 = **-64.40** | 84 - 73.71 - 35 = **-24.71** |

An 8% rise loses money both ways: about 128,800 or 49,420 a year. Decision: do not launch.

Compare the second-order fix: 1,500 first buyers a year, rate from 25% to 29%, contribution 105 per second order, prompts cost 1,500. Value = 1,500 x 0.04 x 105 - 1,500 = 4,800. Small, but positive and with no points debt. Do this first.

## What was tested
Run on 2026-12-22 in SQLite 3.50.4 and PGlite with small invented tables, reading the SQL from this file.
- RFM and second-order queries: passed in SQLite. RFM results matched a separate Python version on 300 random customers, with all six segments present. Other checks covered ties, same-day orders, refunds, future and blank-customer rows, the date window, and the 90 and 91 day edges. Dates were replaced by day numbers, and `FLOOR` and `LEAST` were supplied by Python.
- All three queries also ran unchanged on PostgreSQL 19.0 (PGlite, an in-process build). Second-order and reorder results, including `PERCENTILE_CONT`, matched known answers.
- Later the same day the `net_amount > 0` filter, the `CASE` order and the fixed cut-offs were changed. All queries were rerun on PostgreSQL 19.0 (PGlite) only, with known answers.
- Not run on a full PostgreSQL server or on real data. Run it on a copy and check five customers by hand first. The worked example sums were recalculated by script.

## Sources
- PostgreSQL 19 documentation: https://www.postgresql.org/docs/current/functions-window.html and https://www.postgresql.org/docs/current/functions-aggregate.html (`percentile_cont`)
- Liu, Journal of Marketing 71(4), 2007 (author's summary). https://www.yupingliu.com/wordpress/research/loyalty-habit-research/long-term-impact-of-loyalty-programs/
- Stanford Graduate School of Business on Hartmann and Viard, 2006-10-01. https://www.gsb.stanford.edu/insights/loyalty-programs-can-be-waste-money
- Nunes and Dreze, news release on the endowed progress effect, 2006-01-30. https://www.eurekalert.org/news-releases/904084
- IFRS 15, 2026 issued text (paras B39 to B47) and Illustrative Examples (Example 52). https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs15.html and https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs15-ie.html
- South Africa, Consumer Protection Act 68 of 2008, as first published in 2009, ss35 and 63. https://www.gov.za/sites/default/files/32186_467.pdf
- South Africa, opt-out registry: GN R.7380, Gazette 54521, 2026-04-15 (FAO-hosted copy) https://faolex.fao.org/docs/pdf/saf247485.pdf ; government statement, 2026-10-07 https://www.gov.za/news/media-statements/national-consumer-commission-launches-national-opt-out-registry-07-oct-2026 ; EWN, 2026-12-18 https://www.ewn.co.za/2026/12/18/national-consumer-commission-extends-spam-call-registration-deadline
  Information Regulator statement, 2026-04-21: https://inforegulator.org.za/wp-content/uploads/2026/04/MEDIA-STATEMENT-REGULATOR-NOTES-PUBLISHED-GAZETTE-OF-THE-CONSUMER-PROTECT-ACT-AMENDMENT-REGULATIONS-2026.pdf
- South Africa, Protection of Personal Information Act 4 of 2013, as first published, s69. https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf
- NIST/SEMATECH e-Handbook, sample sizes for proportions. No date shown, read 2026-12-22. https://www.itl.nist.gov/div898/handbook/prc/section2/prc242.htm

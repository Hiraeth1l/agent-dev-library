# Reputation sources: where to check reviews and complaints

Use when: finding out what customers say about a business or competitor, setting up review monitoring, or writing replies.

Not for: defamation disputes, removing honest criticism, or buying reviews. Get a lawyer for legal threats.

Checked: 2026-12-22

## Steps

1. List every name customers use: brand, old name, app name, product names, common misspellings.
2. Pick sources by region from the tables. Use at least three types: open review site, map or store, complaints body.
3. Check the access rule for each source before you collect anything. Default to reading by hand or using your own business account.
4. Take a sample with the method below.
5. Code each review into the theme table.
6. Fix the cause, then reply, then ask new customers for honest reviews.
7. Repeat monthly with the same method so results compare.

## Access rule for agents

- Do not scrape. A public page is not permission. Hellopeter and Trustpilot both ban it in their terms.
- Trustpilot's reviewer terms also cover automated tools such as AI agents ([terms](https://legal.trustpilot.com/for-reviewers/end-user-terms-and-conditions)).
- Order of choice: export from the owner's account, official API, licensed tool, manual reading with short notes.
- Store the link, date, rating and your own summary. Leave out names, phone numbers and order numbers.
- Vendor adverts that say "scraping is legal" are not evidence.

## South Africa

| Source | What it shows | Reply | API or export | Automated collection |
|---|---|---|---|---|
| Hellopeter | Consumer complaints and praise | Needs a paid subscription ([terms 6.1.3](https://www.hellopeter.com/terms)). Growth plan listed at R849 a month, R764 on annual billing, excluding VAT, 14-day trial ([pricing](https://biz.hellopeter.com/pricing)) | API access on some plans (pricing page) | Banned: no robot, spider or scraping (terms 7.3.3) |
| Google Business Profile | Local reviews and stars | Yes, for verified locations | Yes, see below | No scraping |
| Consumer Goods and Services Ombud | Complaint route for goods and services | Through the case process | No public API found | Read published material only: [CGSO](https://www.cgso.org.za/) |
| National Consumer Commission | Regulator news, recalls, enforcement | Through the case process | No public API found | [NCC](https://thencc.org.za/) |
| Takealot | Product reviews. Takealot said in 2024 that only buyers of the product can review it ([TechCentral](https://techcentral.co.za/product-ratings-peril-bots-ai-e-commerce/253072/), secondary) | Unconfirmed: seller reply option | Unconfirmed | Unconfirmed: read by hand |

A complaints site attracts unhappy people. Use it to find themes, not to measure overall satisfaction.

## UK, EU and US

| Region | Source | What to know |
|---|---|---|
| UK, EU | Trustpilot | Businesses may invite reviews but must be fair, neutral and offer no incentive. Businesses can claim a profile and reply ([guidelines](https://corporate.trustpilot.com/legal/for-businesses/guidelines-for-businesses)). Text and data mining needs consent ([business terms](https://corporate.trustpilot.com/legal/for-businesses/terms-of-use-and-sale-for-businesses)) |
| UK | CMA cases | Shows enforcement, not customer opinion ([review cases](https://www.gov.uk/cma-cases/online-consumer-reviews)) |
| EU | National consumer bodies | The EU online dispute platform closed on 20 July 2025. Remove old links to it ([European Commission](https://consumer-redress.ec.europa.eu/site-relocation_en)) |
| US | Better Business Bureau | Terms bar using the site to compile data for another service, and limit copying to personal, non-commercial use ([terms](https://www.bbb.org/terms-of-use), sections 2 and 7). Unconfirmed: reply and API options. Read by hand |
| US | Yelp | The API gives 3 short extracts per business by default, not full reviews. Cache for 24 hours at most ([Yelp FAQ](https://docs.developer.yelp.com/docs/fusion-faq)) |
| US | CFPB complaint database | Financial products only. Has a public API ([docs](https://cfpb.github.io/api/ccdb/api.html)) |
| Any | Reddit | Robots file blocks all crawlers and points to its content policy ([robots.txt](https://www.reddit.com/robots.txt)). Read by hand or use an approved API |
| Any | Tripadvisor | Robots file blocks many named AI crawlers ([robots.txt](https://www.tripadvisor.com/robots.txt)). Read by hand |
| Any | Facebook recommendations | Unconfirmed: whether an API route still works. The [Meta reference page](https://developers.facebook.com/docs/graph-api/reference/page/ratings/) could not be read, and secondary reports say newer versions dropped it. Use the Page inbox |

## Google, app stores and marketplaces

| Source | Reply | Official access | Limits |
|---|---|---|---|
| Google Business Profile | One reply per review; a new one replaces the old. Replies are moderated | [Reviews API, v1alpha](https://developers.google.com/my-business/content/reviews-api), your own locations | Alpha features can change. Access must be requested |
| Google Places API | No | At most 5 reviews per place, sorted by relevance ([reference](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places)) | No caching or scraping beyond set exceptions; show attribution ([policy](https://developers.google.com/maps/documentation/places/web-service/policies)). Five reviews is not a sample |
| Google Play | Yes, 350 characters by API | [Reply to Reviews API](https://developers.google.com/android-publisher/reply-to-reviews), own apps | Lists only reviews made or changed in the last week. 200 reads an hour, 2 000 replies a day. Older ones need a Play Console export |
| Apple App Store | One public response per review; you can edit it. Can take 24 hours to show ([help](https://developer.apple.com/help/app-store-connect/monitor-ratings-and-reviews/respond-to-reviews)) | [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi/customer-reviews), own apps | Ratings differ by country. Check each one |
| Amazon | Brand owners can contact some low-star reviewers through the [Customer Reviews tool](https://sell.amazon.com/tools/customer-reviews) | [Customer Feedback API](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api) gives insights from reviews and returns | No reward for writing, changing or removing a review ([Amazon rules](https://www.amazon.com/gp/help/customer/display.html?nodeId=GLHXEX85MENUE4XF)) |

Asking for reviews:
- Google Maps bans payment, discounts or free goods for posting, changing or removing a review ([policy](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).
- Google Play bans incentives for ratings ([policy](https://support.google.com/googleplay/android-developer/answer/9898684?hl=en)).
- Apple can remove developers who use paid, filtered or fake feedback, and wants its own review prompt used ([guidelines](https://developer.apple.com/app-store/review/guidelines/)).

## Sampling method

The numbers here are working rules, not a standard.

1. Fix the window: last 12 months, plus the last 90 days shown separately.
2. Per source: if there are 100 reviews or fewer, read all. If more, read 100: 20 from each star level, chosen by even spacing through the date list. If a star level has fewer than 20, take all of it and record the shortfall. Do not use the "most relevant" order.
3. Write down the true star split. Star-balanced samples find themes, but cannot give the overall share of a theme unless you weight them back.
4. To estimate a share, take 100 by date only. With 100 random reviews the margin is about 10 points either way. With 30 it is about 18.
5. Count a person once, even if they post on three sites.
6. Mark possible fakes: same wording, burst of dates, no detail, reviewer with one review. Mark them "suspect". Do not accuse.
7. Have a second reader code 20 reviews. If you agree on fewer than 16, make the themes clearer.
8. Do the same for two competitors. A theme everyone has is an industry problem. A theme only you have is yours.

## Theme table

| Theme | Count | Share | 90-day trend | Severity 1-5 | Typical words (paraphrased) | Root cause | Owner | Fix by | Proof of fix |
|---|---|---|---|---|---|---|---|---|---|
| Delivery late | | | | | | | | | |
| No reply from support | | | | | | | | | |
| Refund slow or refused | | | | | | | | | |
| Product not as described | | | | | | | | | |
| Price or hidden cost | | | | | | | | | |
| Staff praise | | | | | | | | | |

Priority = count x severity. Safety, fraud, privacy and discrimination go to the top at any count.

## Reply rules

1. Reply within 1 working day for 1 and 2 stars, 3 days for the rest. (House target.)
2. Check the facts first. Then: thank, name the problem, say what you did, give a contact route.
3. Keep it under 80 words. Google Play allows 350 characters by API.
4. Never confirm private details in public, even if the reviewer did.
5. Never offer money or a gift to change or delete a review. Refund because it is owed, and do not link it to the review.
6. Never threaten. In the US, groundless legal threats to suppress reviews break the FTC rule (s 465.7).
7. Report a fake through the platform's own form, with evidence. Reply politely while you wait.
8. Do not paste the same text everywhere. A person approves replies on legal, safety or press matters.

Template: "Thank you for telling us. Your order arrived nine days late and we did not update you. That is our fault. We have refunded the delivery fee and changed the courier. Please contact [support route] with your order number so we can check the rest."

Only use claims that are true for that case.

## Fake-review law pointers (not legal advice)

| Place | Rule | Source |
|---|---|---|
| UK | Always unfair: fake reviews, hidden incentives, misleading display, and publishing reviews without reasonable steps to stop and remove fakes. Hiding negative reviews counts as misleading | [Digital Markets, Competition and Consumers Act 2024, Schedule 20, para 13](https://www.legislation.gov.uk/ukpga/2024/13/schedule/20) and [CMA208 guidance](https://www.gov.uk/government/publications/fake-reviews-cma208) |
| UK enforcement | The CMA opened 5 investigations on 26 March 2026. An investigation is not a finding. Fines can reach 10% of global turnover | [CMA cases](https://www.gov.uk/cma-cases/online-consumer-reviews); [CMA, 27 March 2026](https://www.gov.uk/government/news/fake-and-misleading-reviews-5-businesses-under-cma-investigation) |
| EU | Traders must say whether and how they check that reviews come from real buyers. Claiming reviews are from real buyers without reasonable checks, and fake or distorted reviews, are banned (Unfair Commercial Practices Directive art 7(6); Annex I, 23b and 23c) | [Directive 2019/2161](https://eur-lex.europa.eu/eli/dir/2019/2161/oj/eng), art 3. Read in the [UK archive copy](https://www.legislation.gov.uk/eudr/2019/2161), because EUR-Lex returned an empty page |
| US | Bans fake reviews, paying for a chosen sentiment, undisclosed insider reviews and some suppression | [16 CFR Part 465](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465) |
| US contracts | Standard terms that ban or fine honest customer reviews are void (Consumer Review Fairness Act) | [15 USC 45b](https://www.law.cornell.edu/uscode/text/15/45b) |
| US penalty | Up to $53,088 per violation. No 2026 increase | [16 CFR 1.98](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-A/part-1/subpart-L/section-1.98); [FTC notice, 15 Sept 2026](https://public-inspection.federalregister.gov/2026-18853.pdf) |
| South Africa | False, misleading or deceptive marketing claims are banned, including through someone acting for you (s 41) | [Consumer Protection Act 68 of 2008](https://www.gov.za/sites/default/files/32186_467.pdf) |
| South Africa, ads | Paid posts and free or loaned goods must be disclosed (3.1 and 4.1) | [ARB Social Media Appendix, 2026-02](https://arb.org.za/code-file-downloads/Appendix_Social_Media_v2026-02.pdf) |

Unconfirmed: no South African law that names fake online reviews was found. Section 41 is the general rule.

## Worked example (invented numbers)

A shop has 240 Google reviews and 38 on Hellopeter. The reader takes 100 Google reviews by date and all 38 on Hellopeter.

| Theme | Google (of 100) | Hellopeter (of 38) | Severity | Priority |
|---|---|---|---|---|
| Late delivery | 14 | 17 | 3 | 93 |
| Refund slow | 5 | 13 | 4 | 72 |
| Staff praise | 41 | 1 | - | Keep |

Correct finding: "About 14% of recent Google reviews mention late delivery, give or take 7 points. It is also the top Hellopeter theme." Wrong finding: "45% of customers get late deliveries." That mixes complaints with all customers.

Action: send a delay message on day 3, set a 5-day refund limit, reply to the open cases, then count again in 90 days.

## Sources

Links are inline and were read on 2026-12-22, except items marked secondary or Unconfirmed. Recheck each quarter: Hellopeter prices, Google v1alpha status, Trustpilot terms, CMA cases, FTC penalty.

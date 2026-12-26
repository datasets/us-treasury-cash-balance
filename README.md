On 23 December 2026 the US government had $873 billion in its main bank account, the Treasury General Account at the Federal Reserve. On 1 June 2023 it had $23 billion. This dataset has the balance at the end of every working day since October 2005, from the Daily Treasury Statement.

## What stands out

- **The account came close to empty in the debt limit standoff of 2023.** The Treasury [says](https://home.treasury.gov/system/files/136/20231106_IAWG_report.pdf) it held $447 billion at the start of that year and $23 billion on 1 June, the lowest since October 2015. The [limit was suspended](https://www.congress.gov/crs-product/R48209) on 3 June.
- **The most it has ever held is $1.8 trillion**, on 27 July 2020, early in the pandemic.
- **It passed $1 trillion again in October 2025 and in 2026.** The high of 2026, up to 23 December, was $1.05 trillion on 27 October, the most since March 2021.
- **It used to run on far less.** The balance averaged about $5 billion in 2006 and 2007, when the Treasury kept most of its cash in [accounts at commercial banks](https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_20070601.pdf).
- **Huge sums pass through it.** On 30 April 2026 the Treasury paid out $583 billion in one day, most of it to repay debt falling due.

## Data

- `data/daily.csv`: one row per working day, in millions of dollars. Closing and opening balance throughout. Money paid in and out from 18 April 2022. Cash held in other accounts until 15 April 2022.

## Caveats

- **A high balance is not a surplus.** Most of the money comes from selling debt.
- **Early years don't compare well with later ones.** Add the other accounts to see all the cash the Treasury had then. In October 2008 those held far more than the main account.
- **Balances swing with the calendar.** They jump around tax days and when debt is sold or repaid, so compare the same time of year.
- **Not adjusted for inflation.**
- **For the debt itself**, see [US federal debt](https://datahub.io/core/us-federal-debt) and [Treasury auctions](https://datahub.io/core/us-treasury-auctions).

## Source and licence

US Treasury, Fiscal Data, [Daily Treasury Statement: Operating Cash Balance](https://fiscaldata.treasury.gov/datasets/daily-treasury-statement/operating-cash-balance), retrieved 26 December 2026. US government work, in the public domain; the Treasury offers it ["free, without restriction"](https://fiscaldata.treasury.gov/api-documentation/#license-and-authorization).

## Upkeep

Updated daily, Monday to Friday. The Treasury publishes each day's statement on the next working day; a job fetches and checks it. Figures quoted here and in the chart text are as of 23 December 2026.

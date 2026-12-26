# Provenance

`operating_cash_balance.csv.gz` (sha256 570ba12ba885436f3a844ffd22d1f7f4eb3d5d7206621a352b755346ad0512cb): every row of the table "Operating Cash Balance" in the Daily Treasury Statement, US Department of the Treasury, Bureau of the Fiscal Service, from https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance, retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence (https://fiscaldata.treasury.gov/api-documentation/#license-and-authorization): "The data is offered free, without restriction, and available to copy, adapt, redistribute, or otherwise use for non-commercial or commercial purposes."

Changes made: the account's line has had three names (Federal Reserve Account until 30 September 2021, Treasury General Account until 15 April 2022, then separate opening and closing lines); we joined them. From 18 April 2022 the source puts every figure in its "opening balance" column. Every day opens at the figure where the day before closed. Other accounts are added into one column. No figure altered.

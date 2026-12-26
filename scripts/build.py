#!/usr/bin/env python3
"""The US Treasury's cash balance, every working day since October 2005, from the Daily Treasury Statement.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, io, json, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance'
RAW = ROOT / 'archive' / 'operating_cash_balance.csv.gz'
day = datetime.date.fromisoformat
def get(q):
    req = urllib.request.Request(URL + '?' + q, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: return urllib.request.urlopen(req, timeout=120).read().decode('utf-8-sig')
        except OSError as e:
            if i == 4 or 400 <= getattr(e, 'code', 500) < 500: raise
            time.sleep(10 * (i + 1))
if '--offline' not in sys.argv:
    total = json.loads(get('page%5Bsize%5D=1'))['meta']['total-count']; text = ''
    for p in range(1, -(-total // 10000) + 1):
        head, body = get(f'sort=record_date,src_line_nbr&page%5Bsize%5D=10000&page%5Bnumber%5D={p}&format=csv').split('\n', 1)
        text = (text or head + '\n') + body.rstrip('\n') + '\n'
    n = sum(1 for _ in csv.reader(io.StringIO(text))) - 1; assert n == total, ('short download', n, total)
    RAW.write_bytes(gzip.compress(text.encode(), 9, mtime=0))
rows = list(csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode())))
num = lambda v: None if v in ('null', '') else int(v)
D = {}
for r in rows:
    a, d = r['account_type'], D.setdefault(r['record_date'], {'other': 0}); o, c = num(r['open_today_bal']), num(r['close_today_bal'])
    if a in ('Federal Reserve Account', 'Treasury General Account (TGA)'): put = {'open': o, 'close': c}
    # since 18 April 2022 every line's figure sits in the "opening balance" column
    elif a == 'Treasury General Account (TGA) Opening Balance': put = {'open': o}
    elif a == 'Treasury General Account (TGA) Closing Balance': put = {'close': o}
    elif a == 'Total TGA Deposits (Table II)': put = {'in': o}
    elif a == 'Total TGA Withdrawals (Table II) (-)': put = {'out': o}
    elif a.startswith(('Tax and Loan', 'Account Tax and Loan', 'Supplementary Financing', 'Financial Institution', 'Short-Term Cash', 'Account Short-Term Cash')): d['other'] += c; continue
    else: raise SystemExit('new kind of line: ' + a)
    assert None not in put.values() and not set(put) & set(d), (r['record_date'], a); d.update(put)
days = sorted(D); L = [D[d] for d in days]
assert len(days) >= 5331 and days[0] == '2005-10-03' and all(0 < x['close'] < 5e6 and x['open'] > 0 for x in L), len(days)
assert all((day(b) - day(a)).days <= 5 for a, b in zip(days, days[1:])), 'gap'
assert all(a['close'] == b['open'] for a, b in zip(L, L[1:])), 'a day does not open where the one before closed'
assert all(abs(x['open'] + x['in'] - x['out'] - x['close']) <= 2 for d, x in zip(days, L) if d >= '2022-04-18'), 'deposits and withdrawals do not add up'
f = ROOT / 'data' / 'daily.csv'
pub = list(csv.DictReader(open(f))) if f.exists() else []
old = {r['date']: r['closing_balance'] for r in pub}
assert all(int(r['other_accounts']) == D[r['date']]['other'] for r in pub if r['other_accounts'] and r['date'] in D), 'other accounts changed; that column ended in April 2022'
assert not set(old) - set(days) and sum(old[d] != str(D[d]['close']) for d in old) <= 5, 'published days gone or rewritten'
with open(f, 'w', newline='') as h:
    w = csv.writer(h, lineterminator='\n'); w.writerow(['date', 'closing_balance', 'opening_balance', 'deposits', 'withdrawals', 'other_accounts'])
    for d, x in zip(days, L): w.writerow([d, x['close'], x['open'], x.get('in', ''), x.get('out', ''), x['other'] if d < '2022-04-18' else ''])
print(len(days), days[0], days[-1], L[-1])

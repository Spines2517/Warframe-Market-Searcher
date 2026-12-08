#!/usr/bin/env python3
"""把「歷史」分頁的 CSV 轉成 history.js (周/日價差比較頁使用)。

用法一 (舊的試算表 CSV；加上 --snap 資料夾就會把快照接在後面，同一天以較晚的為準):
  python3 build_history.py --snap data/snapshots --days 45 --out history.js --sell0 ... (其餘同下)
用法二 (將來只用快照，不再需要任何 CSV):
  python3 build_history.py --snap data/snapshots --days 45 --out history.js

用法 (檔案路徑依實際匯出的 CSV 填寫，不需要的指標可省略):
  python3 build_history.py --days 45 --out history.js \
     --sell0 歷史賣單價格0等.csv --sellmax 歷史賣單價格滿等.csv \
     --buy0 歷史買單價格0等.csv  --buymax 歷史買單價格滿等.csv \
     --cnt-buy 歷史買單數量.csv --cnt-sell 歷史賣單數量.csv

CSV 格式假設: 第一欄是商品名，表頭列是各次抓取的時間戳(含 YYYY-MM-DD 或 YYYY/MM/DD)。
價格表中的 0 / 空白視為「沒有掛單」(NULL)；同一天有多欄時取最後一欄。
"""
import argparse, csv, glob, gzip, json, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument('--days', type=int, default=45, help='保留最近幾個日曆天')
ap.add_argument('--out', default='history.js')
for k in ('sell0', 'sellmax', 'buy0', 'buymax', 'cnt-buy', 'cnt-sell'):
    ap.add_argument('--' + k)
ap.add_argument('--snap', help='爬蟲快照資料夾 (data/snapshots)；比舊 CSV 更新的日期改用快照')
a = vars(ap.parse_args())
DATE = re.compile(r'(\d{4})[/-](\d{1,2})[/-](\d{1,2})')

# 舊名稱 -> 新名稱 (遊戲改名或試算表曾用暫時名稱時，讓舊資料接到現在的商品)
ALIAS = {}
_al = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'manual', 'name_aliases.csv')
if os.path.exists(_al):
    for _r in list(csv.reader(open(_al, encoding='utf-8-sig')))[1:]:
        if len(_r) >= 2 and _r[0].strip() and _r[1].strip(): ALIAS[_r[0].strip()] = _r[1].strip()

STAMP = {}
def read(path, price):
    rows = list(csv.reader((gzip.open(path, 'rt', encoding='utf-8-sig', newline='') if path.endswith('.gz') else open(path, encoding='utf-8-sig'))))
    # 找表頭列：日期最多的那一列(前 5 列內)
    hi = max(range(min(5, len(rows))), key=lambda i: sum(1 for c in rows[i] if DATE.search(c)))
    col_by_date = {}
    for j, c in enumerate(rows[hi]):
        m = DATE.search(c)
        if m and j > 0:
            _k = f'{int(m[1]):04d}-{int(m[2]):02d}-{int(m[3]):02d}'
            col_by_date[_k] = j   # 同日取最後一欄
            STAMP[_k] = c.strip()
    data, occ = {}, {}
    for r in rows[hi + 1:]:
        if not r or not r[0].strip(): continue
        n = ALIAS.get(r[0].strip(), r[0].strip()); occ[n] = occ.get(n, 0) + 1
        data[(n, occ[n])] = r
    def val(r, j):
        if j >= len(r): return None
        t = r[j].strip().replace(',', '')
        if t == '': return None
        try: x = float(t)
        except ValueError: return None
        if price and x == 0: return None
        return round(x, 2)
    return col_by_date, data, val

PRICE = {'sell0': a['sell0'], 'sellmax': a['sellmax'], 'buy0': a['buy0'], 'buymax': a['buymax']}
PRICE = {k: v for k, v in PRICE.items() if v}
if not PRICE and not a['snap']: sys.exit('至少需要一個價格 CSV 或 --snap 快照資料夾')
loaded = {k: read(v, True) for k, v in PRICE.items()}
cnt_loaded = {k: read(p, False) for k, p in (('buy', a['cnt_buy']), ('sell', a['cnt_sell'])) if p}
legacy = next(iter(loaded.values())) if loaded else None

# ---- 快照：每天取最後一份；name -> row ----
SNAP = {}                                   # 日期 -> (時間, {名稱: row})
if a['snap']:
    for f in sorted(glob.glob(os.path.join(a['snap'], '*.json.gz'))):
        d = json.load(gzip.open(f, 'rt', encoding='utf-8'))
        SNAP[d['time'][:10]] = (d['time'], {r[1]: r for r in d['rows']}, d.get('rows'))
SNAP_IDX = {'sell0': 5, 'sellmax': 6, 'buy0': 8, 'buymax': 9}
SNAP_CNT = {'buy': 7, 'sell': 4}

from datetime import date as _d
_all = sorted(set(legacy[0] if legacy else []) | set(SNAP))
_last = _d.fromisoformat(_all[-1])
dates = [x for x in _all if (_last - _d.fromisoformat(x)).days <= a['days']]   # 以日曆天數截取

def use_snap(day):
    """該日是否採用快照：有快照，且舊 CSV 沒有該日，或快照時間較晚。"""
    if day not in SNAP: return False
    if not legacy or day not in legacy[0]: return True
    return SNAP[day][0] > STAMP.get(day, '')

order = list(legacy[1].keys()) if legacy else []        # (名稱, 第幾個同名)
known = {k[0] for k in order}
for day in dates:                                       # 快照裡的新商品：補進清單，舊日期留空
    if use_snap(day):
        for r in SNAP[day][2]:
            if r[1] not in known: order.append((r[1], 1)); known.add(r[1])

def pick(day, key, getter_legacy, snap_i, price):
    if use_snap(day):
        r = SNAP[day][1].get(key[0]) if key[1] == 1 else None
        if r is None: return None if price else 0     # 當時沒有任何掛單：價格 None、數量 0
        v = r[snap_i]
        return None if (price and not v) else v
    return getter_legacy(day, key)

out = {'last': (SNAP[dates[-1]][0] if use_snap(dates[-1]) else STAMP.get(dates[-1], dates[-1])), 'dates': dates,
       'items': [k[0] for k in order], 'm': {}, 'cnt': {}}
def mk(src, snap_i, price):
    cols, data, val = src if src else ({}, {}, None)
    leg = lambda day, key: (val(data[key], cols[day]) if (key in data and day in cols) else None)
    return [[pick(d, key, leg, snap_i, price) for d in dates] for key in order]
for k in SNAP_IDX:
    if k in loaded or SNAP: out['m'][k] = mk(loaded.get(k), SNAP_IDX[k], True)
for k in SNAP_CNT:
    if k in cnt_loaded or SNAP: out['cnt'][k] = mk(cnt_loaded.get(k), SNAP_CNT[k], False)
with open(a['out'], 'w', encoding='utf-8') as f:
    f.write('window.WFM_HISTORY=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';')
print('items', len(order), 'dates', dates[0], '~', dates[-1], 'metrics', list(out['m']), 'cnt', list(out['cnt']), 'snapshot days', len(SNAP))

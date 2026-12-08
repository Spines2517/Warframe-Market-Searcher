#!/usr/bin/env python3
"""由 爬蟲快照 + 手動維護表 (manual/) 產生網站用的 site/data.js 與 site/history.js。
用法 (在 repo 根目錄): python3 scripts/build_site.py
不再需要 Google 試算表。"""
import csv, glob, gzip, json, os, re, subprocess, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from opencc import OpenCC
from wfm_core import Store, read_legacy, read_snapshots
import pages as P

MANUAL = os.path.join(ROOT, 'manual'); SNAP = os.path.join(ROOT, 'data', 'snapshots')
LEGACY = os.path.join(ROOT, 'legacy'); OUTD = os.path.join(ROOT, 'site')
DAILY_BUG = '--compat-daily' in sys.argv      # 還原試算表舊行為(日=週中位數)，僅供比對
EV_BUG = '--compat-ev' in sys.argv

# ---- 歷史資料 ----
KIND_FILES = {'sell_n': 'sell_n', 'sell0': 'sell0', 'sellmax': 'sellmax', 'buy_n': 'buy_n', 'buy0': 'buy0', 'buymax': 'buymax'}
legacy = {}
for k in KIND_FILES:
    f = os.path.join(LEGACY, k + '.csv.gz')
    if os.path.exists(f):
        legacy[k] = f
alias = {}
_al = os.path.join(MANUAL, 'name_aliases.csv')
if os.path.exists(_al):
    for r in list(csv.reader(open(_al, encoding='utf-8-sig')))[1:]:
        if len(r) >= 2 and r[0].strip() and r[1].strip(): alias[r[0].strip()] = r[1].strip()
snaps = read_snapshots(SNAP)
if not snaps: sys.exit('找不到任何快照 (data/snapshots/*.json.gz)')
store = Store(read_legacy(legacy) if legacy else None, snaps, alias)
today = dt.date(*map(int, re.match(r'(\d{4})-(\d{2})-(\d{2})', snaps[-1]['time']).groups()))
cx = P.Ctx(store, MANUAL, today, daily_bug=DAILY_BUG, alias=alias)
latest = snaps[-1]

# ---- 各分頁 ----
rep, endo, plain, exch = P.page_rep(cx), P.page_endo(cx, latest['rows']), P.page_plain(cx), P.page_exchange(cx)
nw = P.page_pick(cx, '午夜電波', 'nw', '午夜電波', '電波幣')
baro = P.page_pick(cx, "Baro Ki'Teer", 'baro', "Baro Ki'Teer", '杜卡德金幣')
arc = P.page_arcane_like(cx, 'augment', 'arc', '賦能組合包', ev_bug=EV_BUG)
box = P.page_arcane_like(cx, 'vault', 'box', '儲藏箱', ev_bug=EV_BUG, exchange=False)
pg = {'rep': rep, 'endo': endo, 'plain': plain, 'exch': exch, 'arc': arc}
pages = [P.page_overview(pg), P.page_source(cx), rep, endo, plain, box, exch, arc, nw, baro]

# ---- 語言 (繁/簡/英) ----
def load_csv(p): return list(csv.reader(open(p, encoding='utf-8-sig')))
LT = {}
for row in load_csv(os.path.join(MANUAL, 'lang_table.csv'))[1:]:
    t_, s_, e_ = (row + ['', '', ''])[:3]
    t_, s_, e_ = t_.strip(), s_.strip(), e_.strip()
    if t_: LT.setdefault(t_, (s_ or t_, e_ or t_))
for row in load_csv(os.path.join(MANUAL, 'src_names.csv'))[1:]:
    if row and row[0].strip() and row[0].strip() not in LT:
        LT[row[0].strip()] = ((row + ['', ''])[1].strip() or row[0].strip(), (row + ['', '', ''])[2].strip() or row[0].strip())
# ---- 由快照自動補語言對照表：新商品不用再手動更新 (lang_table.csv 手動填的值優先) ----
t2s_cc = OpenCC('t2s')
n_new = n_fix = 0
for sn in snaps[-3:]:
    for r in sn['rows']:
        zh, en = (r[1] or '').strip(), (r[2] or '').strip()
        zhs = (r[10] if len(r) > 10 else '') or ''
        zhs = zhs.strip()
        if not zh: continue
        if zh not in LT:
            LT[zh] = (zhs or t2s_cc.convert(zh), en or zh); n_new += 1
        else:
            s0, e0 = LT[zh]
            s1 = zhs if (zhs and s0 == zh and zhs != zh) else s0
            e1 = en if (en and e0 == zh and en != zh) else e0
            if (s1, e1) != (s0, e0): LT[zh] = (s1, e1); n_fix += 1
n_zhs = sum(1 for r in snaps[-1]['rows'] if len(r) > 10 and r[10])
print(f'語言對照表：手動 {len(LT) - n_new} 筆 + 快照自動補 {n_new} 筆 (補空欄 {n_fix})｜最新快照含 API 簡體名稱 {n_zhs}/{len(snaps[-1]["rows"])} 筆')
LS = {t: v[0] for t, v in LT.items()}; LE = {t: v[1] for t, v in LT.items()}
SE = {}
for t, (s_, e_) in LT.items(): SE.setdefault(s_, e_)
chars = set()
def walk(o):
    if isinstance(o, str): chars.update(o)
    elif isinstance(o, list): [walk(x) for x in o]
    elif isinstance(o, dict): [walk(v) for v in o.values()]
walk(pages)
t2s_chars = {}
for ch in chars:
    if ord(ch) < 0x2E80: continue
    s = t2s_cc.convert(ch)
    if s != ch: t2s_chars[ch] = s
data = {'pages': pages, 't2s_terms': {t: s for t, s in LS.items() if t != s}, 't2s_chars': t2s_chars,
        'e_terms': {t: e for t, e in LE.items() if t != e}, 'se_terms': {s_: e for s_, e in SE.items() if s_ != e}}
os.makedirs(OUTD, exist_ok=True)
with open(os.path.join(OUTD, 'data.js'), 'w', encoding='utf-8') as f:
    f.write('window.WFM_DATA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';')
print('data.js', os.path.getsize(os.path.join(OUTD, 'data.js')) // 1024, 'KB', '| 快照', len(snaps), '| 最新', latest['time'])

# ---- 待處理清單 ----
api_names = {r[1] for r in latest['rows']}
todo = []
unclass = sorted(n for n in api_names if n not in cx.sources or not any(cx.sources[n]))
if unclass: todo.append('【尚未分類入手方式的新商品】 請加到 manual/source_class.csv\n' + '\n'.join('  ' + n for n in unclass))
missing = {}
def chk(label, names):
    bad = sorted({n for n in names if n and n not in api_names and n not in alias.values() and n not in store.val['sell0']})
    if bad: missing[label] = bad
chk('reputation.csv', [cx.n(r[0]) for r in P.readcsv(os.path.join(MANUAL, 'reputation.csv')) if r[1].strip()])
for fn in ('plains', 'exchange', 'augment', 'vault', 'nightwave_baro'):
    chk(fn + '.csv', [cx.n(r[1]) for r in P.readcsv(os.path.join(MANUAL, fn + '.csv'))])
for k, v in missing.items():
    todo.append(f'【{k} 裡找不到的商品名 (改名或已下架?)】\n' + '\n'.join('  ' + n for n in v))
with open(os.path.join(OUTD, '待處理清單.txt'), 'w', encoding='utf-8') as f:
    f.write(('\n\n'.join(todo) if todo else '沒有待處理項目') + '\n')
print('待處理清單:', '無' if not todo else f'{len(unclass)} 個未分類, ' + ', '.join(f'{k} {len(v)}' for k, v in missing.items()))

# ---- history.js ----
cmd = [sys.executable, '-I', os.path.join(HERE, 'build_history.py'), '--snap', SNAP, '--days', '45', '--out', os.path.join(OUTD, 'history.js')]
for opt, k in (('--sell0', 'sell0'), ('--sellmax', 'sellmax'), ('--buy0', 'buy0'), ('--buymax', 'buymax'), ('--cnt-buy', 'buy_n'), ('--cnt-sell', 'sell_n')):
    if k in legacy: cmd += [opt, legacy[k]]
subprocess.run(cmd, check=True)

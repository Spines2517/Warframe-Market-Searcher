"""大更新後使用：列出市場網站上有、但 manual/source_class.csv 還沒分類的商品，以及公告名單裡找不到的名稱。
用法：
  python scripts/check_new_items.py                 # 需要能連 api.warframe.market
  python scripts/check_new_items.py 公告名單.txt     # 另外檢查名單 (一行一個英文名)
"""
import csv, json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get(lang):
    req = urllib.request.Request('https://api.warframe.market/v2/items', headers={'Language': lang, 'User-Agent': 'WFM-Searcher-check/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)'})
    return json.load(urllib.request.urlopen(req, timeout=60))['data']

en, zh = get('en'), get('zh-hant')
zmap = {x['slug']: (x['i18n'].get('zh-hant') or {}).get('name') for x in zh}
have = {r[0] for r in csv.reader(open(os.path.join(ROOT, 'manual', 'source_class.csv'), encoding='utf-8-sig'))}
al = {r[0]: r[1] for r in list(csv.reader(open(os.path.join(ROOT, 'manual', 'name_aliases.csv'), encoding='utf-8-sig')))[1:] if len(r) > 1}
have |= {al[n] for n in al if n in have}  # 舊名稱已分類時，視為新名稱已分類
miss = [(x['slug'], zmap.get(x['slug']), x['i18n']['en']['name'], '/'.join(x.get('tags', []))) for x in en if zmap.get(x['slug']) not in have]
print(f'API 商品 {len(en)} 個，尚未分類 {len(miss)} 個')
for m in miss: print('  ', *m, sep=' | ')
if len(sys.argv) > 1:
    names = {x['i18n']['en']['name'].lower() for x in en}
    bad = [l.strip() for l in open(sys.argv[1], encoding='utf-8') if l.strip() and l.strip().lower() not in names]
    print('名單中市場網站找不到的：', bad or '無')

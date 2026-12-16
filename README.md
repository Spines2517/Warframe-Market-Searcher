# Warframe-Platinum-Order-Analysis


<p align="center"><b>Warframe 白金掛單分析 · Warframe Platinum Order Analysis</b></p>

<p align="center"><a href="#繁體中文">繁體中文</a> · <a href="#english">English</a> · <a href="#简体中文">简体中文</a></p>

## 繁體中文

給繁體中文玩家使用的 Warframe 交易行情分析工具。程式會定期抓取 [warframe.market](https://warframe.market) 上所有可交易商品的買賣掛單，存成快照，再整理成一個可以直接在瀏覽器查看的網站，幫你判斷「這週什麼最值得刷、什麼最好賣」。

**線上網站：https://spines2517.github.io/Warframe-Market-Searcher/**
（每 12 小時自動更新一次：台灣時間早上 8 點、晚上 8 點）

> 作者：Howard Lin ／ 小刺 Spines

---

### 免責聲明

- 本專案為玩家自製的**非官方**工具，與 Digital Extremes Ltd.（DE）及 warframe.market **沒有任何隸屬、授權或背書關係**。
- Warframe 及相關名稱、圖像為 Digital Extremes Ltd. 的商標或財產。本專案不使用 DE 或 Warframe 的標誌、圖像與遊戲音樂。
- 價格資料取自 warframe.market 的公開 API，是**掛單快照**，僅供參考：不保證即時、完整或正確，也**不構成任何交易或投資建議**。實際行情請以遊戲內與 warframe.market 為準。
- 本專案遵守 warframe.market 的 API 使用規則：抓取頻率低於官方上限（約每秒 3 次以內），並使用可辨識的 User-Agent。網站只展示已抓好的快照，訪客的瀏覽器不會直接向 warframe.market 發出請求。
- 本專案以 [MIT 授權](LICENSE) 釋出，使用風險由使用者自行承擔。

---

### 怎麼使用網站

#### 開啟方式

| 方式 | 說明 |
|---|---|
| **直接點網址（推薦）** | 打開上方的線上網站網址即可，每天兩次自動更新，不需要下載或安裝任何東西。 |
| 下載 Actions 產物 | 到 GitHub 的 **Actions** 分頁，點最新一次成功的 **Run WFM_Script**，在最下面的 **Artifacts** 下載 `wfm-site` 解壓縮後打開 `index.html`（`data.js`、`history.js` 要放在同一個資料夾）。保留 14 天。 |
| 在自己的電腦建置 | `git pull` 取得最新快照後執行 `python scripts/build_site.py`，再開啟 `site/index.html`。詳見 [docs/usage.md](docs/usage.md)。 |

建議使用電腦版瀏覽器（Edge／Chrome）。畫面以 1920×1080 為基準，會依視窗大小等比縮放。

#### 基本操作

| 功能 | 怎麼用 |
|---|---|
| **換頁** | 滑鼠移到畫面**最左邊**，選單會浮出來，點頁名切換。平時選單是隱形的。 |
| **下一頁／上一頁** | 滑鼠移到畫面**正下方中間**會浮出向下的箭頭，點一下到下一頁（略過已隱藏的頁面）；移到**正上方中間**則是向上的箭頭，回上一頁。 |
| **搜尋** | 上方搜尋框，可以輸入繁體、簡體或英文商品名。 |
| **最少買單／最少賣單** | 只顯示買單數、賣單數達到門檻的商品，用來濾掉沒人買、賣不掉的東西。 |
| **週／日** | 切換顯示「上週中位數」和「最新一天」的價格。週價較穩，日價反應短期行情。有分頁的頁面（集團聲望、豆卡、兌換）會依此顯示對應的週／日分頁，預設只顯示週；兩個都按亮就全部顯示。 |
| **排序** | 點欄位標題排序，再點一次反向。 |
| **語言** | 右上角 **繁／简／EN** 切換。 |
| **字體大小** | 右上角 **A−／A+**，80% 到 140%。 |
| **滾動** | **▶ 滾動** 會讓表格自動往下捲，旁邊可切換速度，適合錄影。 |
| **隱藏商品列** | 滑鼠移到表格某一列最左邊，會出現「×」，點了就隱藏該列。 |
| **隱藏項目面板** | 滑鼠移到畫面**最右邊**，面板滑出，列出所有隱藏的項目，可逐筆還原，下方有封面背光調整、滑鼠圖示選擇與備份匯出／匯入。 |
| **0等／滿等** | 商品尚未升級（0 等）與升到最高等（滿等）的兩種價格。電波幣、Baro 的商品沒有等級，0 等／滿等只代表買來後有沒有升級。 |

#### 頁面順序、小頁面與模式

- **調整頁面順序**：在左邊選單裡直接**拖曳**頁名即可，順序會記在你的瀏覽器裡。
- **隱藏頁面**：選單項目右邊的「×」。最下方的「顯示全部頁面」可以一次復原。
- **小頁面**：頁面上方的分頁（例如集團聲望的各個排行）、概覽的各個區塊、交易機會榜的分頁、價差比較的漲幅／跌幅榜，都可以**拖曳換位置**，滑鼠移上去會出現「×」可以隱藏。挑選頁（本週重點、午夜電波、虛空商人）上方的按鈕也可以隱藏。隱藏後選單最下方會出現「顯示此頁全部小頁面」。
- **全部還原預設**：選單最下方的「↺ 全部頁面與小頁面還原預設」，一次把頁面順序、隱藏的頁面與小頁面都還原（不會動你的隱藏列、勾選清單與語言設定）。
- **檢視模式／影片模式**：選單最下方切換。影片模式會隱藏搜尋、最少買賣單、語言、字體、隱藏項目等操作元件，以及所有「×」和右側面板，畫面更乾淨，適合錄影。

- **滑鼠圖示**：右側面板可選 6 款網站風格的滑鼠，只在網頁內取代原生滑鼠，背光跟「滑鼠」滑桿連動。錄影軟體若有開「擷取游標」請關掉，以免出現兩個滑鼠。

> 以上設定都存在**你自己的瀏覽器**，不同電腦或清除瀏覽器資料後會回到預設。

---

### 各頁面說明

每個頁面上方都有一行簡短的「怎麼看這張表」提示。以下是各頁的用途：

| 頁面 | 用途與看法 |
|---|---|
| **封面** | 顯示本週日期範圍（可改起始日），以及免責聲明與署名。 |
| **本週重點** | 列出**全部商品**，用「挑選模式」勾選這週想講／想追蹤的商品，再切到「本週清單」只看你挑的，並依你勾選的順序排列。可用「貼上名單」一次貼上一長串商品名（見下）。勾選會保存在瀏覽器。 |
| **新商品** | 第一筆資料距今**不超過一週**的商品（剛上架或剛有人掛單），價格通常還不穩定。 |
| **概覽** | 把聲望、平原資源、豆卡、兌換、虛空塵等最重要的排行並排放在一頁，一頁看完。 |
| **入手方式** | 先看每種入手方式有多少商品，再查單一商品怎麼取得，對照買賣單數與價差判斷好不好賣。 |
| **集團聲望** | 各集團聲望商品。「每白金/聲望」＝換到 1 白金要花多少聲望，**越小越划算**。有 0 等／滿等排行與各入手方式最佳項。 |
| **豆卡** | MOD／賦能與核心（endo）的換算。「每白金換豆子」給**買家**看（每花 1 白金可換到多少豆子，對應最高買價）；「每白金投入豆子」給**賣家**看（賺 1 白金需先投入多少豆子升級，對應最低賣價）。分每日／每週、僅十等等多種表，另有核心換算表。 |
| **平原資源** | 各平原（地球、金星、火衛二）的挖礦與捕魚、渡域捕魚，以及保育活動等資源行情。價格高且買單多的，才賣得掉。 |
| **儲藏箱** | 各儲藏箱的抽取機率、買賣價與期望值。期望值＝開一次平均能賣到的白金。 |
| **兌換** | 各種兌換商品的「價格/兌換」與「價格/每小時」排行，越高越賺；有週與日兩種基準。 |
| **虛空塵** | 賦能組合包（Vosfor Packs）的期望值與每兌換數的白金價值。 |
| **午夜電波** | 電波幣商品。可用挑選模式算出「這一期要換的東西」的預估總花費，欄位含「白金/每電波幣」。 |
| **虛空商人** | Baro Ki'Teer 的商品，欄位含「白金/每杜卡德金幣」，可勾選並預估總花費。 |
| **週/日價差比較** | 比較今天與 N 天前（或前 N 天中位數）的價格，找漲跌特別大的商品，並附走勢小圖。 |
| **交易機會榜** | 進階：升級利潤榜、供需失衡榜、轉手利潤榜、價格區間位置、穩定度榜。這些是給老手看的參考，**下單前請再核對買賣單數**。 |

#### 「貼上名單」怎麼用

在本週重點、午夜電波、虛空商人點「貼上名單」，把商品名貼進去：

- 分隔方式：**換行、逗號、句號、頓號、分號**都可以，中英文符號皆可。
- 商品名要和網站上的名稱一致，繁體、簡體、英文名都認得。
- 按「套用並顯示清單」就會把名單裡的商品全部勾選，找不到的名稱會列出讓你檢查。
- 每行一個名稱最保險（有些名稱可能含句號）。

---

### 專案如何運作

```
GitHub Actions（每 12 小時自動執行）
 ├─ WFM_Searcher.py        抓 warframe.market 所有可交易商品的掛單，存成 data/snapshots/*.json.gz
 ├─ scripts/build_site.py  快照 + manual/ 的手動表 → site/data.js、site/history.js
 ├─ 發布到 GitHub Pages     線上網站自動更新
 └─ 把新快照提交回倉庫
```

- 資料夾：`data/snapshots/` 是原始快照；`legacy/` 是 2026-12-07 以前從試算表匯出的歷史價格；`manual/` 是需要人工維護的對照表（商品入手方式、聲望、豆卡換算、兌換、語言對照等，皆為 CSV，可直接在 GitHub 網頁上編輯）；`scripts/` 是建置與檢查腳本。
- 商品名稱、入手方式名稱一律依 `manual/lang_table.csv` 與 `manual/src_names.csv`，建置時不自動翻譯。表上沒有的新商品會列在 `待處理清單.txt`。
- 手動維護表的格式、遊戲大更新後的固定流程、在自己電腦上建置，請看 **[docs/usage.md](docs/usage.md)**。

### 開發進度

- [x] 自 WFM 匯入 API 並解析、篩選所有可交易商品。
- [x] 買家最高出價、賣家最低出價，MOD 與賦能的 0 級／滿級價格。
- [x] 每次抓取都留下快照，追蹤價格浮動與歷史。
- [x] 不依賴 Google 試算表，直接產生網站（2026/12）。
- [x] 網站：多頁面行情分析、繁／簡／英切換、可自訂頁面順序與隱藏、影片模式。
- [x] 透過 GitHub Pages 提供公開網址。
- [ ] 持續補齊新商品的入手方式與語言對照。
- [ ] 依使用者回饋改進頁面與計算方式。

早期版本曾以 Google 試算表呈現資料，範例試算表仍保留在這裡（由作者手動更新，不定期）：
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### 回饋與聯絡

發現價格或分類有誤、想要新功能，歡迎到本倉庫的 **Issues** 回報（有現成的範本可以選）。安全性問題請見 [SECURITY.md](SECURITY.md)，請私下回報。

### 授權

[MIT License](LICENSE) © 2026 小刺 Spines（Howard Lin）

---

## English

A Warframe trading-price analysis tool, built for Traditional Chinese players (the site also switches to Simplified Chinese and English). It regularly fetches all tradable items' buy and sell orders from [warframe.market](https://warframe.market), stores them as snapshots, and turns them into a website you can open in your browser, to help you decide "what is worth farming this week and what sells best".

**Live site: https://spines2517.github.io/Warframe-Market-Searcher/**
(Updated automatically every 12 hours: 8 AM and 8 PM Taiwan time)

> Author: Howard Lin / 小刺 Spines

---

### Disclaimer

- This is an **unofficial**, fan-made tool. It has **no affiliation, license or endorsement** from Digital Extremes Ltd. (DE) or warframe.market.
- Warframe and related names and images are trademarks or property of Digital Extremes Ltd. This project does not use DE or Warframe logos, images or game music.
- Price data comes from warframe.market's public API and is an **order snapshot**, for reference only: it is not guaranteed to be real-time, complete or correct, and is **not trading or investment advice**. Always check the game and warframe.market for actual prices.
- This project follows warframe.market's API rules: it fetches well below the official limit (about 3 requests per second or less) and uses an identifiable User-Agent. The site only shows pre-fetched snapshots; visitors' browsers never send requests to warframe.market.
- Released under the [MIT License](LICENSE). Use at your own risk.

---

### How to use the site

#### Ways to open it

| Method | Description |
|---|---|
| **Click the URL (recommended)** | Open the live site above. It updates twice a day and needs no download or install. |
| Download the Actions artifact | In the GitHub **Actions** tab, open the latest successful **Run WFM_Script**, download `wfm-site` from **Artifacts** at the bottom, unzip it and open `index.html` (keep `data.js` and `history.js` in the same folder). Kept for 14 days. |
| Build on your own computer | `git pull` for the latest snapshots, run `python scripts/build_site.py`, then open `site/index.html`. See [docs/usage.md](docs/usage.md). |

A desktop browser (Edge / Chrome) is recommended. The layout is designed for 1920×1080 and scales proportionally to the window.

#### Basic controls

| Feature | How to use |
|---|---|
| **Change page** | Move the mouse to the **far left** of the screen and the menu slides out; click a page name. The menu is invisible otherwise. |
| **Next / previous page** | Move the mouse to the **bottom centre** for a down arrow (next page, skipping hidden pages), or the **top centre** for an up arrow (previous page). |
| **Search** | The search box at the top accepts Traditional, Simplified or English item names. |
| **Min buy / min sell orders** | Show only items with at least this many buy / sell orders, to filter out things nobody buys or sells. |
| **Week / Day** | Switch between the "last week's median" and "latest day" prices. Weekly prices are steadier; daily prices follow short-term moves. On pages with tabs (Standing, Mod/Endo, Exchange) the matching week / day tabs are shown; by default only week is shown, and lighting both shows all. |
| **Sort** | Click a column header to sort; click again to reverse. |
| **Language** | **繁 / 简 / EN** at the top right. |
| **Font size** | **A− / A+** at the top right, 80% to 140%. |
| **Scroll** | **▶ Auto-scroll** scrolls the table by itself; pick the speed next to it. Handy for recording. |
| **Hide a row** | Move the mouse to the far left of a table row and click the "×" that appears. |
| **Hidden-items panel** | Move the mouse to the **far right** of the screen. The panel slides out, lists all hidden items (restore them one by one), and holds the cover glow sliders, the mouse-cursor picker, and backup export / import. |
| **Rank 0 / Max rank** | Prices for items not yet upgraded (rank 0) and fully upgraded (max rank). Nightwave and Baro items have no rank; there it only means whether the item was upgraded after purchase. |

#### Page order, sub-pages and modes

- **Reorder pages**: **drag** page names in the left menu. The order is saved in your browser.
- **Hide a page**: the "×" on the right of a menu entry. "Show all pages" at the bottom restores them at once.
- **Sub-pages**: the tabs at the top of a page (e.g. each Standing ranking), the blocks on Overview, the tabs on Trade Opportunities, and the gainers / losers on the price-change page can all be **dragged to reorder**, and show an "×" on hover to hide them. The buttons at the top of pick pages (This Week, Nightwave, Baro) can be hidden too. Once something is hidden, "Show all sub-pages of this page" appears at the bottom of the menu.
- **Reset everything**: "↺ Reset all pages and sub-pages" at the bottom of the menu restores page order and all hidden pages and sub-pages (your hidden rows, checklists and language are untouched).
- **View mode / Video mode**: toggle at the bottom of the menu. Video mode hides search, min orders, language, font, hidden items, every "×" and the right panel, for a cleaner picture when recording.
- **Mouse cursor**: pick one of six site-styled cursors in the right panel. It replaces your native cursor on the page only, and its glow follows the "Cursor" slider. If your recording software captures the cursor, turn that off to avoid two cursors.

> All of these settings live in **your own browser**; they return to default on another computer or after clearing browser data.

---

### Page guide

Each page has a short "how to read this table" hint at the top. What each page is for:

| Page | Purpose and how to read it |
|---|---|
| **Cover** | Shows this week's date range (the start date is editable), the disclaimer and credit. |
| **This Week** | Lists **all items**. Use "Pick Items" to tick what you want to talk about or track this week, then switch to "This Week" to see only your picks in the order you ticked them. "Paste List" lets you paste a long list of names at once (see below). Ticks are saved in the browser. |
| **New Items** | Items whose first data point is **no more than a week old** (just listed or just got orders); prices are usually unsettled. |
| **Overview** | The most important rankings (standing, plains resources, mod / endo, exchange, void dust…) side by side on one page. |
| **Source** | First see how many items each source has, then look up how a single item is obtained, and compare buy / sell orders and spread to judge how well it sells. |
| **Syndicate Standing** | Standing items for each syndicate. "Standing per Plat" = standing spent to get 1 platinum, **smaller is better**. Has rank 0 / max rank rankings and the best item per source. |
| **Mod / Endo** | Mods / Arcanes converted to endo. "Endo per plat" is for **buyers** (endo gained per 1 plat spent, matching the highest buy price); "endo invested per plat" is for **sellers** (endo to invest in upgrading to earn 1 plat, matching the lowest sell price). Daily / weekly, max-rank-only and other tables, plus an endo conversion table. |
| **Plains resources** | Mining and fishing on the plains (Earth, Venus, Deimos), Orb Vallis fishing, conservation and other resource prices. Only high-priced items with many buy orders actually sell. |
| **Storage** | Drop chances, buy / sell prices and expected value for each storage container. Expected value = average platinum you can sell per opening. |
| **Exchange** | "Price per exchange" and "price per hour" rankings for exchange items; higher earns more. Weekly and daily baselines. |
| **Void dust** | Expected value of Vosfor packs and platinum value per exchange. |
| **Nightwave** | Nightwave credits items. Use Pick mode to estimate the total cost of "what to buy this season"; columns include "plat per credit". |
| **Void Trader** | Baro Ki'Teer's items; columns include "plat per ducat". Tick items to estimate total cost. |
| **Weekly / daily price change** | Compares today with N days ago (or the median of the previous N days) to find big movers, with small trend charts. |
| **Trade Opportunities** | Advanced: upgrade-profit, supply-demand imbalance, flip-profit, price-range position and stability rankings. For experienced traders as a reference; **re-check buy / sell orders before you trade**. |

#### How to use "Paste List"

On This Week, Nightwave or Void Trader, click "Paste List" and paste item names:

- Separators: **new lines, commas, periods, enumeration commas, semicolons**, in Chinese or English punctuation.
- Names must match the site's names; Traditional, Simplified and English names are all recognised.
- Click "Apply and show list" to tick every item in the list; names that can't be found are listed for you to check.
- One name per line is safest (some names may contain a period).

---

### How the project works

```
GitHub Actions (runs automatically every 12 hours)
 ├─ WFM_Searcher.py        fetch orders for all tradable items on warframe.market, save as data/snapshots/*.json.gz
 ├─ scripts/build_site.py  snapshots + hand-kept tables in manual/ → site/data.js, site/history.js
 ├─ Deploy to GitHub Pages the live site updates automatically
 └─ Commit the new snapshot back to the repository
```

- Folders: `data/snapshots/` holds the raw snapshots; `legacy/` holds historical prices exported from the spreadsheet before 2026-12-07; `manual/` holds hand-maintained lookup tables (item sources, standing, endo conversion, exchange, language table, all CSV and editable right on GitHub); `scripts/` holds build and check scripts.
- Item names and source names always follow `manual/lang_table.csv` and `manual/src_names.csv`; nothing is auto-translated at build time. New items missing from the tables are listed in `待處理清單.txt`.
- For the format of the hand-kept tables, the routine after big game updates and building on your own computer, see **[docs/usage.md](docs/usage.md)**.

### Progress

- [x] Import the API from WFM, parse and filter all tradable items.
- [x] Highest buyer bids and lowest seller asks, rank 0 / max rank prices for mods and arcanes.
- [x] Keep a snapshot every run to track price movement and history.
- [x] Generate the website directly, with no Google Sheets dependency (2026/12).
- [x] Website: multi-page market analysis, Traditional / Simplified / English switching, custom page order and hiding, video mode.
- [x] Public URL through GitHub Pages.
- [ ] Keep filling in sources and language entries for new items.
- [ ] Improve pages and calculations based on feedback.

An early version presented the data in a Google Sheet; the sample sheet is still here (updated by hand by the author, irregularly):
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### Feedback and contact

If you find a wrong price or category, or want a new feature, please report it in this repository's **Issues** (ready-made templates are available). For security problems see [SECURITY.md](SECURITY.md) and report privately.

### License

[MIT License](LICENSE) © 2026 小刺 Spines (Howard Lin)

---

## 简体中文

给中文玩家使用的 Warframe 交易行情分析工具。程序会定期抓取 [warframe.market](https://warframe.market) 上所有可交易商品的买卖挂单，存成快照，再整理成一个可以直接在浏览器查看的网站，帮你判断「这周什么最值得刷、什么最好卖」。

**线上网站：https://spines2517.github.io/Warframe-Market-Searcher/**
（每 12 小时自动更新一次：台湾时间早上 8 点、晚上 8 点）

> 作者：Howard Lin ／ 小刺 Spines

---

### 免责声明

- 本专案为玩家自制的**非官方**工具，与 Digital Extremes Ltd.（DE）及 warframe.market **没有任何隶属、授权或背书关系**。
- Warframe 及相关名称、图像为 Digital Extremes Ltd. 的商标或财产。本专案不使用 DE 或 Warframe 的标志、图像与游戏音乐。
- 价格资料取自 warframe.market 的公开 API，是**挂单快照**，仅供参考：不保证即时、完整或正确，也**不构成任何交易或投资建议**。实际行情请以游戏内与 warframe.market 为准。
- 本专案遵守 warframe.market 的 API 使用规则：抓取频率低于官方上限（约每秒 3 次以内），并使用可辨识的 User-Agent。网站只展示已抓好的快照，访客的浏览器不会直接向 warframe.market 发出请求。
- 本专案以 [MIT 授权](LICENSE) 释出，使用风险由使用者自行承担。

---

### 怎么使用网站

#### 开启方式

| 方式 | 说明 |
|---|---|
| **直接点网址（推荐）** | 打开上方的线上网站网址即可，每天两次自动更新，不需要下载或安装任何东西。 |
| 下载 Actions 产物 | 到 GitHub 的 **Actions** 分页，点最新一次成功的 **Run WFM_Script**，在最下面的 **Artifacts** 下载 `wfm-site` 解压缩后打开 `index.html`（`data.js`、`history.js` 要放在同一个资料夹）。保留 14 天。 |
| 在自己的电脑建置 | `git pull` 取得最新快照后执行 `python scripts/build_site.py`，再开启 `site/index.html`。详见 [docs/usage.md](docs/usage.md)。 |

建议使用电脑版浏览器（Edge／Chrome）。画面以 1920×1080 为基准，会依视窗大小等比缩放。

#### 基本操作

| 功能 | 怎么用 |
|---|---|
| **换页** | 滑鼠移到画面**最左边**，选单会浮出来，点页名切换。平时选单是隐形的。 |
| **下一页／上一页** | 滑鼠移到画面**正下方中间**会浮出向下的箭头，点一下到下一页（略过已隐藏的页面）；移到**正上方中间**则是向上的箭头，回上一页。 |
| **搜寻** | 上方搜寻框，可以输入繁体、简体或英文商品名。 |
| **最少买单／最少卖单** | 只显示买单数、卖单数达到门槛的商品，用来滤掉没人买、卖不掉的东西。 |
| **周／日** | 切换显示「上周中位数」和「最新一天」的价格。周价较稳，日价反应短期行情。有分页的页面（集团声望、豆卡、兑换）会依此显示对应的周／日分页，预设只显示周；两个都按亮就全部显示。 |
| **排序** | 点栏位标题排序，再点一次反向。 |
| **语言** | 右上角 **繁／简／EN** 切换。 |
| **字体大小** | 右上角 **A−／A+**，80% 到 140%。 |
| **滚动** | **▶ 滚动** 会让表格自动往下卷，旁边可切换速度，适合录影。 |
| **隐藏商品列** | 滑鼠移到表格某一列最左边，会出现「×」，点了就隐藏该列。 |
| **隐藏项目面板** | 滑鼠移到画面**最右边**，面板滑出，列出所有隐藏的项目，可逐笔还原，下方有封面背光调整、滑鼠图示选择与备份汇出／汇入。 |
| **0等／满等** | 商品尚未升级（0 等）与升到最高等（满等）的两种价格。电波币、Baro 的商品没有等级，0 等／满等只代表买来后有没有升级。 |

#### 页面顺序、小页面与模式

- **调整页面顺序**：在左边选单里直接**拖曳**页名即可，顺序会记在你的浏览器里。
- **隐藏页面**：选单项目右边的「×」。最下方的「显示全部页面」可以一次复原。
- **小页面**：页面上方的分页（例如集团声望的各个排行）、概览的各个区块、交易机会榜的分页、价差比较的涨幅／跌幅榜，都可以**拖曳换位置**，滑鼠移上去会出现「×」可以隐藏。挑选页（本周重点、午夜电波、虚空商人）上方的按钮也可以隐藏。隐藏后选单最下方会出现「显示此页全部小页面」。
- **全部还原预设**：选单最下方的「↺ 全部页面与小页面还原预设」，一次把页面顺序、隐藏的页面与小页面都还原（不会动你的隐藏列、勾选清单与语言设定）。
- **检视模式／影片模式**：选单最下方切换。影片模式会隐藏搜寻、最少买卖单、语言、字体、隐藏项目等操作元件，以及所有「×」和右侧面板，画面更干净，适合录影。

- **滑鼠图示**：右侧面板可选 6 款网站风格的滑鼠，只在网页内取代原生滑鼠，背光跟「滑鼠」滑杆连动。录影软体若有开「撷取游标」请关掉，以免出现两个滑鼠。

> 以上设定都存在**你自己的浏览器**，不同电脑或清除浏览器资料后会回到预设。

---

### 各页面说明

每个页面上方都有一行简短的「怎么看这张表」提示。以下是各页的用途：

| 页面 | 用途与看法 |
|---|---|
| **封面** | 显示本周日期范围（可改起始日），以及免责声明与署名。 |
| **本周重点** | 列出**全部商品**，用「挑选模式」勾选这周想讲／想追踪的商品，再切到「本周清单」只看你挑的，并依你勾选的顺序排列。可用「贴上名单」一次贴上一长串商品名（见下）。勾选会保存在浏览器。 |
| **新商品** | 第一笔资料距今**不超过一周**的商品（刚上架或刚有人挂单），价格通常还不稳定。 |
| **概览** | 把声望、平原资源、豆卡、兑换、虚空尘等最重要的排行并排放在一页，一页看完。 |
| **入手方式** | 先看每种入手方式有多少商品，再查单一商品怎么取得，对照买卖单数与价差判断好不好卖。 |
| **集团声望** | 各集团声望商品。「每白金/声望」＝换到 1 白金要花多少声望，**越小越划算**。有 0 等／满等排行与各入手方式最佳项。 |
| **豆卡** | MOD／赋能与核心（endo）的换算。「每白金换豆子」给**买家**看（每花 1 白金可换到多少豆子，对应最高买价）；「每白金投入豆子」给**卖家**看（赚 1 白金需先投入多少豆子升级，对应最低卖价）。分每日／每周、仅十等等多种表，另有核心换算表。 |
| **平原资源** | 各平原（地球、金星、火卫二）的挖矿与捕鱼、渡域捕鱼，以及保育活动等资源行情。价格高且买单多的，才卖得掉。 |
| **储藏箱** | 各储藏箱的抽取机率、买卖价与期望值。期望值＝开一次平均能卖到的白金。 |
| **兑换** | 各种兑换商品的「价格/兑换」与「价格/每小时」排行，越高越赚；有周与日两种基准。 |
| **虚空尘** | 赋能组合包（Vosfor Packs）的期望值与每兑换数的白金价值。 |
| **午夜电波** | 电波币商品。可用挑选模式算出「这一期要换的东西」的预估总花费，栏位含「白金/每电波币」。 |
| **虚空商人** | Baro Ki'Teer 的商品，栏位含「白金/每杜卡德金币」，可勾选并预估总花费。 |
| **周/日价差比较** | 比较今天与 N 天前（或前 N 天中位数）的价格，找涨跌特别大的商品，并附走势小图。 |
| **交易机会榜** | 进阶：升级利润榜、供需失衡榜、转手利润榜、价格区间位置、稳定度榜。这些是给老手看的参考，**下单前请再核对买卖单数**。 |

#### 「贴上名单」怎么用

在本周重点、午夜电波、虚空商人点「贴上名单」，把商品名贴进去：

- 分隔方式：**换行、逗号、句号、顿号、分号**都可以，中英文符号皆可。
- 商品名要和网站上的名称一致，繁体、简体、英文名都认得。
- 按「套用并显示清单」就会把名单里的商品全部勾选，找不到的名称会列出让你检查。
- 每行一个名称最保险（有些名称可能含句号）。

---

### 专案如何运作

```
GitHub Actions（每 12 小时自动执行）
 ├─ WFM_Searcher.py        抓 warframe.market 所有可交易商品的挂单，存成 data/snapshots/*.json.gz
 ├─ scripts/build_site.py  快照 + manual/ 的手动表 → site/data.js、site/history.js
 ├─ 发布到 GitHub Pages     线上网站自动更新
 └─ 把新快照提交回仓库
```

- 资料夹：`data/snapshots/` 是原始快照；`legacy/` 是 2026-12-07 以前从试算表汇出的历史价格；`manual/` 是需要人工维护的对照表（商品入手方式、声望、豆卡换算、兑换、语言对照等，皆为 CSV，可直接在 GitHub 网页上编辑）；`scripts/` 是建置与检查脚本。
- 商品名称、入手方式名称一律依 `manual/lang_table.csv` 与 `manual/src_names.csv`，建置时不自动翻译。表上没有的新商品会列在 `待处理清单.txt`。
- 手动维护表的格式、游戏大更新后的固定流程、在自己电脑上建置，请看 **[docs/usage.md](docs/usage.md)**。

### 开发进度

- [x] 自 WFM 汇入 API 并解析、筛选所有可交易商品。
- [x] 买家最高出价、卖家最低出价，MOD 与赋能的 0 级／满级价格。
- [x] 每次抓取都留下快照，追踪价格浮动与历史。
- [x] 不依赖 Google 试算表，直接产生网站（2026/12）。
- [x] 网站：多页面行情分析、繁／简／英切换、可自订页面顺序与隐藏、影片模式。
- [x] 透过 GitHub Pages 提供公开网址。
- [ ] 持续补齐新商品的入手方式与语言对照。
- [ ] 依使用者回馈改进页面与计算方式。

早期版本曾以 Google 试算表呈现资料，范例试算表仍保留在这里（由作者手动更新，不定期）：
https://docs.google.com/spreadsheets/d/1TZPekd6nKtRvn-XKJZZuaH5CjNNGzfw1nH9nnqYwtzo/edit?usp=sharing

### 回馈与联络

发现价格或分类有误、想要新功能，欢迎到本仓库的 **Issues** 回报（有现成的范本可以选）。安全性问题请见 [SECURITY.md](SECURITY.md)，请私下回报。

### 授权

[MIT License](LICENSE) © 2026 小刺 Spines（Howard Lin）

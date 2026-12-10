---
name: blendy-hero-skill
description: >-
  Builds a zero-framework, single-file full-viewport multi-flavour product
  slider hero webpage (HTML + CSS + Vanilla JS) paired with Google Flow Nano
  Banana 3 2x2 transparent cut-out sprite sheets. Use whenever the user asks
  to build or re-skin the Blendy smoothie flavour slider hero, generate custom
  2x2 transparent PNG product/ingredient sprite sheets in Google Flow, measure
  sprite crop coordinates, or teach AI-assisted zero-build frontend parallax
  landing pages.
license: MIT
metadata:
  author: nutcelvischen-jpg
  version: "1.0.0"
---

# Blendy Hero — 零框架全屏多口味輪播落地頁 × Nano Banana 3 圖集換膚 Skill

本 Skill 將「**精確畫素級前端互動網頁**」與「**Google Flow（Nano Banana 3）原生真透明 2×2 切圖圖集**」結合，實現 **0 框架、0 打包工具、單 HTML 檔案** 的 60fps 全屏視差產品展示頁。

---

## 核心教學理念：AI 素材圖集 × 精確程式碼控制

| 環節 | 負責工具 | 核心產出 |
| :--- | :--- | :--- |
| **素材層（0 積分）** | Google Flow (`Nano Banana 3`, `2K`, `1:1`) | 生成 1 張 `2048×2048` 透明 RGBA PNG「2×2 切圖圖集」（左上主產品、其餘 3 格為懸浮配料） |
| **座標測量層** | [`scripts/detect_sprite_boxes.py`](./scripts/detect_sprite_boxes.py) | 自動掃描 4 個象限的 Alpha 緊緻邊界，輸出標準 `[bx, by, bw, bh]` JSON 座標 |
| **前端互動層** | [`scripts/build_blendy.py`](./scripts/build_blendy.py) | 單檔案 HTML + CSS + 原生 JS（Base64 內嵌 WOFF2 字型、CSS 背景裁切、970ms 實測擦除轉場與視差） |

---

## 標準 4 步執行流程（SOP）

### 第 1 步：確認需求（直接復刻 Blendy 或自定義品牌換膚）
- **直接復刻 Blendy 原版：** 直接參考或構建 [`examples/blendy-hero/index.html`](./examples/blendy-hero/index.html)（含 Berry / Kiwi / Banana / Strawberry 四口味、精確尺寸、字型與 970ms 擦除曲線）。
- **自定義品牌/口味換膚（例如珍珠奶茶、抹茶拿鐵、精品咖啡）：** 按第 2 步用 Google Flow Nano Banana 3 生成新的 `2048×2048` 2×2 透明圖集。

### 第 2 步：在 Google Flow 用 Nano Banana 3 生成 2×2 透明去背圖集（0 積分）
1. 開啟 Google Flow，切換到 **`Image`** 模式、**`🍌 Nano Banana 3`**、解析度 **`2k`**、Thinking **`High`**、比例 **`1:1 Profile`**、數量 **`x1`**。
2. 遵循 [Nano Banana 3 2×2 圖集工作流](./references/nano-banana-3-sprite-workflow.md) 的標準 Prompt 結構，要求畫面按 **2×2 不可見網格** 排布（嚴禁畫出網格線，四周保留透明留白，下載原生 `.png`）。
3. 匯出所有生成圖後，確保四張圖均帶有真實 RGBA 透明通道（`alpha=0`）。

### 第 3 步：自動計算 `[bx, by, bw, bh]` 裁切座標並構建單檔案 HTML
1. 執行座標檢測指令碼，一次性取得 4 個元素的 `[bx, by, bw, bh]` 陣列：
   ```bash
   python scripts/detect_sprite_boxes.py path/to/your_sheet.png
   ```
2. 將輸出的 `js_items_array` 填入 `FLAVOURS` 配置（或更新 `build_blendy.py` 模板中的 `SHEETS`、`bg` 色號與 `items` 座標），執行構建：
   ```bash
   python scripts/build_blendy.py
   ```
3. **絕對不要手動把圖集切成 4 張小圖：** 所有瓶身與水果切片均透過 CSS `background-size` / `background-position` 公式 `s = W / bw` 原位裁切。完整測量數值與公式見 [架構與精確測量規範](./references/architecture-and-measurements.md)。

### 第 4 步：三視口瀏覽器驗收（桌面 + 豎屏手機 + 橫屏手機）
在本地靜態伺服器下用瀏覽器開啟頁面，按 [排錯與 12 項驗收清單](./references/troubleshooting-and-checklist.md) 逐項驗證：
1. **桌面 `1440×900`：** 驗證 4 個口味文字大小與字距（短詞 `445px`、長詞自動縮小並收緊字距至 `-0.035em` 不溢位）、Logo `51px`（Baloo 2 800）、導航 `21px`、下劃線 `0.6s` 滑動、970ms 擦除與 5 層視差。
2. **手機豎屏 `390×844` & `360×640`：** 驗證雙排導航欄、居中瓶身與文字、底部 `SHOP NOW` 與左右箭頭可點選、零橫向捲軸。
3. **手機橫屏 `844×390`：** 保持桌面等比縮放佈局，無裁切、無橫向溢位。

---

## 參考文件索引

- **精確畫素測量、縮放體系、動態字號與轉場數學模型：** [references/architecture-and-measurements.md](./references/architecture-and-measurements.md)
- **用 Google Flow Nano Banana 3 生成 2×2 透明圖集換膚教程：** [references/nano-banana-3-sprite-workflow.md](./references/nano-banana-3-sprite-workflow.md)
- **常見 CSS 坑點（`:where()` 權重修復）與 12 項驗收清單：** [references/troubleshooting-and-checklist.md](./references/troubleshooting-and-checklist.md)
- **已驗證成品與截圖：** [examples/blendy-hero/index.html](./examples/blendy-hero/index.html)

# 用 Google Flow Nano Banana 3 生成 2×2 透明去背圖集（課堂換膚實戰）

> 為什麼前端規範裡需要 4 張 `2048×2048` 的透明圖集？因為這正是把 **AI 影象生成（Nano Banana 3）** 接進 **零框架互動網頁** 的橋樑！學生只需要在 Google Flow 裡以 **0 積分** 生成一套 2×2 透明 PNG 圖集，再用本倉庫指令碼測量座標，5 分鐘就能做出屬於自己品牌的互動展示頁。

---

## 第一步：在 Google Flow 用 Nano Banana 3 生成 2×2 透明圖集（0 積分）

### 介面引數設定
- **模式（Mode）：** `Image`
- **模型（Model）：** `🍌 Nano Banana 3`
- **解析度（Resolution）：** `2k`（輸出約 `2048×2048`）
- **思考深度（Thinking）：** `High`
- **比例（Aspect Ratio）：** `1:1 Profile`
- **數量（Count）：** `x1`（確認提交按鈕旁顯示 **`0 credits`**）

### 通用 2×2 透明圖集 Prompt 模板（以自創口味為例）

```text
Generate a 2048x2048 transparent background RGBA PNG sprite sheet arranged in an invisible 2x2 grid (NO visible grid lines, NO borders, generous transparent space around every object):
- Top-left quadrant: A single sleek frosted glass bottle of [Product Name, e.g., Matcha Latte / Chun Shui Tang Pearl Milk Tea] with two fresh green tea leaves attached neatly to the side, centered upright in studio lighting.
- Top-right quadrant: One isolated [Ingredient 1, e.g., fresh sliced strawberry / roasted oolong tea leaf cluster] floating cleanly in mid-air, sharp commercial macro detail.
- Bottom-left quadrant: One isolated [Ingredient 2, e.g., glossy dark 8mm tapioca pearls cluster / halved kiwi slice] at a natural angle, no cast shadow.
- Bottom-right quadrant: One isolated [Ingredient 3, e.g., translucent crystal ice cube / matcha powder splash drop], crisp edges.
Isolated on pure transparent Alpha=0 background, zero text outside the bottle label, zero checkerboard pattern, zero drop shadows on the background.
```

> **下載提醒：** 生成透明背景圖片後，在 Google Flow 下載選 **`2K Original size`**，Flow 會自動匯出原生 `.png` 檔案。

---

## 第二步：用 Python 指令碼檢測真透明通道並提取 4 格座標

下載後的 PNG 放到工作目錄，執行本倉庫指令碼一鍵提取四個象限的緊緻邊界 `[bx, by, bw, bh]`：

```bash
python scripts/detect_sprite_boxes.py your_matcha_sheet.png
```

指令碼會自動把圖片拆成左上、右上、左下、右下 4 塊區域，找出 `alpha >= 16` 的畫素範圍，輸出類似下方的 JSON 陣列：

```json
[
  {
    "file": "your_matcha_sheet.png",
    "size": [2048, 2048],
    "js_items_array": [
      [215, 72, 588, 905],
      [1210, 240, 580, 590],
      [245, 1190, 610, 600],
      [1200, 1185, 620, 630]
    ]
  }
]
```

*(如果模型匯出為 `1024×1024` 而非 `2048×2048`，請用 Pillow 將其縮放到 `2048×2048` 或把 CSS 背景計算裡的 `2048` 替換為實際邊長。)*

---

## 第三步：替換進 `build_blendy.py` 生成全新品牌網頁

開啟 `scripts/build_blendy.py`，把你自己的口味配置放進 `FLAVOURS` 與 `SHEETS`（支援直接引用本地相對路徑 `./assets/matcha.png` 或託管後的 HTTPS URL）：
1. 修改 `name`（例如 `'Matcha'`、`'Oolong'`、`'Mango'`、`'Taro'`）。
2. 修改 `bg` 為對應的柔和莫蘭迪／粉彩背景色（例如 `#CFE0B4`、`#E6D3B3`、`#F7DF9C`、`#DFC8E8`）。
3. 將 `detect_sprite_boxes.py` 算出的 `js_items_array` 貼入 `items`。
4. 執行 `python scripts/build_blendy.py` 重新輸出單檔案 `index.html`，雙擊即可在瀏覽器展示你的品牌全屏互動首頁！

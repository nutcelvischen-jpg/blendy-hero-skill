# Blendy Hero Skill — 零框架全屏多口味輪播頁 × Nano Banana 3 圖集換膚（簡體中文教學版）

> **一堂課帶學生看懂：如何把 AI 生成的「2×2 透明去背圖集（Nano Banana 3）」接入「零框架、畫素級精確控制的 60fps 單檔案互動網頁」。**

[![Skill Spec](https://img.shields.io/badge/Agent_Skill-SKILL.md-8E6BB8?style=flat-square)](SKILL.md)
[![Live Demo HTML](https://img.shields.io/badge/Demo-index.html-6FA85B?style=flat-square)](examples/blendy-hero/index.html)
[![Sprite Detector](https://img.shields.io/badge/Script-detect__sprite__boxes.py-E0A938?style=flat-square)](scripts/detect_sprite_boxes.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-222222?style=flat-square)](LICENSE)

---

## 🖼️ 實測桌面效果預覽（`1440×900` · 0 Console 報錯）

<img src="examples/blendy-hero/preview_desktop_1440x900.png" width="760" alt="Blendy Desktop 1440x900 Verified Render">

- **單檔案直接執行版：** 下載或開啟 [`examples/blendy-hero/index.html`](examples/blendy-hero/index.html)（已將 4 套 Google Fonts WOFF2 字型 Base64 內嵌其中，雙擊即可直接在瀏覽器執行並展示全部 4 個口味切換與視差動畫）。

---

## 🎯 教學核心亮點

1. **為什麼不要讓 AI 直接寫死整頁，而要學「精確測量 + AI 圖集」？**
   - 前端互動交給精確數學公式：雙單位縮放（`--u` 場景單位 + `--n` UI 單位）、Canvas `measureText` 動態字號（`Berry 445px` → `Banana 372px` → `Strawberry 257px`）、16 點 `smoothstep` 970ms 擦除表、5 層差異化視差位移（文字 `0.40` vs 瓶身 `0.15` vs 角落水果 `0.75`）。
   - 視覺資產交給 **Google Flow `Nano Banana 3`**（`0 積分` 生成 `2048×2048` 原生透明 RGBA PNG 2×2 圖集），再用 [`scripts/detect_sprite_boxes.py`](scripts/detect_sprite_boxes.py) 一鍵自動測量四個象限的 `[bx, by, bw, bh]` 裁切座標！
2. **完整覆蓋三端響應式與工程細節：**
   - 桌面 `1440×900`、手機豎屏 `390×844`（自動切雙排導航，隱藏角落模糊大果只聚焦核心構圖）、手機橫屏 `844×390`（保持桌面等比縮放，零橫向捲軸）、`prefers-reduced-motion` 無障礙降級。
   - 附帶真實瀏覽器測試抓到的 CSS 優先順序坑點解析（`:where(.ui a, .ui button)` 修復 `.logo` 與 `SHOP NOW` 字號被覆蓋問題）。

---

## 🚀 課堂快速使用

### 1. 安裝 Skill 到工作區
```bash
git clone https://github.com/nutcelvischen-jpg/blendy-hero-skill.git
```
將倉庫複製或連結到專案 `.agents/skills/blendy-hero-skill/` 或全域性 `~/.gemini/config/skills/blendy-hero-skill/`，在對話中直接輸入：
> 「請使用 `blendy-hero-skill`，幫我用 Google Flow Nano Banana 3 生成一套 4 個口味的 2×2 透明去背圖集，測量座標並生成單檔案互動落地頁。」

### 2. 測量自定義 2×2 透明 PNG 圖集座標
```bash
python scripts/detect_sprite_boxes.py your_2x2_sheet.png
```

### 3. 重新打包獨立單檔案 HTML（含 Base64 字型內嵌）
```bash
python scripts/build_blendy.py
```

---

## 📁 倉庫結構

```text
blendy-hero-skill/
├── SKILL.md                                        # Agent Skill 主指令（Antigravity 自動識別入口）
├── README.md                                       # 課堂教學總覽與快速指南
├── LICENSE                                         # MIT License
├── references/
│   ├── architecture-and-measurements.md            # 完整畫素座標、Canvas 字號公式與 970ms 擦除數學模型
│   ├── nano-banana-3-sprite-workflow.md            # Google Flow Nano Banana 3 生 2×2 透明圖集換膚教程
│   └── troubleshooting-and-checklist.md            # :where() 優先順序踩坑記錄與 12 項瀏覽器驗收清單
├── scripts/
│   ├── detect_sprite_boxes.py                      # 自動檢測 2×2 透明圖集四象限 [x,y,w,h] 邊界框
│   └── build_blendy.py                             # 將 4 個 WOFF2 字型 Base64 內嵌並輸出單檔案 index.html
└── examples/blendy-hero/
    ├── index.html                                  # 已驗證透過的 Blendy 單檔案成品網頁
    ├── preview_desktop_1440x900.png                # 瀏覽器 1440×900 實測截圖
    └── fonts/                                      # Poppins 500/600/700 & Baloo 2 800 本地 WOFF2
```

---

## 🔗 同系列簡體中文 AI 教學倉庫

- **[nutcelvischen-jpg/nano-banana-3-guide](https://github.com/nutcelvischen-jpg/nano-banana-3-guide)** — Nano Banana 3 用法全指南與 ChatGPT Images 2.6 八組實測橫評（含 Google Flow 實跑成果圖）
- **[nutcelvischen-jpg/flow-brand-tvc](https://github.com/nutcelvischen-jpg/flow-brand-tvc)** — `Gemini 4 Neon + Google Flow` 三層混合 50fps 品牌商業大片 Skill（含春水堂珍珠奶茶完整教學案例）
- **[nutcelvischen-jpg/nano-banana-3-prompting](https://github.com/nutcelvischen-jpg/nano-banana-3-prompting)** — Google Cloud 官方《Nano Banana 3 Prompting Guide》Agent Skill

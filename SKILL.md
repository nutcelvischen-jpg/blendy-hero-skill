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

# Blendy Hero — 零框架全屏多口味轮播落地页 × Nano Banana 3 图集换肤 Skill

本 Skill 将「**精确像素级前端交互网页**」与「**Google Flow（Nano Banana 3）原生真透明 2×2 切图图集**」结合，实现 **0 框架、0 打包工具、单 HTML 文件** 的 60fps 全屏视差产品展示页。

---

## 核心教学理念：AI 素材图集 × 精确代码控制

| 环节 | 负责工具 | 核心产出 |
| :--- | :--- | :--- |
| **素材层（0 积分）** | Google Flow (`Nano Banana 3`, `2K`, `1:1`) | 生成 1 张 `2048×2048` 透明 RGBA PNG「2×2 切图图集」（左上主产品、其余 3 格为悬浮配料） |
| **坐标测量层** | [`scripts/detect_sprite_boxes.py`](./scripts/detect_sprite_boxes.py) | 自动扫描 4 个象限的 Alpha 紧致边界，输出标准 `[bx, by, bw, bh]` JSON 坐标 |
| **前端交互层** | [`scripts/build_blendy.py`](./scripts/build_blendy.py) | 单文件 HTML + CSS + 原生 JS（Base64 内嵌 WOFF2 字体、CSS 背景裁切、970ms 实测擦除转场与视差） |

---

## 标准 4 步执行流程（SOP）

### 第 1 步：确认需求（直接复刻 Blendy 或自定义品牌换肤）
- **直接复刻 Blendy 原版：** 直接参考或构建 [`examples/blendy-hero/index.html`](./examples/blendy-hero/index.html)（含 Berry / Kiwi / Banana / Strawberry 四口味、精确尺寸、字体与 970ms 擦除曲线）。
- **自定义品牌/口味换肤（例如珍珠奶茶、抹茶拿铁、精品咖啡）：** 按第 2 步用 Google Flow Nano Banana 3 生成新的 `2048×2048` 2×2 透明图集。

### 第 2 步：在 Google Flow 用 Nano Banana 3 生成 2×2 透明去背图集（0 积分）
1. 打开 Google Flow，切换到 **`Image`** 模式、**`🍌 Nano Banana 3`**、分辨率 **`2k`**、Thinking **`High`**、比例 **`1:1 Profile`**、数量 **`x1`**。
2. 遵循 [Nano Banana 3 2×2 图集工作流](./references/nano-banana-3-sprite-workflow.md) 的标准 Prompt 结构，要求画面按 **2×2 不可见网格** 排布（严禁画出网格线，四周保留透明留白，下载原生 `.png`）。
3. 导出所有生成图后，确保四张圖均带有真实 RGBA 透明通道（`alpha=0`）。

### 第 3 步：自动计算 `[bx, by, bw, bh]` 裁切坐标并构建单文件 HTML
1. 运行坐标检测脚本，一次性取得 4 个元素的 `[bx, by, bw, bh]` 数组：
   ```bash
   python scripts/detect_sprite_boxes.py path/to/your_sheet.png
   ```
2. 将输出的 `js_items_array` 填入 `FLAVOURS` 配置（或更新 `build_blendy.py` 模板中的 `SHEETS`、`bg` 色号与 `items` 坐标），运行构建：
   ```bash
   python scripts/build_blendy.py
   ```
3. **绝对不要手动把图集切成 4 张小图：** 所有瓶身与水果切片均通过 CSS `background-size` / `background-position` 公式 `s = W / bw` 原位裁切。完整测量数值与公式见 [架构与精确测量规范](./references/architecture-and-measurements.md)。

### 第 4 步：三视口浏览器验收（桌面 + 竖屏手机 + 横屏手机）
在本地静态服务器下用浏览器打开页面，按 [排错与 12 项验收清单](./references/troubleshooting-and-checklist.md) 逐项验证：
1. **桌面 `1440×900`：** 验证 4 个口味文字大小与字距（短词 `445px`、长词自动缩小并收紧字距至 `-0.035em` 不溢出）、Logo `51px`（Baloo 2 800）、导航 `21px`、下划线 `0.6s` 滑动、970ms 擦除与 5 层视差。
2. **手机竖屏 `390×844` & `360×640`：** 验证双排导航栏、居中瓶身与文字、底部 `SHOP NOW` 与左右箭头可点击、零横向滚动条。
3. **手机横屏 `844×390`：** 保持桌面等比缩放布局，无裁切、无横向溢出。

---

## 参考文档索引

- **精确像素测量、缩放体系、动态字号与转场数学模型：** [references/architecture-and-measurements.md](./references/architecture-and-measurements.md)
- **用 Google Flow Nano Banana 3 生成 2×2 透明图集换肤教程：** [references/nano-banana-3-sprite-workflow.md](./references/nano-banana-3-sprite-workflow.md)
- **常见 CSS 坑点（`:where()` 权重修复）与 12 项验收清单：** [references/troubleshooting-and-checklist.md](./references/troubleshooting-and-checklist.md)
- **已验证成品与截图：** [examples/blendy-hero/index.html](./examples/blendy-hero/index.html)

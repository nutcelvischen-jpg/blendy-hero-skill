# 用 Google Flow Nano Banana 3 生成 2×2 透明去背图集（课堂换肤实战）

> 为什么前端规范里需要 4 张 `2048×2048` 的透明图集？因为这正是把 **AI 图像生成（Nano Banana 3）** 接进 **零框架交互网页** 的桥梁！学生只需要在 Google Flow 里以 **0 积分** 生成一套 2×2 透明 PNG 图集，再用本仓库脚本测量坐标，5 分钟就能做出属于自己品牌的互动展示页。

---

## 第一步：在 Google Flow 用 Nano Banana 3 生成 2×2 透明图集（0 积分）

### 界面参数设定
- **模式（Mode）：** `Image`
- **模型（Model）：** `🍌 Nano Banana 3`
- **分辨率（Resolution）：** `2k`（输出约 `2048×2048`）
- **思考深度（Thinking）：** `High`
- **比例（Aspect Ratio）：** `1:1 Profile`
- **数量（Count）：** `x1`（确认提交按钮旁显示 **`0 credits`**）

### 通用 2×2 透明图集 Prompt 模板（以自创口味为例）

```text
Generate a 2048x2048 transparent background RGBA PNG sprite sheet arranged in an invisible 2x2 grid (NO visible grid lines, NO borders, generous transparent space around every object):
- Top-left quadrant: A single sleek frosted glass bottle of [Product Name, e.g., Matcha Latte / Chun Shui Tang Pearl Milk Tea] with two fresh green tea leaves attached neatly to the side, centered upright in studio lighting.
- Top-right quadrant: One isolated [Ingredient 1, e.g., fresh sliced strawberry / roasted oolong tea leaf cluster] floating cleanly in mid-air, sharp commercial macro detail.
- Bottom-left quadrant: One isolated [Ingredient 2, e.g., glossy dark 8mm tapioca pearls cluster / halved kiwi slice] at a natural angle, no cast shadow.
- Bottom-right quadrant: One isolated [Ingredient 3, e.g., translucent crystal ice cube / matcha powder splash drop], crisp edges.
Isolated on pure transparent Alpha=0 background, zero text outside the bottle label, zero checkerboard pattern, zero drop shadows on the background.
```

> **下载提醒：** 生成透明背景图片后，在 Google Flow 下载选 **`2K Original size`**，Flow 会自动导出原生 `.png` 文件。

---

## 第二步：用 Python 脚本检测真透明通道并提取 4 格坐标

下载后的 PNG 放到工作目录，执行本仓库脚本一键提取四个象限的紧致边界 `[bx, by, bw, bh]`：

```bash
python scripts/detect_sprite_boxes.py your_matcha_sheet.png
```

脚本会自动把图片拆成左上、右上、左下、右下 4 块区域，找出 `alpha >= 16` 的像素范围，输出类似下方的 JSON 数组：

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

*(如果模型导出为 `1024×1024` 而非 `2048×2048`，请用 Pillow 将其缩放到 `2048×2048` 或把 CSS 背景计算里的 `2048` 替换为实际边长。)*

---

## 第三步：替换进 `build_blendy.py` 生成全新品牌网页

打开 `scripts/build_blendy.py`，把你自己的口味配置放进 `FLAVOURS` 与 `SHEETS`（支持直接引用本地相对路径 `./assets/matcha.png` 或托管后的 HTTPS URL）：
1. 修改 `name`（例如 `'Matcha'`、`'Oolong'`、`'Mango'`、`'Taro'`）。
2. 修改 `bg` 为对应的柔和莫兰迪／粉彩背景色（例如 `#CFE0B4`、`#E6D3B3`、`#F7DF9C`、`#DFC8E8`）。
3. 将 `detect_sprite_boxes.py` 算出的 `js_items_array` 贴入 `items`。
4. 运行 `python scripts/build_blendy.py` 重新输出单文件 `index.html`，双击即可在浏览器展示你的品牌全屏交互首页！

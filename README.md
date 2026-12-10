# Blendy Hero Skill — 零框架全屏多口味轮播页 × Nano Banana 3 图集换肤（简体中文教学版）

> **一堂课带学生看懂：如何把 AI 生成的「2×2 透明去背图集（Nano Banana 3）」接入「零框架、像素级精确控制的 60fps 单文件交互网页」。**

[![Skill Spec](https://img.shields.io/badge/Agent_Skill-SKILL.md-8E6BB8?style=flat-square)](SKILL.md)
[![Live Demo HTML](https://img.shields.io/badge/Demo-index.html-6FA85B?style=flat-square)](examples/blendy-hero/index.html)
[![Sprite Detector](https://img.shields.io/badge/Script-detect__sprite__boxes.py-E0A938?style=flat-square)](scripts/detect_sprite_boxes.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-222222?style=flat-square)](LICENSE)

---

## 🖼️ 实测桌面效果预览（`1440×900` · 0 Console 报错）

<img src="examples/blendy-hero/preview_desktop_1440x900.png" width="760" alt="Blendy Desktop 1440x900 Verified Render">

- **单文件直接运行版：** 下载或打开 [`examples/blendy-hero/index.html`](examples/blendy-hero/index.html)（已将 4 套 Google Fonts WOFF2 字体 Base64 内嵌其中，双击即可直接在浏览器运行并展示全部 4 个口味切换与视差动画）。

---

## 🎯 教学核心亮点

1. **为什么不要让 AI 直接写死整页，而要学「精确测量 + AI 图集」？**
   - 前端交互交给精确数学公式：双单位缩放（`--u` 场景单位 + `--n` UI 单位）、Canvas `measureText` 动态字号（`Berry 445px` → `Banana 372px` → `Strawberry 257px`）、16 点 `smoothstep` 970ms 擦除表、5 层差异化视差位移（文字 `0.40` vs 瓶身 `0.15` vs 角落水果 `0.75`）。
   - 视觉资产交给 **Google Flow `Nano Banana 3`**（`0 积分` 生成 `2048×2048` 原生透明 RGBA PNG 2×2 图集），再用 [`scripts/detect_sprite_boxes.py`](scripts/detect_sprite_boxes.py) 一键自动测量四个象限的 `[bx, by, bw, bh]` 裁切坐标！
2. **完整覆盖三端响应式与工程细节：**
   - 桌面 `1440×900`、手机竖屏 `390×844`（自动切双排导航，隐藏角落模糊大果只聚焦核心构图）、手机横屏 `844×390`（保持桌面等比缩放，零横向滚动条）、`prefers-reduced-motion` 无障碍降级。
   - 附带真实浏览器测试抓到的 CSS 优先级坑点解析（`:where(.ui a, .ui button)` 修复 `.logo` 与 `SHOP NOW` 字号被覆盖问题）。

---

## 🚀 课堂快速使用

### 1. 安装 Skill 到工作区
```bash
git clone https://github.com/nutcelvischen-jpg/blendy-hero-skill.git
```
将仓库复制或链接到项目 `.agents/skills/blendy-hero-skill/` 或全局 `~/.gemini/config/skills/blendy-hero-skill/`，在对话中直接输入：
> 「请使用 `blendy-hero-skill`，帮我用 Google Flow Nano Banana 3 生成一套 4 个口味的 2×2 透明去背图集，测量坐标并生成单文件互动落地页。」

### 2. 测量自定义 2×2 透明 PNG 图集坐标
```bash
python scripts/detect_sprite_boxes.py your_2x2_sheet.png
```

### 3. 重新打包独立单文件 HTML（含 Base64 字体内嵌）
```bash
python scripts/build_blendy.py
```

---

## 📁 仓库结构

```text
blendy-hero-skill/
├── SKILL.md                                        # Agent Skill 主指令（Antigravity 自动识别入口）
├── README.md                                       # 课堂教学总览与快速指南
├── LICENSE                                         # MIT License
├── references/
│   ├── architecture-and-measurements.md            # 完整像素坐标、Canvas 字号公式与 970ms 擦除数学模型
│   ├── nano-banana-3-sprite-workflow.md            # Google Flow Nano Banana 3 生 2×2 透明图集换肤教程
│   └── troubleshooting-and-checklist.md            # :where() 优先级踩坑记录与 12 项浏览器验收清单
├── scripts/
│   ├── detect_sprite_boxes.py                      # 自动检测 2×2 透明图集四象限 [x,y,w,h] 边界框
│   └── build_blendy.py                             # 将 4 个 WOFF2 字体 Base64 内嵌并输出单文件 index.html
└── examples/blendy-hero/
    ├── index.html                                  # 已验证通过的 Blendy 单文件成品网页
    ├── preview_desktop_1440x900.png                # 浏览器 1440×900 实测截图
    └── fonts/                                      # Poppins 500/600/700 & Baloo 2 800 本地 WOFF2
```

---

## 🔗 同系列简体中文 AI 教学仓库

- **[nutcelvischen-jpg/nano-banana-3-guide](https://github.com/nutcelvischen-jpg/nano-banana-3-guide)** — Nano Banana 3 用法全指南与 ChatGPT Images 2.6 八组实测横评（含 Google Flow 实跑成果图）
- **[nutcelvischen-jpg/flow-brand-tvc](https://github.com/nutcelvischen-jpg/flow-brand-tvc)** — `Gemini 4 Neon + Google Flow` 三层混合 50fps 品牌商业大片 Skill（含春水堂珍珠奶茶完整教学案例）
- **[nutcelvischen-jpg/nano-banana-3-prompting](https://github.com/nutcelvischen-jpg/nano-banana-3-prompting)** — Google Cloud 官方《Nano Banana 3 Prompting Guide》Agent Skill

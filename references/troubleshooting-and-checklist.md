# 常见坑点排查与 12 项验收清单

---

## 一、实测踩坑排查（Real-World Fixes）

### 坑点 1：`.ui a, .ui button { font: inherit; }` 覆盖 Logo 与 `SHOP NOW` 字号
- **现象：** 在初始桌面版 `1440×900` 浏览器测试中，`.logo`（本应是 `51px` Baloo 2 800）被 `.ui a, .ui button`（CSS 优先级 `0,1,1` 高于单类选择器 `0,1,0`）覆盖，导致实际渲染成 `25px` 的继承 Poppins 字体；`SHOP NOW` 字重也退化成普通 `500`。
- **根治方案：** 使用零优先级的 `:where()` 伪类包裹重置选择器：
  ```css
  :where(.ui a, .ui button) {
    pointer-events: auto;
    background: none;
    border: none;
    color: #FFFFFF;
    font: inherit;
    text-decoration: none;
    cursor: pointer;
  }
  ```
- **复验结果：** 修正后桌面端实测 `.logo` 为 `51px`（框宽 `155.66×51`）、`.shop-now` 为 `21px` 加粗（框宽 `181.13×41`），与设计稿误差在 `0.5px` 内。

### 坑点 2：双击本地 `file://` 打开时自定义 WOFF2 字体的加载失败或闪烁
- **现象：** 纯本地双击打开 HTML 时，若直接请求跨域的 `fonts.gstatic.com` 或本地相对路径，部分浏览器或严格安全策略可能拦阻，导致 Canvas `measureText` 在错误字体下算出错误宽度。
- **根治方案：** 使用 `scripts/build_blendy.py` 将 4 个 Latin WOFF2 字体文件直接 Base64 编码内嵌进 `@font-face` 的 `data:font/woff2;base64,...` 中，并等待 `document.fonts.ready` 解析完成后再执行 `layoutWords()` 与开场动画。

### 坑点 3：开场 `900ms` CSS 过渡与切换页 `requestAnimationFrame` 打架
- **现象：** 用户在开场动画尚未满 950ms 时点击页签，旧的 `transition: transform 900ms ...` 会拖慢 JS 逐帧控制的 `transform`。
- **根治方案：** 在 `goTo()` 启动 970ms 擦除动画的第一行，强制清除 `slideA` 与 `slideB` 五个图层上的 `style.transition = ''`。

---

## 二、12 项上线验收清单（Acceptance Checklist）

1. **`1440×900` 首屏静态校验：** 显示淡丁香紫背景 `#C2B0DC`；`Berry` 为 `445px`、大写基线居中 `y=403.5`；瓶身位于 `(518, 138)` 宽 `372px`；7 块果粒坐标精准、左下与右上角果粒带 `9u` 模糊。
2. **长词自动缩排防溢出：** `Banana`（约 `372px`）与 `Strawberry`（约 `257px`）自动收紧字距至 `-0.035em` 并居中对齐，绝不溢出视口。
3. **970ms 擦除节奏与 5 层视差：** 旧幻灯片向左漂移并从右向左渐隐成左侧窄条；新幻灯片从右侧带视差滑入，水果位移大于文字。
4. **导航下划线丝滑跟随：** 切换瞬间下划线即刻以 `0.6s cubic-bezier(0.65, 0, 0.35, 1)` 滑向目标页签并匹配其宽度。
5. **自动轮播与交互暂停：** 每 `2.6s` 自动按 `Berry → Kiwi → Banana → Strawberry → Berry` 轮播；任意点击、按键或滑动后暂停 `6s`。
6. **手势与键盘完备：** 触屏左右滑动（`>45px`）、顶部页签、底部左右箭头与键盘 `ArrowLeft`/`ArrowRight` 全数可用。
7. **手机竖屏布局（`390×844` / `360×640`）：** 导航自动转为两排（第 1 排 Logo＋Cart/Register，第 2 排四口味居中），瓶身与大字居中，底部 `SHOP NOW` 与双箭头清晰可点，零横向滚动。
8. **手机横屏布局（`844×390`）：** 保持桌面等比缩放布局，整瓶完整可见、`--n` 最小兜底 `0.5px`、无横向溢出。
9. **无障碍降级：** 系统开启 `prefers-reduced-motion: reduce` 时，水果停止浮动、切换瞬间完成。
10. **0 框架与 0 构建步骤：** 全部代码收敛于单个 `index.html` 内。
11. **字体与图源离线/自托管验证：** 4 套 WOFF2 已本地保存或 Base64 内嵌，4 张 `images.higgs.ai` 图集正常返回 `200 image/webp`。
12. **零 Console 报错：** 桌面端与移动端全流程切换无报错、无 404 资源请求。

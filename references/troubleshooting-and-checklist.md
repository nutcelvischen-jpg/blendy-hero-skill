# 常見坑點排查與 12 項驗收清單

---

## 一、實測踩坑排查（Real-World Fixes）

### 坑點 1：`.ui a, .ui button { font: inherit; }` 覆蓋 Logo 與 `SHOP NOW` 字號
- **現象：** 在初始桌面版 `1440×900` 瀏覽器測試中，`.logo`（本應是 `51px` Baloo 2 800）被 `.ui a, .ui button`（CSS 優先順序 `0,1,1` 高於單類選擇器 `0,1,0`）覆蓋，導致實際渲染成 `25px` 的繼承 Poppins 字型；`SHOP NOW` 字重也退化成普通 `500`。
- **根治方案：** 使用零優先順序的 `:where()` 偽類包裹重置選擇器：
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
- **複驗結果：** 修正後桌面端實測 `.logo` 為 `51px`（框寬 `155.66×51`）、`.shop-now` 為 `21px` 加粗（框寬 `181.13×41`），與設計稿誤差在 `0.5px` 內。

### 坑點 2：雙擊本地 `file://` 開啟時自定義 WOFF2 字型的載入失敗或閃爍
- **現象：** 純本地雙擊開啟 HTML 時，若直接請求跨域的 `fonts.gstatic.com` 或本地相對路徑，部分瀏覽器或嚴格安全策略可能攔阻，導致 Canvas `measureText` 在錯誤字型下算出錯誤寬度。
- **根治方案：** 使用 `scripts/build_blendy.py` 將 4 個 Latin WOFF2 字型檔案直接 Base64 編碼內嵌進 `@font-face` 的 `data:font/woff2;base64,...` 中，並等待 `document.fonts.ready` 解析完成後再執行 `layoutWords()` 與開場動畫。

### 坑點 3：開場 `900ms` CSS 過渡與切換頁 `requestAnimationFrame` 打架
- **現象：** 使用者在開場動畫尚未滿 950ms 時點選頁籤，舊的 `transition: transform 900ms ...` 會拖慢 JS 逐幀控制的 `transform`。
- **根治方案：** 在 `goTo()` 啟動 970ms 擦除動畫的第一行，強制清除 `slideA` 與 `slideB` 五個圖層上的 `style.transition = ''`。

---

## 二、12 項上線驗收清單（Acceptance Checklist）

1. **`1440×900` 首屏靜態校驗：** 顯示淡丁香紫背景 `#C2B0DC`；`Berry` 為 `445px`、大寫基線居中 `y=403.5`；瓶身位於 `(518, 138)` 寬 `372px`；7 塊果粒座標精準、左下與右上角果粒帶 `9u` 模糊。
2. **長詞自動縮排防溢位：** `Banana`（約 `372px`）與 `Strawberry`（約 `257px`）自動收緊字距至 `-0.035em` 並居中對齊，絕不溢位視口。
3. **970ms 擦除節奏與 5 層視差：** 舊幻燈片向左漂移並從右向左漸隱成左側窄條；新幻燈片從右側帶視差滑入，水果位移大於文字。
4. **導航下劃線絲滑跟隨：** 切換瞬間下劃線即刻以 `0.6s cubic-bezier(0.65, 0, 0.35, 1)` 滑向目標頁籤並匹配其寬度。
5. **自動輪播與互動暫停：** 每 `2.6s` 自動按 `Berry → Kiwi → Banana → Strawberry → Berry` 輪播；任意點選、按鍵或滑動後暫停 `6s`。
6. **手勢與鍵盤完備：** 觸屏左右滑動（`>45px`）、頂部頁籤、底部左右箭頭與鍵盤 `ArrowLeft`/`ArrowRight` 全數可用。
7. **手機豎屏佈局（`390×844` / `360×640`）：** 導航自動轉為兩排（第 1 排 Logo＋Cart/Register，第 2 排四口味居中），瓶身與大字居中，底部 `SHOP NOW` 與雙箭頭清晰可點，零橫向滾動。
8. **手機橫屏佈局（`844×390`）：** 保持桌面等比縮放佈局，整瓶完整可見、`--n` 最小兜底 `0.5px`、無橫向溢位。
9. **無障礙降級：** 系統開啟 `prefers-reduced-motion: reduce` 時，水果停止浮動、切換瞬間完成。
10. **0 框架與 0 構建步驟：** 全部程式碼收斂於單個 `index.html` 內。
11. **字型與圖源離線/自託管驗證：** 4 套 WOFF2 已本地儲存或 Base64 內嵌，4 張 `images.higgs.ai` 圖集正常返回 `200 image/webp`。
12. **零 Console 報錯：** 桌面端與移動端全流程切換無報錯、無 404 資源請求。

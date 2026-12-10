import base64
import os

ROOT = r"c:\Users\ElvisChen\Desktop\影片測試\blendy-hero"
FONTS_DIR = os.path.join(ROOT, "fonts")


def b64_font(fn):
    with open(os.path.join(FONTS_DIR, fn), "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Blendy — Real fruit smoothies</title>
<style>
@font-face {
  font-family: 'Poppins';
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url('data:font/woff2;base64,__POPPINS_500__') format('woff2');
}
@font-face {
  font-family: 'Poppins';
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url('data:font/woff2;base64,__POPPINS_600__') format('woff2');
}
@font-face {
  font-family: 'Poppins';
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url('data:font/woff2;base64,__POPPINS_700__') format('woff2');
}
@font-face {
  font-family: 'Baloo 2';
  font-style: normal;
  font-weight: 800;
  font-display: swap;
  src: url('data:font/woff2;base64,__BALOO2_800__') format('woff2');
}

:root {
  --u: 1px;
  --n: clamp(0.5px, min(100vw / 1440, 100vh / 900), 1.3px);
  --fy: 0px;
}

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html, body {
  height: 100%;
  overflow: hidden;
}

body {
  background: #C2B0DC;
  font-family: 'Poppins', system-ui, sans-serif;
  color: #FFFFFF;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  touch-action: pan-y;
}

.stage {
  position: fixed;
  inset: 0;
  overflow: hidden;
  user-select: none;
  -webkit-user-select: none;
}

.slide {
  position: absolute;
  inset: 0;
  overflow: hidden;
  display: none;
  z-index: 1;
}

.slide.is-active {
  display: block;
  z-index: 2;
}

.slide.is-under {
  display: block;
  z-index: 1;
}

.frame {
  position: absolute;
  width: calc(1440 * var(--u));
  height: calc(900 * var(--u));
  left: calc(50% - 720 * var(--u));
  top: calc(50% - 450 * var(--u) + var(--fy));
}

.layer {
  position: absolute;
  inset: 0;
  will-change: transform;
}

.word {
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
  font-family: 'Poppins', system-ui, sans-serif;
  font-weight: 700;
  line-height: 1;
  white-space: nowrap;
  color: #FFFFFF;
  text-align: center;
  pointer-events: none;
}

.floor-shadow {
  position: absolute;
  border-radius: 50%;
  background: radial-gradient(closest-side, rgba(60, 40, 80, 0.22), transparent);
  filter: blur(calc(4 * var(--u)));
  transform: translate(-50%, -50%);
  pointer-events: none;
}

.bottle {
  position: absolute;
  background-repeat: no-repeat;
  pointer-events: none;
}

.piece-wrap {
  position: absolute;
  pointer-events: none;
}

.piece-wrap.is-mirrored {
  transform: scaleX(-1);
}

.layer-corner .piece-wrap {
  filter: blur(calc(9 * var(--u)));
}

.piece-bob {
  width: 100%;
  height: 100%;
  background-repeat: no-repeat;
  transform: rotate(var(--rot, 0deg));
  animation: bob var(--dur, 4s) ease-in-out var(--delay, 0s) infinite alternate;
  will-change: transform;
}

@keyframes bob {
  0% {
    transform: translateY(calc(-7 * var(--u))) rotate(calc(var(--rot, 0deg) - 3deg));
  }
  100% {
    transform: translateY(calc(7 * var(--u))) rotate(calc(var(--rot, 0deg) + 3deg));
  }
}

/* Fixed UI Layer */
.ui {
  position: fixed;
  inset: 0;
  z-index: 10;
  pointer-events: none;
}

:where(.ui a, .ui button) {
  pointer-events: auto;
  background: none;
  border: none;
  color: #FFFFFF;
  font: inherit;
  text-decoration: none;
  cursor: pointer;
}

.ui-shadow {
  text-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
}

.header-row {
  position: absolute;
  left: calc(50 * var(--n));
  right: calc(50 * var(--n));
  top: calc(26 * var(--n));
  height: calc(50 * var(--n));
  display: flex;
  align-items: center;
}

.logo {
  font-family: 'Baloo 2', system-ui, sans-serif;
  font-weight: 800;
  font-size: calc(51 * var(--n));
  letter-spacing: -0.02em;
  line-height: 1;
}

.tabs {
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: calc(88 * var(--n));
  font-family: 'Poppins', system-ui, sans-serif;
  font-weight: 500;
  font-size: calc(21 * var(--n));
  line-height: 1;
}

.tab-btn {
  padding: calc(6 * var(--n)) 0;
  white-space: nowrap;
}

.tab-underline {
  position: absolute;
  left: 0;
  bottom: calc(-2 * var(--n));
  height: 2px;
  border-radius: 2px;
  background: #FFFFFF;
  box-shadow: 0 1px 6px rgba(90, 70, 40, 0.18);
  transition: transform 0.6s cubic-bezier(0.65, 0, 0.35, 1), width 0.6s cubic-bezier(0.65, 0, 0.35, 1);
  pointer-events: none;
}

.account {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: calc(22 * var(--n));
  font-family: 'Poppins', system-ui, sans-serif;
  font-weight: 500;
  font-size: calc(21 * var(--n));
  line-height: 1;
}

.account-sep {
  opacity: 0.9;
  user-select: none;
}

.shop-now {
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
  bottom: calc(36 * var(--n));
  font-family: 'Poppins', system-ui, sans-serif;
  font-weight: 600;
  font-size: calc(21 * var(--n));
  letter-spacing: 0.2em;
  line-height: 1;
  padding: calc(10 * var(--n)) calc(16 * var(--n));
  white-space: nowrap;
}

.arrow-btn {
  position: absolute;
  bottom: calc(30 * var(--n));
  width: calc(52 * var(--n));
  height: calc(52 * var(--n));
  display: flex;
  align-items: center;
  justify-content: center;
}

.arrow-btn.prev {
  left: calc(36 * var(--n));
}

.arrow-btn.next {
  right: calc(36 * var(--n));
}

.arrow-btn svg {
  width: calc(28 * var(--n));
  height: calc(28 * var(--n));
  filter: drop-shadow(0 1px 6px rgba(90, 70, 40, 0.18));
}

/* Opening reveal initial hidden state */
.ui-reveal {
  opacity: 0;
  translate: 0 14px;
}

.ui.is-revealed .ui-reveal {
  opacity: 1;
  translate: 0 0;
  transition: opacity 1000ms cubic-bezier(0.22, 0.8, 0.3, 1) var(--d, 0ms),
              translate 1000ms cubic-bezier(0.22, 0.8, 0.3, 1) var(--d, 0ms);
}

/* Mobile / Portrait layout */
html.is-mobile .header-row {
  left: 20px;
  right: 20px;
  top: 16px;
  height: 40px;
}

html.is-mobile .logo {
  font-size: 34px;
}

html.is-mobile .account {
  gap: 10px;
  font-size: 15px;
}

html.is-mobile .tabs {
  top: 52px;
  gap: 22px;
  font-size: 15px;
}

html.is-mobile .shop-now {
  font-size: 15px;
  bottom: 22px;
}

html.is-mobile .arrow-btn {
  width: 48px;
  height: 48px;
  bottom: 12px;
}

html.is-mobile .arrow-btn.prev {
  left: 8px;
}

html.is-mobile .arrow-btn.next {
  right: 8px;
}

html.is-mobile .arrow-btn svg {
  width: 24px;
  height: 24px;
}

@media (prefers-reduced-motion: reduce) {
  .piece-bob {
    animation: none;
    transform: rotate(var(--rot, 0deg));
  }
  .tab-underline {
    transition: none;
  }
  .ui-reveal {
    opacity: 1;
    translate: 0 0;
    transition: none !important;
  }
}
</style>
</head>
<body>

<main class="stage" id="stage" aria-label="Blendy Smoothies Flavour Slider"></main>

<div class="ui" id="ui">
  <header class="header-row">
    <a href="#" class="logo ui-shadow ui-reveal" style="--d:250ms">Blendy</a>
    <nav class="tabs ui-reveal" id="tabs" aria-label="Smoothie flavours" style="--d:330ms">
      <button type="button" class="tab-btn ui-shadow" data-index="0" aria-current="true">Berry</button>
      <button type="button" class="tab-btn ui-shadow" data-index="1" aria-current="false">Kiwi</button>
      <button type="button" class="tab-btn ui-shadow" data-index="2" aria-current="false">Banana</button>
      <button type="button" class="tab-btn ui-shadow" data-index="3" aria-current="false">Strawberry</button>
      <span class="tab-underline" id="tabUnderline" aria-hidden="true"></span>
    </nav>
    <div class="account ui-reveal" style="--d:410ms">
      <a href="#cart" class="ui-shadow">Cart</a>
      <span class="account-sep ui-shadow" aria-hidden="true">|</span>
      <a href="#register" class="ui-shadow">Register</a>
    </div>
  </header>

  <button type="button" class="arrow-btn prev ui-reveal" id="prevBtn" aria-label="Previous flavour" style="--d:490ms">
    <svg viewBox="0 0 28 28" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M24 14H4"/>
      <path d="M12 6l-8 8 8 8"/>
    </svg>
  </button>

  <a href="#shop" class="shop-now ui-shadow ui-reveal" style="--d:570ms">SHOP NOW</a>

  <button type="button" class="arrow-btn next ui-reveal" id="nextBtn" aria-label="Next flavour" style="--d:650ms">
    <svg viewBox="0 0 28 28" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M4 14h20"/>
      <path d="M16 6l8 8-8 8"/>
    </svg>
  </button>
</div>

<script>
(() => {
  const PROXY = 'https://images.higgs.ai/?default=1&output=webp&w=2048&q=85&url=';
  const SHEETS = {
    Berry: PROXY + encodeURIComponent('https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261117_053958_8803e421-29b1-4c24-8efd-54cae3f479b4.png'),
    Kiwi: PROXY + encodeURIComponent('https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261117_053958_b5695e60-72da-4b5b-bfb7-a091d528af75.png'),
    Banana: PROXY + encodeURIComponent('https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261117_053958_6cf14029-4bce-4c9a-b9fc-1c5b185082e3.png'),
    Strawberry: PROXY + encodeURIComponent('https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261117_055135_cbfb5a8d-c52b-4358-a6ee-d941c6c42285.png')
  };

  // Preload all 4 sprites immediately
  Object.values(SHEETS).forEach((src) => {
    const img = new Image();
    img.src = src;
  });

  const SHADOWS = [
    { cx: 345, cy: 650, w: 170, h: 24 },
    { cx: 720, cy: 708, w: 320, h: 30 },
    { cx: 1318, cy: 638, w: 160, h: 22 },
    { cx: 1045, cy: 760, w: 150, h: 22 }
  ];

  const FLAVOURS = [
    {
      name: 'Berry',
      bg: '#C2B0DC',
      items: [
        [233, 60, 598, 917],
        [1209, 272, 569, 573],
        [265, 1230, 579, 572],
        [1192, 1192, 626, 641]
      ],
      bottle: { x: 518, y: 138, w: 372 },
      pieces: [
        { item: 2, x: 383, y: 178, w: 104, rot: 0, mirror: false, layer: 'fruit' },
        { item: 3, x: 960, y: 232, w: 118, rot: 0, mirror: false, layer: 'fruit' },
        { item: 1, x: 295, y: 478, w: 129, rot: -8, mirror: false, layer: 'fruit' },
        { item: 1, x: 1247, y: 455, w: 123, rot: 15, mirror: false, layer: 'fruit' },
        { item: 2, x: 968, y: 590, w: 110, rot: 30, mirror: false, layer: 'fruit' },
        { item: 1, x: -15, y: 590, w: 255, rot: 0, mirror: false, layer: 'corner' },
        { item: 3, x: 1282, y: 40, w: 200, rot: 0, mirror: false, layer: 'corner' }
      ]
    },
    {
      name: 'Kiwi',
      bg: '#B4D58A',
      items: [
        [217, 90, 610, 874],
        [1204, 257, 619, 601],
        [250, 1197, 619, 522],
        [1200, 1186, 633, 650]
      ],
      bottle: { x: 504, y: 135, w: 403 },
      pieces: [
        { item: 2, x: 376, y: 170, w: 144, rot: -150, mirror: true, layer: 'fruit' },
        { item: 3, x: 960, y: 228, w: 152, rot: 0, mirror: false, layer: 'fruit' },
        { item: 1, x: 303, y: 460, w: 168, rot: 0, mirror: false, layer: 'fruit' },
        { item: 2, x: 1187, y: 462, w: 148, rot: -25, mirror: false, layer: 'fruit' },
        { item: 2, x: 946, y: 606, w: 150, rot: 10, mirror: true, layer: 'fruit' },
        { item: 1, x: -10, y: 575, w: 260, rot: 0, mirror: false, layer: 'corner' },
        { item: 3, x: 1285, y: 30, w: 200, rot: 0, mirror: false, layer: 'corner' }
      ]
    },
    {
      name: 'Banana',
      bg: '#F3DA8A',
      items: [
        [194, 76, 579, 873],
        [1205, 228, 596, 597],
        [230, 1181, 624, 648],
        [1193, 1182, 646, 659]
      ],
      bottle: { x: 512, y: 135, w: 383 },
      pieces: [
        { item: 1, x: 387, y: 147, w: 123, rot: 0, mirror: false, layer: 'fruit' },
        { item: 2, x: 970, y: 223, w: 136, rot: -10, mirror: true, layer: 'fruit' },
        { item: 3, x: 298, y: 483, w: 132, rot: 15, mirror: false, layer: 'fruit' },
        { item: 2, x: 1245, y: 462, w: 150, rot: 20, mirror: false, layer: 'fruit' },
        { item: 3, x: 950, y: 582, w: 130, rot: -12, mirror: false, layer: 'fruit' },
        { item: 3, x: 0, y: 585, w: 235, rot: 0, mirror: false, layer: 'corner' },
        { item: 1, x: 1280, y: 30, w: 190, rot: 0, mirror: false, layer: 'corner' }
      ]
    },
    {
      name: 'Strawberry',
      bg: '#F2AFC0',
      items: [
        [226, 88, 594, 887],
        [1190, 216, 561, 653],
        [257, 1168, 604, 662],
        [1240, 1169, 632, 686]
      ],
      bottle: { x: 512, y: 135, w: 386 },
      pieces: [
        { item: 1, x: 372, y: 142, w: 128, rot: 0, mirror: false, layer: 'fruit' },
        { item: 2, x: 955, y: 225, w: 117, rot: 20, mirror: false, layer: 'fruit' },
        { item: 3, x: 290, y: 455, w: 140, rot: -10, mirror: false, layer: 'fruit' },
        { item: 3, x: 1250, y: 432, w: 135, rot: 15, mirror: false, layer: 'fruit' },
        { item: 2, x: 962, y: 558, w: 146, rot: -15, mirror: false, layer: 'fruit' },
        { item: 1, x: -10, y: 555, w: 245, rot: 0, mirror: false, layer: 'corner' },
        { item: 1, x: 1285, y: 35, w: 200, rot: 20, mirror: false, layer: 'corner' }
      ]
    }
  ];

  const LAYER_FACTORS = { word: 0.40, shadow: 0.30, bottle: 0.15, fruit: 0.55, corner: 0.75 };
  const WIPE_TABLE = [
    [0, 0], [0.031, 0.006], [0.134, 0.012], [0.206, 0.023],
    [0.278, 0.047], [0.34, 0.07], [0.412, 0.105], [0.485, 0.158],
    [0.546, 0.246], [0.583, 0.55], [0.62, 0.825], [0.69, 0.9],
    [0.79, 0.94], [0.85, 0.956], [0.93, 0.975], [1, 1]
  ];

  const stage = document.getElementById('stage');
  const ui = document.getElementById('ui');
  const tabsNav = document.getElementById('tabs');
  const tabBtns = Array.from(tabsNav.querySelectorAll('.tab-btn'));
  const underline = document.getElementById('tabUnderline');
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');

  const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  const measureCanvas = document.createElement('canvas');
  const measureCtx = measureCanvas.getContext('2d');

  let currentIdx = 0;
  let isTransitioning = false;
  let lastInteract = Date.now();
  let uVal = 1;
  let isMobile = false;

  const slideEls = [];

  function applySpriteCrop(el, sheetUrl, box, targetW) {
    const [bx, by, bw, bh] = box;
    const s = targetW / bw;
    el.style.backgroundImage = `url("${sheetUrl}")`;
    el.style.backgroundSize = `calc(${2048 * s} * var(--u)) calc(${2048 * s} * var(--u))`;
    el.style.backgroundPosition = `calc(${-bx * s} * var(--u)) calc(${-by * s} * var(--u))`;
  }

  function buildSlides() {
    FLAVOURS.forEach((flv, idx) => {
      const section = document.createElement('section');
      section.className = 'slide' + (idx === 0 ? ' is-active' : '');
      section.style.backgroundColor = flv.bg;
      section.setAttribute('aria-hidden', idx === 0 ? 'false' : 'true');

      const frame = document.createElement('div');
      frame.className = 'frame';

      // 1. Word layer
      const lWord = document.createElement('div');
      lWord.className = 'layer layer-word';
      const wordEl = document.createElement('div');
      wordEl.className = 'word';
      wordEl.textContent = flv.name;
      lWord.appendChild(wordEl);

      // 2. Shadow layer
      const lShadow = document.createElement('div');
      lShadow.className = 'layer layer-shadow';
      SHADOWS.forEach((sh) => {
        const sEl = document.createElement('div');
        sEl.className = 'floor-shadow';
        sEl.style.left = `calc(${sh.cx} * var(--u))`;
        sEl.style.top = `calc(${sh.cy} * var(--u))`;
        sEl.style.width = `calc(${sh.w} * var(--u))`;
        sEl.style.height = `calc(${sh.h} * var(--u))`;
        lShadow.appendChild(sEl);
      });

      // 3. Bottle layer
      const lBottle = document.createElement('div');
      lBottle.className = 'layer layer-bottle';
      const bEl = document.createElement('div');
      bEl.className = 'bottle';
      const bBox = flv.items[0];
      const bScale = flv.bottle.w / bBox[2];
      bEl.style.left = `calc(${flv.bottle.x} * var(--u))`;
      bEl.style.top = `calc(${flv.bottle.y} * var(--u))`;
      bEl.style.width = `calc(${flv.bottle.w} * var(--u))`;
      bEl.style.height = `calc(${bBox[3] * bScale} * var(--u))`;
      applySpriteCrop(bEl, SHEETS[flv.name], bBox, flv.bottle.w);
      lBottle.appendChild(bEl);

      // 4. Fruit layer & 5. Corner layer
      const lFruit = document.createElement('div');
      lFruit.className = 'layer layer-fruit';
      const lCorner = document.createElement('div');
      lCorner.className = 'layer layer-corner';

      flv.pieces.forEach((p) => {
        const wrap = document.createElement('div');
        wrap.className = 'piece-wrap' + (p.mirror ? ' is-mirrored' : '');
        const pBox = flv.items[p.item];
        const pScale = p.w / pBox[2];
        wrap.style.left = `calc(${p.x} * var(--u))`;
        wrap.style.top = `calc(${p.y} * var(--u))`;
        wrap.style.width = `calc(${p.w} * var(--u))`;
        wrap.style.height = `calc(${pBox[3] * pScale} * var(--u))`;

        const bob = document.createElement('div');
        bob.className = 'piece-bob';
        bob.style.setProperty('--rot', `${p.rot}deg`);
        const dur = (3.2 + Math.random() * 1.8).toFixed(2);
        const del = (-Math.random() * 4.0).toFixed(2);
        bob.style.setProperty('--dur', `${dur}s`);
        bob.style.setProperty('--delay', `${del}s`);
        applySpriteCrop(bob, SHEETS[flv.name], pBox, p.w);

        wrap.appendChild(bob);
        (p.layer === 'corner' ? lCorner : lFruit).appendChild(wrap);
      });

      frame.appendChild(lWord);
      frame.appendChild(lShadow);
      frame.appendChild(lBottle);
      frame.appendChild(lFruit);
      frame.appendChild(lCorner);
      section.appendChild(frame);
      stage.appendChild(section);

      slideEls.push({
        section,
        frame,
        wordEl,
        layers: {
          word: lWord,
          shadow: lShadow,
          bottle: lBottle,
          fruit: lFruit,
          corner: lCorner
        }
      });
    });
  }

  function measureWordInkAt100(text) {
    measureCtx.font = '700 100px Poppins, system-ui, sans-serif';
    const m = measureCtx.measureText(text);
    if (typeof m.actualBoundingBoxLeft === 'number' && typeof m.actualBoundingBoxRight === 'number') {
      return m.actualBoundingBoxLeft + m.actualBoundingBoxRight;
    }
    return m.width;
  }

  function layoutWords() {
    const vw = window.innerWidth;
    const visibleDesignW = Math.min(1440, vw / uVal);
    const maxDefaultInk = isMobile ? visibleDesignW * 0.92 : 1330;
    const fitTargetInk = isMobile ? visibleDesignW * 0.92 : 1400;

    FLAVOURS.forEach((flv, idx) => {
      const wordEl = slideEls[idx].wordEl;
      const baseInk100 = measureWordInkAt100(flv.name);
      const charCount = flv.name.length;

      // Default size 445 design px with letter-spacing 0.005em
      const defaultInkAt445 = (baseInk100 / 100 + (charCount - 1) * 0.005) * 445;
      let F = 445;
      let ls = '0.005em';

      if (defaultInkAt445 > maxDefaultInk) {
        ls = '-0.035em';
        const inkPerPxTight = (baseInk100 / 100) - (charCount - 1) * 0.035;
        F = Math.min(445, fitTargetInk / Math.max(0.1, inkPerPxTight));
      }

      const baseline = 403.5 + 0.698 * F / 2;
      const top = baseline - 0.85 * F;

      wordEl.style.fontSize = `calc(${F.toFixed(2)} * var(--u))`;
      wordEl.style.letterSpacing = ls;
      wordEl.style.top = `calc(${top.toFixed(2)} * var(--u))`;
    });
  }

  function updateUnderline() {
    const btn = tabBtns[currentIdx];
    if (!btn) return;
    underline.style.width = `${btn.offsetWidth}px`;
    underline.style.transform = `translateX(${btn.offsetLeft}px)`;
    tabBtns.forEach((b, i) => {
      b.setAttribute('aria-current', i === currentIdx ? 'true' : 'false');
    });
  }

  function updateScale() {
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    isMobile = vw <= 820 || vh > vw;

    document.documentElement.classList.toggle('is-mobile', isMobile);

    if (isMobile) {
      uVal = Math.min(vw / 640, (vh - 200) / 620);
      document.documentElement.style.setProperty('--fy', '8px');
      document.documentElement.style.setProperty('--n', '1px');
    } else {
      uVal = Math.min(vw / 1440, vh / 900);
      document.documentElement.style.setProperty('--fy', '0px');
      document.documentElement.style.setProperty('--n', 'clamp(0.5px, min(100vw / 1440, 100vh / 900), 1.3px)');
    }

    document.documentElement.style.setProperty('--u', `${uVal}px`);
    layoutWords();
    updateUnderline();
  }

  function coverAt(t) {
    if (t <= 0) return 0;
    if (t >= 1) return 1;
    for (let i = 0; i < WIPE_TABLE.length - 1; i++) {
      const [t0, c0] = WIPE_TABLE[i];
      const [t1, c1] = WIPE_TABLE[i + 1];
      if (t >= t0 && t <= t1) {
        const k = (t - t0) / (t1 - t0);
        const smooth = 3 * k * k - 2 * k * k * k;
        return c0 + (c1 - c0) * smooth;
      }
    }
    return 1;
  }

  function clearSlideStyles(slide) {
    slide.section.style.clipPath = '';
    Object.values(slide.layers).forEach((l) => {
      l.style.transform = '';
      l.style.transition = '';
    });
  }

  function goTo(targetIdx, dir) {
    if (isTransitioning || targetIdx === currentIdx) return;
    const fromIdx = currentIdx;
    const slideA = slideEls[fromIdx];
    const slideB = slideEls[targetIdx];

    currentIdx = targetIdx;
    document.body.style.backgroundColor = FLAVOURS[targetIdx].bg;
    updateUnderline();

    if (reducedMotionQuery.matches) {
      slideA.section.classList.remove('is-active');
      slideA.section.setAttribute('aria-hidden', 'true');
      clearSlideStyles(slideA);
      slideB.section.classList.add('is-active');
      slideB.section.setAttribute('aria-hidden', 'false');
      clearSlideStyles(slideB);
      return;
    }

    isTransitioning = true;
    Object.values(slideA.layers).forEach((l) => { l.style.transition = ''; });
    Object.values(slideB.layers).forEach((l) => { l.style.transition = ''; });
    slideB.section.classList.add('is-under');
    slideB.section.setAttribute('aria-hidden', 'false');
    slideA.section.classList.add('is-active');

    const frameW = 1440 * uVal;
    const duration = 970;
    const startTime = performance.now();

    function tick(now) {
      const elapsed = now - startTime;
      const t = elapsed / duration;
      const tWipe = Math.min(1, Math.max(0, t));
      const c = coverAt(tWipe);

      // Cover A
      if (dir > 0) {
        slideA.section.style.clipPath = `inset(0 ${(c * 100).toFixed(3)}% 0 0)`;
      } else {
        slideA.section.style.clipPath = `inset(0 0 0 ${(c * 100).toFixed(3)}%)`;
      }

      // Drift A away
      const driftA = -dir * c * 0.14 * frameW;
      Object.values(slideA.layers).forEach((l) => {
        l.style.transform = `translate3d(${driftA.toFixed(2)}px, 0, 0)`;
      });

      // B arrives with parallax
      const rawK = Math.min(1, Math.max(0, (t - 0.5) / 0.42));
      const k = 1 - (1 - rawK) * (1 - rawK); // easeOutQuad
      Object.entries(slideB.layers).forEach(([key, l]) => {
        const offset = dir * (1 - k) * LAYER_FACTORS[key] * frameW;
        l.style.transform = `translate3d(${offset.toFixed(2)}px, 0, 0)`;
      });

      if (tWipe < 1 || rawK < 1) {
        requestAnimationFrame(tick);
      } else {
        slideA.section.classList.remove('is-active');
        slideA.section.setAttribute('aria-hidden', 'true');
        clearSlideStyles(slideA);
        slideB.section.classList.remove('is-under');
        slideB.section.classList.add('is-active');
        clearSlideStyles(slideB);
        isTransitioning = false;
      }
    }

    requestAnimationFrame(tick);
  }

  function step(dir) {
    const nextIdx = (currentIdx + dir + FLAVOURS.length) % FLAVOURS.length;
    goTo(nextIdx, dir);
  }

  function noteInteraction() {
    lastInteract = Date.now();
  }

  // Event wiring
  tabBtns.forEach((btn, idx) => {
    btn.addEventListener('click', () => {
      noteInteraction();
      if (idx === currentIdx) return;
      const dir = idx > currentIdx ? 1 : -1;
      goTo(idx, dir);
    });
  });

  prevBtn.addEventListener('click', () => {
    noteInteraction();
    step(-1);
  });

  nextBtn.addEventListener('click', () => {
    noteInteraction();
    step(1);
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') {
      noteInteraction();
      step(-1);
    } else if (e.key === 'ArrowRight') {
      noteInteraction();
      step(1);
    }
  });

  let downX = null;
  let downY = null;
  stage.addEventListener('pointerdown', (e) => {
    downX = e.clientX;
    downY = e.clientY;
  });

  window.addEventListener('pointerup', (e) => {
    if (downX === null || downY === null) return;
    const dx = e.clientX - downX;
    const dy = e.clientY - downY;
    downX = null;
    downY = null;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) {
      noteInteraction();
      step(dx < 0 ? 1 : -1);
    }
  });

  window.addEventListener('resize', updateScale);

  // Autoplay every 2600 ms when visible and idle >= 6s
  setInterval(() => {
    if (document.visibilityState === 'visible' && Date.now() - lastInteract >= 6000) {
      step(1);
    }
  }, 2600);

  // Opening sequence
  let openingStarted = false;
  function runOpening() {
    if (openingStarted) return;
    openingStarted = true;
    updateScale();

    if (reducedMotionQuery.matches) {
      ui.classList.add('is-revealed');
      return;
    }

    const berry = slideEls[0];
    const frameW = 1440 * uVal;
    Object.entries(berry.layers).forEach(([key, l]) => {
      l.style.transition = 'none';
      l.style.transform = `translate3d(${(LAYER_FACTORS[key] * frameW).toFixed(2)}px, 0, 0)`;
    });

    // Force layout flush before starting transition
    void berry.frame.offsetWidth;

    requestAnimationFrame(() => {
      Object.values(berry.layers).forEach((l) => {
        l.style.transition = 'transform 900ms cubic-bezier(0.22, 0.8, 0.3, 1)';
        l.style.transform = 'translate3d(0, 0, 0)';
      });
      ui.classList.add('is-revealed');
    });

    setTimeout(() => {
      Object.values(berry.layers).forEach((l) => {
        l.style.transition = '';
        l.style.transform = '';
      });
    }, 950);
  }

  buildSlides();
  updateScale();

  // Failsafe at 3s
  setTimeout(() => {
    ui.classList.add('is-revealed');
    runOpening();
  }, 3000);

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(runOpening);
  } else {
    window.addEventListener('load', runOpening);
  }
})();
</script>
</body>
</html>
"""


def main():
    out_html = (
        HTML_TEMPLATE
        .replace("__POPPINS_500__", b64_font("poppins-500.woff2"))
        .replace("__POPPINS_600__", b64_font("poppins-600.woff2"))
        .replace("__POPPINS_700__", b64_font("poppins-700.woff2"))
        .replace("__BALOO2_800__", b64_font("baloo2-800.woff2"))
    )
    out_path = os.path.join(ROOT, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_html)
    print(f"Wrote {out_path} ({os.path.getsize(out_path)} bytes)")


if __name__ == "__main__":
    main()

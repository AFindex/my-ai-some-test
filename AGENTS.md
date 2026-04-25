# Codex Agent 执行规范：SVG 渲染与完整截图

本项目主要处理 SVG 相关任务。任何 Codex agent 在分析、对比、修正 SVG 视觉效果前，必须先保证截图或导出的位图包含完整内容，禁止基于被滚动条、视口、HTML 容器裁切后的错误截图做判断。

## 强制原则

- 优先不要用普通 HTML 页面截图来验证静态 SVG；静态 SVG 必须优先使用 SVG 渲染器直接导出 PNG。
- 只有在需要验证 HTML/CSS 布局、交互、动画或浏览器实际渲染差异时，才允许用浏览器截图。
- 截图前必须确认输出画面没有滚动条裁切、`overflow: hidden` 裁切、iframe 裁切、固定 viewport 裁切或半屏渲染。
- 每次视觉分析前，都要先说明使用的渲染/截图方式和输出文件路径。
- 如果发现截图尺寸小于 SVG 的 `viewBox`、`width/height` 或页面实际 `scrollWidth/scrollHeight`，必须重新截图，不得继续分析。

## 首选工具：resvg / resvg-js

静态 SVG 的首选工具是 `resvg` 或基于它的 `@resvg/resvg-js`。原因：它直接把 SVG 渲染成 PNG，不经过 HTML 布局，不会出现页面滚动条导致的半截截图问题。

推荐命令：

```powershell
npx --yes @resvg/resvg-js-cli input.svg output.png
```

如需放大检查细节，使用固定倍数导出：

```powershell
npx --yes @resvg/resvg-js-cli input.svg output@2x.png --zoom 2
```

执行要求：

- SVG 文件本身可独立渲染时，必须使用 `resvg` / `@resvg/resvg-js-cli` 导出 PNG。
- 导出后检查 PNG 尺寸是否符合预期；如果 SVG 有 `viewBox="0 0 W H"`，PNG 默认尺寸应与 `width/height` 或 viewBox 逻辑尺寸一致。
- 如果 SVG 引用了外部图片、字体或 CSS，先确认资源路径可访问；资源缺失时先修复资源引用，再做视觉判断。

## 备用工具：Playwright 全页截图

只有必须通过 HTML 预览 SVG 时，使用 Playwright，并且必须使用 `fullPage: true`。禁止只截当前 viewport。

推荐最小脚本：

```javascript
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const htmlPath = path.resolve(process.argv[2]);
  const outPath = path.resolve(process.argv[3] || 'screenshot.png');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1200 }, deviceScaleFactor: 1 });
  await page.goto('file://' + htmlPath.replace(/\\/g, '/'), { waitUntil: 'networkidle' });
  await page.addStyleTag({ content: `
    html, body { margin: 0 !important; padding: 0 !important; overflow: visible !important; }
    * { box-sizing: border-box; }
  ` });
  const size = await page.evaluate(() => ({
    scrollWidth: Math.max(document.documentElement.scrollWidth, document.body.scrollWidth),
    scrollHeight: Math.max(document.documentElement.scrollHeight, document.body.scrollHeight),
    clientWidth: document.documentElement.clientWidth,
    clientHeight: document.documentElement.clientHeight,
  }));
  await page.setViewportSize({
    width: Math.min(Math.max(size.scrollWidth, 1), 16384),
    height: Math.min(Math.max(size.scrollHeight, 1), 16384),
  });
  await page.screenshot({ path: outPath, fullPage: true, animations: 'disabled' });
  await browser.close();
  console.log(JSON.stringify(size, null, 2));
})();
```

推荐命令：

```powershell
npm install --no-save playwright
node tools/fullpage-screenshot.js preview.html output.png
```

执行要求：

- 必须使用 `page.screenshot({ fullPage: true })`。
- 截图前必须读取 `scrollWidth` / `scrollHeight`，并将 viewport 调整到内容尺寸。
- HTML 预览页必须移除默认 `body` margin，并避免外层容器设置固定高度、`overflow: auto`、`overflow: hidden`。
- 如果页面存在内部滚动容器，必须改成完整展开后再截图，或直接对 SVG 元素/目标节点做元素截图。
- 截图后必须记录页面尺寸和 PNG 尺寸；如果不一致，先修正截图流程。

## HTML 预览页规范

用于临时预览 SVG 的 HTML 必须满足：

```html
<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <style>
    html, body { margin: 0; padding: 0; overflow: visible; background: transparent; }
    svg { display: block; }
  </style>
</head>
<body>
  <!-- inline SVG or object/embed preview only when necessary -->
</body>
</html>
```

禁止：

- 用固定高度容器包住 SVG 后直接截图。
- 使用需要滚动才能看全的预览页作为视觉判断依据。
- 只截浏览器当前可见区域。
- 对包含滚动条的截图做像素级评价。

## 检查清单

每次进行 SVG 视觉修正前，agent 必须完成以下检查：

- 确认 SVG 源文件路径。
- 确认使用 `resvg` 直接导出，或说明为什么必须用 Playwright。
- 确认输出 PNG 路径。
- 确认输出 PNG 的宽高完整覆盖 SVG 内容。
- 如果使用 HTML，确认 `fullPage: true`、页面无内部滚动裁切、内容尺寸已记录。
- 只有通过上述检查后，才允许基于截图进行分析、对比和修正。

## 推荐决策顺序

1. 能直接渲染 SVG：使用 `resvg` / `@resvg/resvg-js-cli`。
2. 需要浏览器兼容性验证：使用 Playwright 全页截图。
3. 需要检查某个具体 SVG 节点：使用 Playwright `locator('svg').screenshot()` 或目标元素截图。
4. 出现截图不完整：停止视觉分析，先修复渲染流程。

## 调研依据

- Playwright 官方文档支持 `fullPage` 截图，可捕获完整可滚动页面，而不是当前视口。
- `resvg` / `resvg-js` 是面向 SVG 到 PNG 的直接渲染工具，更适合静态 SVG 验证，能避开 HTML 布局和滚动条问题。

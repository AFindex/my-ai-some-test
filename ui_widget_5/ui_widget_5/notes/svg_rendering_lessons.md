# SVG Rendering Lessons

## 2026-04-25: Do not trust direct Chrome headless SVG screenshots for tall component comparisons

While comparing `main_buttons.svg` against the `main_buttons.png` crop, direct Chrome headless screenshots of a standalone SVG repeatedly showed only the first two button rows. This led to a long false investigation into SVG structure, coordinate transforms, encoding, and cache behavior.

### What happened

- The SVG file contained all three button rows.
- XML parsing confirmed the third row text and paths existed.
- A minimal test SVG with three simple stacked paths also rendered only the first two rows when screenshotted directly by Chrome headless.
- Wrapping the SVG in an `<img>` or inlining it into an HTML page still reproduced the cropped-looking result in that screenshot path.
- The issue was therefore a rendering/screenshot method problem, not necessarily missing SVG geometry.

### Lesson

For visual QA of generated SVG components, do not rely on direct `chrome --headless --screenshot file.svg` as the source of truth, especially for stacked/tall UI elements.

### Better workflow

1. Keep the source crop and SVG component as separate files.
2. Render the SVG through a controlled HTML/canvas harness.
3. Use a canvas larger than the component if necessary, then crop the intended component area.
4. Inspect pixel coverage before assuming geometry is missing.
5. Only after confirming the rendered PNG is complete, compare it visually with the source crop.

### Diagnostic checklist

- Count expected semantic nodes in the SVG (`class="ui-button"`, text labels, etc.).
- Parse the SVG as XML to confirm validity.
- Search the SVG for missing labels before debugging layout.
- Render a minimal reproduction to test the renderer before changing production SVG geometry.
- If a row is missing in the screenshot but present in XML, suspect the screenshot pipeline first.

### Applied to this widget

Affected files during the investigation:

- `K:\my-ai-some-test\ui_widget_5\ui_widget_5\vector\elements\main_buttons.svg`
- `K:\my-ai-some-test\ui_widget_5\ui_widget_5\visual_checks\main_buttons_pair_canvas.png`
- `K:\my-ai-some-test\ui_widget_5\ui_widget_5\visual_checks\main_buttons_pair_canvas_v2.png`

Continue future component work one pair at a time: source crop vs complete rendered SVG PNG.

## 2026-04-25: Use high-resolution padded comparisons for alignment and overflow checks

For detailed UI matching, low-resolution side-by-side screenshots hide important differences. For `main_buttons.svg`, a 4x render with 80 design-pixel padding on all sides made the real problems obvious:

- Text was oversized and vertically too high.
- Icons were too large and icon glyphs did not match the source closely enough.
- Right-edge decorative grey strokes extended beyond the intended UI bounds.
- The right cut/arrow block shape did not match the source silhouette.
- Dark button borders and panel weight were too heavy.
- Green button text baseline and scale were noticeably off.

Preferred comparison setup:

1. Render the SVG into a canvas at 4x or higher.
2. Add generous padding around the component before screenshotting.
3. Draw a bright component bounds rectangle to reveal overflow.
4. Upscale the source crop to the same scale.
5. Put source and rendered SVG side by side.
6. Annotate concrete differences directly on the image before editing.

Generated examples:

- `K:\my-ai-some-test\ui_widget_5\ui_widget_5\visual_checks\main_buttons_pair_hi_4x_pad.png`
- `K:\my-ai-some-test\ui_widget_5\ui_widget_5\visual_checks\main_buttons_pair_hi_4x_pad_annotated.png`

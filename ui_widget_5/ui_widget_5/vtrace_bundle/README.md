# VTracer Bundle for ui_widget_5 / main buttons

This folder collects the current VTracer experiment in one place.

## Folder layout

- `01_trace_inputs/`
  - PNG crops cut from `src_sub_1.png` for individual elements.
  - These are raster inputs passed to `vtracer`.

- `02_vtracer_outputs/`
  - Raw SVG files produced by `vtracer` from the crops.
  - These are real vector paths, but they include background/white/near-background paths that need filtering.

- `03_composed_svgs/`
  - `main_buttons_from_sub1.svg`: manually rebuilt from the decomposition idea.
  - `main_buttons_trace_composed.svg`: earlier proof-of-concept that still referenced PNGs and is not final.
  - `main_buttons_trace_inline.svg`: first path-inline attempt from VTracer outputs; filtering is not good enough yet.
  - `main_buttons.svg`: current non-trace working SVG for comparison.

- `04_visual_checks/`
  - High-resolution comparison images and overlay/diff images.

- `05_scripts/`
  - Scripts used to generate the above composed SVG attempts.

## Important notes

- `vtracer` does output vector paths.
- The current problem is not that VTracer outputs PNGs; the problem is post-processing.
- VTracer traces everything visible in the crop, including white backgrounds, grey guide edges, and near-flat color blocks.
- The next useful step is to filter paths by color/area/bounding box and only keep semantic paths for each element.

## Recommended next step

Use `02_vtracer_outputs/*.svg` as raw material, but do not directly paste every path.
For each element:

1. Parse all `<path>` nodes.
2. Drop white/near-white paths.
3. Drop large rectangular background paths.
4. Keep only target-colored paths, e.g. black logo, black wedge, white arrow, orange texture.
5. Normalize to local bounds and place into the final SVG.

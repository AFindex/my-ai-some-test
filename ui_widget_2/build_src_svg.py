from __future__ import annotations

from html import escape
from pathlib import Path


WIDTH = 1536
HEIGHT = 1024
OUT_PATH = Path(__file__).with_name("src.svg")


parts: list[str] = []


def fmt(value: float | int) -> str:
    if isinstance(value, int):
        return str(value)
    if abs(value - round(value)) < 1e-6:
        return str(int(round(value)))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def attrs(**kwargs: object) -> str:
    rendered: list[str] = []
    for key, value in kwargs.items():
        if value is None:
            continue
        if key == "class_":
            key = "class"
        else:
            key = key.rstrip("_").replace("_", "-")
        rendered.append(f'{key}="{escape(str(value), quote=True)}"')
    return " ".join(rendered)


def add(line: str = "") -> None:
    parts.append(line)


def add_text(
    text: str,
    x: float,
    y: float,
    *,
    class_: str | None = None,
    size: float | None = None,
    weight: int | None = None,
    fill: str | None = None,
    anchor: str | None = None,
    family: str | None = None,
    letter_spacing: float | None = None,
) -> None:
    text_attrs = attrs(
        x=fmt(x),
        y=fmt(y),
        class_=class_,
        font_size=fmt(size) if size is not None else None,
        font_weight=weight,
        fill=fill,
        text_anchor=anchor,
        font_family=family,
        letter_spacing=fmt(letter_spacing) if letter_spacing is not None else None,
    )
    add(f'<text {text_attrs}>{escape(text)}</text>')


def add_rect(x: float, y: float, w: float, h: float, **kwargs: object) -> None:
    add(
        f'<rect {attrs(x=fmt(x), y=fmt(y), width=fmt(w), height=fmt(h), **kwargs)}/>'
    )


def add_line(x1: float, y1: float, x2: float, y2: float, **kwargs: object) -> None:
    add(
        f'<line {attrs(x1=fmt(x1), y1=fmt(y1), x2=fmt(x2), y2=fmt(y2), **kwargs)}/>'
    )


def point_string(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{fmt(x)},{fmt(y)}" for x, y in points)


def add_polygon(points: list[tuple[float, float]], **kwargs: object) -> None:
    add(f'<polygon {attrs(points=point_string(points), **kwargs)}/>')


def tab_points(x: float, y: float, w: float, h: float, slant: float = 0) -> list[tuple[float, float]]:
    if slant <= 0:
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    return [(x, y), (x + w - slant, y), (x + w, y + h), (x, y + h)]


def draw_tab_panel(
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    state: str,
    slant: float = 0,
    id_: str | None = None,
) -> None:
    fill_map = {
        "dark": "url(#grad-dark)",
        "red": "url(#grad-red)",
        "gray": "url(#grad-gray)",
    }
    stroke_map = {
        "dark": "#3a3a3a",
        "red": "#b40000",
        "gray": "#6c6c6c",
    }
    gloss_opacity = {
        "dark": "0.055",
        "red": "0.045",
        "gray": "0.05",
    }

    add(f'<g {attrs(id=id_)}>')
    add_polygon(
        tab_points(x, y, w, h, slant),
        fill=fill_map[state],
        stroke=stroke_map[state],
        stroke_width="0.6",
    )

    overlay = [
        (x + w * 0.56 - slant * 0.15, y),
        (x + w - slant * 0.1, y),
        (x + w, y + h * 0.86),
        (x + w * 0.78, y + h),
        (x + w * 0.49, y + h),
    ]
    add_polygon(overlay, fill="#ffffff", opacity=gloss_opacity[state])

    if slant > 0:
        edge_gloss = [
            (x + w - slant * 0.5, y + h * 0.66),
            (x + w - slant * 0.15, y + h * 0.98),
            (x + w - 4, y + h - 4),
            (x + w - 22, y + h - 4),
        ]
        add_polygon(edge_gloss, fill="#ffffff", opacity="0.08")

    fold = [
        (x + w - 18, y + h - 1),
        (x + w - 2, y + h - 1),
        (x + w - 7 - slant * 0.15, y + h - 13),
    ]
    add_polygon(fold, fill="#ffffff", opacity="0.09")
    add("</g>")


def draw_bottom_bar(
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    slant: float = 8,
    id_: str | None = None,
) -> None:
    add(f'<g {attrs(id=id_)}>')
    shape = tab_points(x, y, w, h, slant)
    add_polygon(shape, fill="url(#grad-bar)")
    add_polygon(
        [
            (x + w * 0.7, y),
            (x + w - slant * 0.3, y),
            (x + w, y + h * 0.85),
            (x + w * 0.82, y + h),
            (x + w * 0.62, y + h),
        ],
        fill="#ffffff",
        opacity="0.03",
    )
    add("</g>")


def draw_outline_arrow(
    cx: float,
    top_y: float,
    w: float,
    h: float,
    *,
    thickness: float = 7,
    fill: str = "#c30000",
    id_: str | None = None,
) -> None:
    outer_left = (cx - w / 2, top_y)
    outer_right = (cx + w / 2, top_y)
    outer_bottom = (cx, top_y + h)
    inner_top = top_y + thickness * 0.78
    inner_half = w / 2 - thickness * 0.9
    inner_bottom = top_y + h - thickness * 0.72
    path = (
        f"M {fmt(outer_left[0])} {fmt(outer_left[1])} "
        f"L {fmt(outer_right[0])} {fmt(outer_right[1])} "
        f"L {fmt(outer_bottom[0])} {fmt(outer_bottom[1])} Z "
        f"M {fmt(cx)} {fmt(inner_bottom)} "
        f"L {fmt(cx + inner_half)} {fmt(inner_top)} "
        f"L {fmt(cx - inner_half)} {fmt(inner_top)} Z"
    )
    add(f'<path {attrs(id=id_, d=path, fill=fill, fill_rule="evenodd")}/>')


def draw_solid_arrow(
    cx: float,
    top_y: float,
    w: float,
    h: float,
    *,
    fill: str = "#c30000",
    id_: str | None = None,
) -> None:
    add_polygon(
        [(cx - w / 2, top_y), (cx + w / 2, top_y), (cx, top_y + h)],
        fill=fill,
        id=id_,
    )


def draw_stacked_tab_text(
    cx: float,
    main_y: float,
    main_text: str,
    sub_text: str,
    *,
    main_fill: str,
    sub_fill: str,
    main_size: float,
    sub_size: float,
) -> None:
    add_text(
        main_text,
        cx,
        main_y,
        class_="cn",
        size=main_size,
        weight=700,
        fill=main_fill,
        anchor="middle",
    )
    add_text(
        sub_text,
        cx,
        main_y + 26,
        class_="en",
        size=sub_size,
        weight=500,
        fill=sub_fill,
        anchor="middle",
        letter_spacing=0.3,
    )


def section_title(text: str, x: float, y: float) -> None:
    add_text(text, x, y, class_="title", size=17, weight=700, fill="#111111")


def label(text: str, x: float, y: float, *, anchor: str = "start", fill: str = "#1b1b1b") -> None:
    add_text(text, x, y, class_="label", size=13, weight=500, fill=fill, anchor=anchor)


def small_text(text: str, x: float, y: float, *, anchor: str = "start", fill: str = "#303030") -> None:
    add_text(text, x, y, class_="small", size=12, fill=fill, anchor=anchor)


def english_text(
    text: str,
    x: float,
    y: float,
    *,
    size: float = 14,
    fill: str = "#1f1f1f",
    anchor: str = "start",
    weight: int = 500,
) -> None:
    add_text(
        text,
        x,
        y,
        class_="en",
        size=size,
        weight=weight,
        fill=fill,
        anchor=anchor,
        letter_spacing=0.25,
    )


add('<?xml version="1.0" encoding="UTF-8"?>')
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}" shape-rendering="geometricPrecision" '
    f'text-rendering="geometricPrecision">'
)
add("<defs>")
add(
    """
  <linearGradient id="grad-dark" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#171717"/>
    <stop offset="50%" stop-color="#1f1f1f"/>
    <stop offset="100%" stop-color="#2b2b2b"/>
  </linearGradient>
  <linearGradient id="grad-red" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#c10000"/>
    <stop offset="60%" stop-color="#bf0000"/>
    <stop offset="100%" stop-color="#d60000"/>
  </linearGradient>
  <linearGradient id="grad-gray" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#595959"/>
    <stop offset="60%" stop-color="#636363"/>
    <stop offset="100%" stop-color="#777777"/>
  </linearGradient>
  <linearGradient id="grad-bar" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#0f0f0f"/>
    <stop offset="65%" stop-color="#121212"/>
    <stop offset="100%" stop-color="#1a1a1a"/>
  </linearGradient>
  <style>
    .cn {
      font-family: "Microsoft YaHei", "SimHei", sans-serif;
    }
    .en, .filename {
      font-family: "Bahnschrift", "Arial Narrow", Arial, sans-serif;
    }
    .title, .label, .small {
      font-family: "Microsoft YaHei", "SimHei", sans-serif;
    }
    .filename {
      font-size: 12px;
      fill: #303030;
    }
  </style>
"""
)
add("</defs>")
add_rect(0, 0, WIDTH, HEIGHT, fill="#fefefe")

# Section 1 - Full example.
add('<g id="section-1-full-example">')
section_title("完整效果参考", 26, 35)
draw_tab_panel(41, 52, 143, 100, state="red", id_="full-tab-selected")
draw_tab_panel(184, 52, 146, 100, state="dark", id_="full-tab-complete")
draw_tab_panel(330, 52, 146, 100, state="dark", id_="full-tab-incomplete")
draw_tab_panel(476, 52, 174, 100, state="dark", slant=39, id_="full-tab-ongoing")
for separator_x in (184, 330, 476):
    add_line(separator_x, 53, separator_x, 152, stroke="#d8d8d8", stroke_width="1", opacity="0.7")
draw_bottom_bar(36, 153, 622, 19, id_="full-bottom-bar")
draw_outline_arrow(112.5, 167, 39, 28, thickness=7, id_="full-arrow")
draw_stacked_tab_text(112.5, 102, "全部", "ALL", main_fill="#ffffff", sub_fill="#ffffff", main_size=28, sub_size=14.5)
draw_stacked_tab_text(257, 102, "已完成", "COMPLETE", main_fill="#c7c7c7", sub_fill="#8e8e8e", main_size=25.5, sub_size=13.5)
draw_stacked_tab_text(403, 102, "未完成", "INCOMPLETE", main_fill="#c5c5c5", sub_fill="#8f8f8f", main_size=25.5, sub_size=13.5)
draw_stacked_tab_text(561, 102, "进行中", "ONGOING", main_fill="#c7c7c7", sub_fill="#909090", main_size=25.5, sub_size=13.5)
add("</g>")

# Section 1 - Breakdown.
add('<g id="section-1-breakdown">')
section_title("一、整体拆分", 729, 35)
draw_tab_panel(751, 52, 142, 93, state="dark", id_="break-tab-1")
draw_tab_panel(894, 52, 141, 93, state="dark", id_="break-tab-2")
draw_tab_panel(1036, 52, 142, 93, state="dark", id_="break-tab-3")
draw_tab_panel(1179, 52, 161, 93, state="dark", slant=34, id_="break-tab-4")
for separator_x in (893, 1036, 1178):
    add_line(separator_x, 53, separator_x, 145, stroke="#d8d8d8", stroke_width="1", opacity="0.7")
draw_bottom_bar(734, 165, 617, 22, id_="break-bottom-bar")
draw_outline_arrow(791, 202, 38, 27, thickness=7, id_="break-arrow")
label("背景条（分4段）", 1381, 107)
label("底部横条", 1381, 181)
label("选中指示箭头", 1381, 228)
add("</g>")

# Section 2 - Single tab breakdown.
add('<g id="section-2-single-tab">')
section_title("二、单个Tab拆分", 27, 296)
small_text("（以默认状态为例）", 181, 296, fill="#555555")
label("默认状态", 33, 357)
label("选中状态", 33, 469)
label("禁用状态", 33, 581)

draw_tab_panel(124, 314, 111, 74, state="dark", id_="sample-default")
draw_stacked_tab_text(179.5, 353, "已完成", "COMPLETE", main_fill="#d1d1d1", sub_fill="#8d8d8d", main_size=24, sub_size=12.5)

draw_tab_panel(124, 431, 111, 74, state="red", id_="sample-selected")
draw_stacked_tab_text(179.5, 470, "全部", "ALL", main_fill="#ffffff", sub_fill="#ffffff", main_size=23.5, sub_size=12.5)

draw_tab_panel(124, 541, 111, 74, state="gray", id_="sample-disabled")
draw_stacked_tab_text(179.5, 580, "未完成", "INCOMPLETE", main_fill="#d8d8d8", sub_fill="#a9a9a9", main_size=22.5, sub_size=12.5)

for y in (358, 473, 585):
    english_text("=", 282, y, size=28, anchor="middle", weight=600)
    english_text("+", 468, y, size=24, anchor="middle", weight=600)
    english_text("+", 625, y, size=24, anchor="middle", weight=600)

draw_tab_panel(329, 316, 107, 64, state="dark", slant=18, id_="part-bg-default")
draw_tab_panel(335, 434, 104, 64, state="red", slant=18, id_="part-bg-selected")
draw_tab_panel(330, 543, 106, 64, state="gray", slant=18, id_="part-bg-disabled")
small_text("底板（默认）", 348, 403)
small_text("底板（选中）", 348, 521)
small_text("底板（禁用）", 348, 629)

add_text("已完成", 548, 359, class_="cn", size=25, weight=700, fill="#111111", anchor="middle")
add_text("全部", 539, 472, class_="cn", size=24.5, weight=700, fill="#111111", anchor="middle")
add_text("未完成", 548, 583, class_="cn", size=24.5, weight=700, fill="#8a8a8a", anchor="middle")
small_text("主文本（默认）", 505, 403)
small_text("主文本（选中）", 505, 521)
small_text("主文本（禁用）", 505, 629)

english_text("COMPLETE", 703, 359, size=18, anchor="middle", fill="#303030")
english_text("ALL", 703, 472, size=18, anchor="middle", fill="#303030")
english_text("INCOMPLETE", 703, 583, size=18, anchor="middle", fill="#8a8a8a")
small_text("副文本（默认）", 662, 403)
small_text("副文本（选中）", 662, 521)
small_text("副文本（禁用）", 662, 629)
add("</g>")

# Section 3 - Background states.
add('<g id="section-3-background-states">')
section_title("三、各状态Tab底板", 959, 296)
small_text("（分4段，3种状态）", 1148, 296, fill="#555555")
label("Tab1（左直角）", 989, 330)
label("Tab2（中间）", 1122, 330)
label("Tab3（中间）", 1249, 330)
label("Tab4（右斜角）", 1361, 330)
label("默认", 920, 375)
label("选中", 920, 456)
label("禁用", 920, 539)

for state, row_y in (("dark", 342), ("red", 424), ("gray", 506)):
    draw_tab_panel(982, row_y, 104, 55, state=state)
    draw_tab_panel(1105, row_y, 109, 55, state=state)
    draw_tab_panel(1233, row_y, 109, 55, state=state)
    draw_tab_panel(1360, row_y, 121, 55, state=state, slant=19)
add("</g>")

# Section 4 - Bottom bar.
add('<g id="section-4-bottom-bar">')
section_title("四、底部横条拆分", 26, 677)
label("默认状态", 34, 715)
label("分段切片（9切）", 34, 769)
draw_bottom_bar(118, 705, 578, 15, slant=4, id_="bar-default")

add_polygon([(168, 774), (184, 774), (184, 755), (176, 755)], fill="#111111", id="bar-left-cap")
add_rect(197, 755, 27, 19, fill="#111111", id="bar-left-square")
add_rect(236, 755, 404, 19, fill="#111111", id="bar-mid")
add_polygon([(652, 755), (681, 755), (690, 774), (652, 774)], fill="#111111", id="bar-right-cap")

for x in (325, 400, 472):
    add_line(x, 704, x, 774, stroke="#ffffff", stroke_width="1", opacity="0.7", stroke_dasharray="5 5")
for x in (307, 517, 559, 598):
    add_line(x, 755, x, 774, stroke="#ffffff", stroke_width="1", opacity="0.75", stroke_dasharray="4 4")
add("</g>")

# Section 5 - Arrow breakdown.
add('<g id="section-5-arrow">')
section_title("五、选中指示箭头拆分", 731, 677)
label("完整", 723, 738)
draw_outline_arrow(790, 718, 41, 29, thickness=7, id_="arrow-full")
english_text("=", 846, 737, size=26, anchor="middle", weight=600)
label("箭头主体", 881, 704)
draw_solid_arrow(908, 718, 46, 32, id_="arrow-body")
english_text("+", 964, 737, size=24, anchor="middle", weight=600)
label("箭头内孔", 1004, 704)
draw_outline_arrow(1019, 718, 50, 36, thickness=8, id_="arrow-hole")
add("</g>")

# Section 6 - Text style.
add('<g id="section-6-text-styles">')
section_title("六、文本样式", 1137, 677)
label("默认", 1250, 694)
label("选中", 1357, 694)
label("禁用", 1451, 694)
label("主文本", 1148, 738)
label("副文本", 1148, 786)

add_text("全部", 1265, 741, class_="cn", size=26, weight=700, fill="#2a2a2a", anchor="middle")
add_text("全部", 1365, 741, class_="cn", size=26, weight=700, fill="#d00000", anchor="middle")
add_text("全部", 1459, 741, class_="cn", size=26, weight=700, fill="#8a8a8a", anchor="middle")

english_text("ALL", 1265, 785, size=22, fill="#444444", anchor="middle")
english_text("ALL", 1365, 785, size=22, fill="#ff1a1a", anchor="middle")
english_text("ALL", 1459, 785, size=22, fill="#8e8e8e", anchor="middle")
add("</g>")

# Section 7 - Naming.
add('<g id="section-7-filenames">')
section_title("七、切图命名建议", 26, 834)
small_text("（以Tab1为例）", 187, 834, fill="#555555")

group_lines = [(389, 855, 389, 900), (774, 855, 774, 900), (1158, 855, 1158, 900)]
for x1, y1, x2, y2 in group_lines:
    add_line(x1, y1, x2, y2, stroke="#e0e0e0", stroke_width="1")

top_columns: list[tuple[float, list[str]]] = [
    (50, ["Tab_1_bg_default.png", "Tab_1_bg_selected.png", "Tab_1_bg_disabled.png"]),
    (210, ["Tab_1_text_main_default.png", "Tab_1_text_main_selected.png", "Tab_1_text_main_disabled.png"]),
    (406, ["Tab_2_bg_default.png", "Tab_2_bg_selected.png", "Tab_2_bg_disabled.png"]),
    (579, ["Tab_2_text_main_default.png", "Tab_2_text_main_selected.png", "Tab_2_text_main_disabled.png"]),
    (793, ["Tab_3_bg_default.png", "Tab_3_bg_selected.png", "Tab_3_bg_disabled.png"]),
    (970, ["Tab_3_text_main_default.png", "Tab_3_text_main_selected.png", "Tab_3_text_main_disabled.png"]),
    (1176, ["Tab_4_bg_default.png", "Tab_4_bg_selected.png", "Tab_4_bg_disabled.png"]),
    (1374, ["Tab_4_text_sub_default.png", "Tab_4_text_main_selected.png", "Tab_4_text_sub_disabled.png"]),
]
for x, names in top_columns:
    for index, filename in enumerate(names):
        add_text(filename, x, 865 + index * 16, class_="filename")

bottom_columns: list[tuple[float, list[str]]] = [
    (50, ["Tab_Bottom_Bar.png", "Tab_Bottom_Bar_9slice.png"]),
    (214, ["Tab_Arrow.png", "Tab_Arrow_body.png", "Tab_Arrow_hole.png"]),
]
for x, names in bottom_columns:
    for index, filename in enumerate(names):
        add_text(filename, x, 960 + index * 16, class_="filename")
add("</g>")

add("</svg>")

OUT_PATH.write_text("\n".join(parts) + "\n", encoding="utf-8")
print(f"Wrote {OUT_PATH}")

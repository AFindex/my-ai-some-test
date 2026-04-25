from pathlib import Path
from xml.etree import ElementTree as ET
import re

root = Path(r"K:\my-ai-some-test\ui_widget_5\ui_widget_5")
trace_dir = root / 'trace_outputs' / 'sub1'
out = root / 'vector' / 'elements' / 'main_buttons_trace_inline.svg'

NS = {'svg': 'http://www.w3.org/2000/svg'}

def color_is_whiteish(fill: str) -> bool:
    if not fill or not fill.startswith('#') or len(fill) < 7:
        return False
    try:
        r = int(fill[1:3], 16); g = int(fill[3:5], 16); b = int(fill[5:7], 16)
    except ValueError:
        return False
    return r > 235 and g > 235 and b > 235

def color_is_near_bg(fill: str, bg: str, tol: int = 12) -> bool:
    if not fill or not fill.startswith('#') or not bg.startswith('#'):
        return False
    try:
        rgb = tuple(int(fill[i:i+2], 16) for i in (1,3,5))
        brg = tuple(int(bg[i:i+2], 16) for i in (1,3,5))
    except ValueError:
        return False
    return sum(abs(a-b) for a,b in zip(rgb, brg)) <= tol

def load_paths(name: str, *, drop_white=True, drop_bg=None):
    path = trace_dir / f'{name}.svg'
    tree = ET.parse(path)
    svg = tree.getroot()
    width = float(re.sub(r'[^0-9.]', '', svg.attrib.get('width', '1')) or 1)
    height = float(re.sub(r'[^0-9.]', '', svg.attrib.get('height', '1')) or 1)
    items = []
    for p in svg.findall('.//svg:path', NS):
        fill = p.attrib.get('fill', '#000000')
        if drop_white and color_is_whiteish(fill):
            continue
        if drop_bg and color_is_near_bg(fill, drop_bg):
            continue
        d = p.attrib.get('d')
        if not d:
            continue
        transform = p.attrib.get('transform')
        attrs = [f'd="{d}"', f'fill="{fill}"']
        if transform:
            attrs.append(f'transform="{transform}"')
        items.append('<path ' + ' '.join(attrs) + '/>')
    return width, height, '\n'.join(items)

def placed(name, x, y, w, h, *, drop_white=True, drop_bg=None, opacity=None):
    sw, sh, paths = load_paths(name, drop_white=drop_white, drop_bg=drop_bg)
    sx = w / sw
    sy = h / sh
    op = f' opacity="{opacity}"' if opacity is not None else ''
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({sx:.6f} {sy:.6f})"{op}>\n{paths}\n</g>'

def base_path(y):
    return f'M18 {y}H424L438 {y+14}V{y+52}L414 {y+88}H18L2 {y+72}V{y+18}Z'

def inner_path(y):
    return f'M22 {y+5}H419L434 {y+20}V{y+51}L410 {y+83}H22L7 {y+68}V{y+21}Z'

def button(y, fill, title, sub, icon, action):
    fill_color = {'orange':'#ff7a00', 'dark':'#1a1a1a', 'lime':'#c6f000'}[fill]
    fg = '#ffffff' if fill == 'dark' else '#000000'
    circle = {'orange':'#ff7900', 'dark':'#2a2a2a', 'lime':'#b8f400'}[fill]
    texture_opacity = '.55' if fill != 'dark' else '.30'
    texture_tint = ''
    if fill == 'lime':
        # Use traced orange texture geometry as mask-like dark shapes over lime.
        texture_tint = ' style="filter:hue-rotate(68deg) saturate(1.8) brightness(1.25)"'
    parts = []
    parts.append(f'<g id="btn_{y}">')
    parts.append(f'<clipPath id="clip_btn_{y}"><path d="{base_path(y)}"/></clipPath>')
    parts.append(f'<path d="{base_path(y)}" fill="{fill_color}" stroke="#000" stroke-width="3.4" stroke-linejoin="round"/>')
    parts.append(f'<path d="{inner_path(y)}" fill="none" stroke="#fff" stroke-width="1.2" opacity=".14"/>')
    if fill == 'dark':
        parts.append(f'<g clip-path="url(#clip_btn_{y})" opacity=".42"><path d="M126 {y+20}h166l-18 13H140z" fill="#202020"/><path d="M300 {y+9}h84l-50 74h-73z" fill="#2b2b2b"/></g>')
    else:
        parts.append(f'<g clip-path="url(#clip_btn_{y})" opacity="{texture_opacity}"{texture_tint}>' + placed('orange_texture', 130, y, 260, 88, drop_white=True, drop_bg='#ff7700') + '</g>')
    parts.append(f'<circle cx="58" cy="{y+44}" r="35" fill="{circle}" opacity=".72"/>')
    if icon == 'logo':
        parts.append(placed('orange_logo', 31, y+17, 54, 54, drop_white=True))
    else:
        # Keep people as clean vector symbol for now; sub1 did not provide a trace output for people.
        parts.append(f'<g transform="translate(31 {y+18}) scale(.84 .84)" fill="#8c8c8c"><circle cx="32" cy="19" r="10"/><circle cx="20" cy="25" r="9" opacity=".85"/><circle cx="44" cy="25" r="9" opacity=".85"/><path d="M14 56c2-15 10-24 18-24s16 9 18 24H39c-1-8-3-12-7-12s-7 4-7 12Z"/><path d="M4 56c2-12 8-19 18-20-5 5-8 12-8 20Z" opacity=".75"/><path d="M60 56c-2-12-8-19-18-20 5 5 8 12 8 20Z" opacity=".75"/></g>')
    parts.append(placed('orange_wedge', 365, y+53, 74, 35, drop_white=True))
    if action == 'arrow':
        parts.append(placed('orange_arrow', 400, y+51, 34, 34, drop_white=True))
    else:
        parts.append(f'<rect x="397" y="{y+53}" width="31" height="31" rx="4" fill="#000"/><path d="M412.5 {y+60}v17M404 {y+68.5}h17" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
    parts.append(placed('orange_corner', 8, y+5, 24, 20, drop_white=True))
    parts.append(f'<text x="235" y="{y+48 if fill != "dark" else y+46}" text-anchor="middle" class="title" fill="{fg}">{title}</text>')
    parts.append(f'<text x="235" y="{y+70 if fill != "dark" else y+68}" text-anchor="middle" class="sub" fill="{fg}">{sub}</text>')
    parts.append('</g>')
    return '\n'.join(parts)

svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="298" viewBox="0 0 440 298">
<defs>
<style><![CDATA[
.title{font-family:Arial,'Arial Black','Microsoft YaHei',sans-serif;font-size:31px;font-weight:900;font-style:italic}.sub{font-family:Arial,'Arial Black',sans-serif;font-size:15px;font-weight:900;font-style:italic}
]]></style>
</defs>
'''
svg += button(0, 'orange', '战斗开始', '- START -', 'logo', 'arrow')
svg += button(105, 'dark', '编队配置', '- LINEUP -', 'people', 'plus')
svg += button(210, 'lime', '代理人培养', '- AGENT -', 'logo', 'arrow')
svg += '\n</svg>\n'
out.write_text(svg, encoding='utf-8')
(root/'compare'/'main_buttons_trace_inline.svg').write_text(svg, encoding='utf-8')
print(out)

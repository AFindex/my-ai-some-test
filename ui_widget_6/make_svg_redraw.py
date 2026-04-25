from pathlib import Path
from html import escape

OUT = Path('ui_widget_6/svg_redraw')
OUT.mkdir(parents=True, exist_ok=True)

COLORS = {
    'orange': '#FF7A00',
    'orange2': '#ff8d0a',
    'lime': '#C6F000',
    'lime2': '#aeea00',
    'black': '#000000',
    'dark': '#1A1A1A',
    'dark2': '#222323',
    'gray': '#8C8C8C',
    'white': '#FFFFFF',
}

def write(name, body, w=1749, h=899):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <filter id="softShadow" x="-10%" y="-20%" width="130%" height="150%">
      <feDropShadow dx="0" dy="2" stdDeviation="1.1" flood-color="#000" flood-opacity="0.22"/>
    </filter>
    <pattern id="orangeCamo" width="190" height="58" patternUnits="userSpaceOnUse" patternTransform="skewX(-18)">
      <rect width="190" height="58" fill="#FF7A00"/>
      <path d="M-20 13h86l-10 14h66l-11 18H42l8-13h-70z" fill="#ef6700" opacity=".42"/>
      <path d="M93 4h83l-13 15h46l-8 13h-96l16-15H80z" fill="#ff9a10" opacity=".28"/>
      <path d="M18 42h48l-8 12h82l-7 11H0z" fill="#dd5a00" opacity=".18"/>
    </pattern>
    <pattern id="darkCamo" width="170" height="58" patternUnits="userSpaceOnUse" patternTransform="skewX(-17)">
      <rect width="170" height="58" fill="#1A1A1A"/>
      <path d="M-18 14h88l-10 14h48l-11 16H20l7-11h-45z" fill="#292a2a" opacity=".42"/>
      <path d="M86 6h70l-10 15h44l-10 13H90l14-16H64z" fill="#111" opacity=".33"/>
      <path d="M18 41h55l-8 12h71l-6 9H0z" fill="#343535" opacity=".2"/>
    </pattern>
    <pattern id="limeCamo" width="190" height="58" patternUnits="userSpaceOnUse" patternTransform="skewX(-18)">
      <rect width="190" height="58" fill="#C6F000"/>
      <path d="M-20 13h86l-10 14h66l-11 18H42l8-13h-70z" fill="#a9df00" opacity=".46"/>
      <path d="M93 4h83l-13 15h46l-8 13h-96l16-15H80z" fill="#d8ff16" opacity=".35"/>
      <path d="M18 42h48l-8 12h82l-7 11H0z" fill="#90c900" opacity=".2"/>
    </pattern>
    <linearGradient id="orangeGlow" x1="0" x2="1"><stop stop-color="#ff9b0a"/><stop offset="1" stop-color="#ff6500"/></linearGradient>
    <linearGradient id="limeGlow" x1="0" x2="1"><stop stop-color="#cdf500"/><stop offset="1" stop-color="#b1ed00"/></linearGradient>
    <linearGradient id="darkGlow" x1="0" x2="1"><stop stop-color="#202121"/><stop offset="1" stop-color="#171717"/></linearGradient>
  </defs>
{body}
</svg>
'''
    (OUT / name).write_text(svg, encoding='utf-8')

def button_path(x, y, w, h, notch=76):
    return f'M {x+26} {y} H {x+w-18} L {x+w} {y+18} V {y+72} L {x+w-34} {y+h} H {x+14} L {x} {y+h-14} V {y+26} Z'

def panel(x, y, w, h, fill, stroke='#000', sw=4, texture=None, opacity=1):
    clip_id = f'clip{abs(hash((x,y,w,h,fill)))%100000}'
    path = button_path(x,y,w,h)
    tex = f'<path d="{path}" fill="url(#{texture})" opacity="{opacity}"/>' if texture else ''
    return f'''
  <path d="{path}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>
  {tex}
'''

def slashes(x, y, color='#888', scale=1):
    return ''.join([f'<path d="M{x+i*7*scale} {y+8*scale} l{5*scale} {-12*scale}" stroke="{color}" stroke-width="{2.4*scale}" opacity=".65"/>' for i in range(5)])

def logo(x, y, s=1, color='#000'):
    return f'''
  <g transform="translate({x} {y}) scale({s})" fill="{color}" stroke="{color}" stroke-linejoin="round" stroke-linecap="round">
    <path d="M42 0 L70 49 L57 49 L42 23 L31 43 L21 43 Z"/>
    <path d="M20 47 L7 70 H45 L52 58 H29 L39 40 L31 27 L0 79 H55 L66 60 L80 84 H55 L48 96 H105 L78 47 L68 64 L73 73 H75 L60 47 Z"/>
  </g>'''

def group_icon(x, y, s=1, color='#8C8C8C'):
    return f'''
  <g transform="translate({x} {y}) scale({s})" fill="{color}">
    <circle cx="48" cy="28" r="18"/><circle cx="21" cy="34" r="14"/><circle cx="75" cy="34" r="14"/>
    <path d="M18 88 C18 61 31 49 48 49 C65 49 78 61 78 88 Z"/>
    <path d="M0 81 C1 61 11 51 24 51 C29 51 34 54 37 57 C28 63 23 72 22 88 H0 Z"/>
    <path d="M74 88 C73 72 68 63 59 57 C62 54 67 51 72 51 C85 51 95 61 96 81 V88 Z"/>
  </g>'''

def arrow_square(x, y, s=1, plus=False):
    if plus:
        mark = f'<path d="M{x+20*s} {y+10*s} V{y+34*s} M{x+8*s} {y+22*s} H{x+32*s}" stroke="#fff" stroke-width="{5*s}" stroke-linecap="square"/>'
    else:
        mark = f'<path d="M{x+14*s} {y+10*s} L{x+27*s} {y+22*s} L{x+14*s} {y+34*s}" fill="none" stroke="#fff" stroke-width="{5*s}" stroke-linecap="square" stroke-linejoin="miter"/>'
    return f'<g><rect x="{x}" y="{y}" width="{42*s}" height="{44*s}" fill="#000"/>{mark}</g>'

def tag(x,y,w=90,h=35):
    return f'<path d="M{x+22} {y} H{x+w} L{x+w-18} {y+h} H{x} Z" fill="#000"/>'

def title_text(x,y,main,sub,fill='#000',stroke=None,main_size=52,sub_size=24):
    stroke_attrs = f' stroke="{stroke}" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if stroke else ''
    return f'''
  <text x="{x}" y="{y}" text-anchor="middle" font-family="Arial Black, Microsoft YaHei, sans-serif" font-size="{main_size}" font-weight="900" font-style="italic" fill="{fill}"{stroke_attrs}>{escape(main)}</text>
  <text x="{x}" y="{y+35}" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-size="{sub_size}" font-weight="900" font-style="italic" fill="{fill}"{stroke_attrs}>- {escape(sub)} -</text>'''

def button(x,y,w,h,theme,main,sub,mode='logo_arrow'):
    if theme == 'orange':
        fill='url(#orangeGlow)'; texture='orangeCamo'; icon_color='#000'; text_fill='#000'; border='#000'; deco='#e36000'
    elif theme == 'lime':
        fill='url(#limeGlow)'; texture='limeCamo'; icon_color='#000'; text_fill='#000'; border='#000'; deco='#a5d900'
    else:
        fill='url(#darkGlow)'; texture='darkCamo'; icon_color='#8C8C8C'; text_fill='#fff'; border='#000'; deco='#5f6060'
    b = panel(x,y,w,h,fill,border,4,texture,.75)
    b += f'<circle cx="{x+88}" cy="{y+58}" r="58" fill="#fff" opacity="{.16 if theme != "dark" else .03}"/>'
    b += f'<path d="M{x+22} {y+17} l-12 13" stroke="{icon_color if theme != "dark" else "#333"}" stroke-width="4" opacity=".75"/>'
    if mode == 'group_plus':
        b += f'<path d="M{x+26} {y+23} C{x+86} {y-20} {x+156} {y+24} {x+132} {y+86}" fill="none" stroke="#2b2c2c" stroke-width="4" opacity=".35"/>'
        b += group_icon(x+56,y+36,.76,icon_color)
        b += title_text(x+395,y+64,main,sub,text_fill,'#000',48,24)
        b += slashes(x+w-140,y+h-25,deco,1.0)
        b += f'<path d="M{x+w-88} {y+h} L{x+w-48} {y+72} H{x+w} L{x+w} {y+72} L{x+w-34} {y+h} Z" fill="#000"/>'
        b += f'<path d="M{x+w-53} {y+48} V{y+76} M{x+w-67} {y+62} H{x+w-39}" stroke="#fff" stroke-width="5"/>'
    else:
        b += logo(x+58,y+33,.72,icon_color)
        b += title_text(x+370,y+66,main,sub,text_fill,None,48,24)
        b += f'<path d="M{x+w-96} {y+h} L{x+w-55} {y+72} H{x+w} L{x+w} {y+72} L{x+w-34} {y+h} Z" fill="#000"/>'
        b += f'<path d="M{x+w-51} {y+46} L{x+w-39} {y+58} L{x+w-51} {y+70}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="square" stroke-linejoin="miter"/>'
    return '<g filter="url(#softShadow)">' + b + '</g>'

def callout_grid(x,y,w,h,theme,idx_offset=1,group=False):
    color = {'orange':'#FF7A00','lime':'#96d900','dark':'#111'}[theme]
    tex = {'orange':'orangeCamo','lime':'limeCamo','dark':'darkCamo'}[theme]
    bg = {'orange':'#FF7A00','lime':'#C6F000','dark':'#1A1A1A'}[theme]
    out = f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#cfcfcf"/>'
    out += f'<text x="{x+18}" y="{y+30}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="16">① 外框/形状</text>'
    out += f'<path d="{button_path(x+18,y+40,360,49)}" fill="none" stroke="{color}" stroke-width="2"/>'
    out += f'<text x="{x+430}" y="{y+30}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="16">② 背景层（主色）</text><path d="M{x+430} {y+40} H{x+735} V{y+78} L{x+721} {y+93} H{x+430} Z" fill="{bg}"/>'
    out += f'<text x="{x+765}" y="{y+30}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="16">③ 背景纹理/图案</text><rect x="{x+765}" y="{y+40}" width="265" height="52" fill="url(#{tex})"/>'
    for xx in [210,420,690,820]: out += f'<path d="M{x+xx} {y+105} V{y+h-8}" stroke="#ccc" stroke-dasharray="5 4"/>'
    for yy in [105,175]: out += f'<path d="M{x+14} {y+yy} H{x+w-14}" stroke="#ccc" stroke-dasharray="5 4"/>'
    out += f'<text x="{x+18}" y="{y+125}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">④ 左侧图标容器（圆形底）</text><circle cx="{x+72}" cy="{y+155}" r="20" fill="{bg if theme!="dark" else "#333"}"/>'
    icon = group_icon(x+300,y+130,.48,'#888') if group else logo(x+290,y+127,.43,'#000')
    out += f'<text x="{x+230}" y="{y+125}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑤ 左侧图标（{"人物图标" if group else "LOGO"}）</text>{icon}'
    out += f'<text x="{x+452}" y="{y+125}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑥ 主标题文字（中文）</text>' + title_text(x+565,y+154,'编队配置' if group else ('战斗开始' if theme=='orange' else '代理人培养'), 'LINEUP' if group else ('START' if theme=='orange' else 'AGENT'), '#000' if theme!='dark' else '#fff', '#000' if group else None, 31, 14)
    out += f'<text x="{x+730}" y="{y+125}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑦ 副标题文字（英文）</text><text x="{x+818}" y="{y+157}" text-anchor="middle" font-family="Arial Black" font-size="18" font-style="italic" font-weight="900">- {"LINEUP" if group else ("START" if theme=="orange" else "AGENT")} -</text>'
    out += f'<text x="{x+18}" y="{y+195}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑧ 右侧操作区形状（黑色标签）</text>{tag(x+58,y+207,90,34)}'
    out += f'<text x="{x+240}" y="{y+195}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑨ 右侧图标</text>{arrow_square(x+300,y+205,.75,group)}'
    out += f'<text x="{x+452}" y="{y+195}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑩ 左上角装饰线</text><path d="M{x+505} {y+225} l10 -4" stroke="#000" stroke-width="4"/>'
    out += f'<text x="{x+640}" y="{y+195}" font-family="Arial,Microsoft YaHei" font-weight="700" font-size="15">⑪ 描边 / 边框（黑色）</text><path d="{button_path(x+740,y+207,215,38)}" fill="none" stroke="#000" stroke-width="1.8"/>'
    out += '</g>'
    return out

# final composite board
body = '<rect width="1749" height="899" fill="#fff"/>'
body += '<text x="28" y="32" font-family="Arial,Microsoft YaHei" font-size="20" font-weight="900">组件整体</text><path d="M25 45 C190 38 488 42 665 42" fill="none" stroke="#bdbdbd"/>'
body += button(36,78,606,118,'orange','战斗开始','START')
body += button(36,310,606,124,'dark','编队配置','LINEUP','group_plus')
body += button(36,538,606,118,'lime','代理人培养','AGENT')
body += '<text x="705" y="31" font-family="Arial,Microsoft YaHei" font-size="20" font-weight="900">拆分要素（以第一个按钮为例）</text>'
body += callout_grid(692,40,1050,245,'orange')
body += callout_grid(692,288,1050,235,'dark',group=True)
body += callout_grid(692,525,1050,220,'lime')
body += '<text x="34" y="750" font-family="Arial,Microsoft YaHei" font-size="18" font-weight="900">通用元素拆分</text>'
body += '<rect x="28" y="763" width="1710" height="116" rx="8" fill="#fff" stroke="#d6d6d6" stroke-dasharray="5 4"/>'
body += '<text x="50" y="786" font-family="Arial,Microsoft YaHei" font-size="14" font-weight="800">形状/外框</text><path d="M42 805 H274 L278 814 V832 L264 849 H40 L36 845 V812 Z" fill="none" stroke="#000" stroke-width="1.6"/>'
body += tag(300,812,52,24) + '<path d="M360 834 l9 -5" stroke="#000" stroke-width="3"/>'
body += '<text x="392" y="786" font-family="Arial,Microsoft YaHei" font-size="14" font-weight="800">图标库</text><circle cx="425" cy="830" r="19" fill="#FF7A00"/>' + logo(470,806,.38,'#000') + group_icon(545,807,.5,'#8C8C8C') + arrow_square(610,807,.72,False) + arrow_square(660,807,.72,True)
body += '<text x="718" y="786" font-family="Arial,Microsoft YaHei" font-size="14" font-weight="800">纹理/图库</text><rect x="718" y="806" width="82" height="42" fill="url(#orangeCamo)"/><rect x="820" y="806" width="88" height="42" fill="url(#darkCamo)"/><rect x="928" y="806" width="88" height="42" fill="url(#limeCamo)"/>' + slashes(730,870,'#bbb',.75)
body += '<text x="1044" y="786" font-family="Arial,Microsoft YaHei" font-size="14" font-weight="800">文字规范</text><text x="1044" y="814" font-family="Microsoft YaHei" font-size="12">中文标题：思源黑体 Heavy / 微斜粗体</text><text x="1044" y="842" font-family="Arial" font-size="12">英文副标题：思源黑体 Bold / 英英斜字体</text>' + title_text(1300,815,'战斗开始','START','#000',None,18,12)
body += '<text x="1368" y="786" font-family="Arial,Microsoft YaHei" font-size="14" font-weight="800">颜色规范（参考）</text>'
for i,(c,t) in enumerate([('#FF7A00','#FF7A00'),('#C6F000','#C6F000'),('#1A1A1A','#1A1A1A'),('#8C8C8C','#8C8C8C'),('#000000','#000000'),('#FFFFFF','#FFFFFF')]):
    x=1368+i*76
    body += f'<rect x="{x}" y="806" width="36" height="36" fill="{c}" stroke="#ddd"/><text x="{x}" y="858" font-family="Arial" font-size="12">{t}</text>'
write('full_redraw.svg', body)

# individual assets
write('button_start.svg', button(20,20,606,118,'orange','战斗开始','START'), 650, 160)
write('button_lineup.svg', button(20,20,606,124,'dark','编队配置','LINEUP','group_plus'), 650, 170)
write('button_agent.svg', button(20,20,606,118,'lime','代理人培养','AGENT'), 650, 160)
write('components_start.svg', callout_grid(10,10,1050,245,'orange'), 1070, 265)
write('components_lineup.svg', callout_grid(10,10,1050,235,'dark',group=True), 1070, 255)
write('components_agent.svg', callout_grid(10,10,1050,220,'lime'), 1070, 240)
icons = '<rect width="500" height="160" fill="#fff"/>' + logo(35,28,.8,'#000') + group_icon(155,30,.8,'#8C8C8C') + arrow_square(285,40,1,False) + arrow_square(355,40,1,True) + '<circle cx="455" cy="62" r="27" fill="#FF7A00"/>'
write('icons.svg', icons, 500, 160)
textures = '<rect width="520" height="130" fill="#fff"/><rect x="20" y="25" width="140" height="70" fill="url(#orangeCamo)"/><rect x="190" y="25" width="140" height="70" fill="url(#darkCamo)"/><rect x="360" y="25" width="140" height="70" fill="url(#limeCamo)"/>'
write('textures.svg', textures, 520, 130)
print('generated', len(list(OUT.glob('*.svg'))), 'svg files in', OUT)



from pathlib import Path

root = Path('ui_widget_7')
states_root = root / 'states'
states_root.mkdir(exist_ok=True)

buttons = [
    dict(key='start', cn='战斗开始', en='START', type='primary', icon='tri', action='chev', fill1='#ff6b00', fill2='#ff8a00', fill3='#ff5f00', accent='#ffb000', text='#050505', text_x=286, en_x=45, icon_color='#050505', glow='#ff8a00'),
    dict(key='lineup', cn='编队配置', en='LINEUP', type='dark', icon='team', action='plus', fill1='#17191a', fill2='#222426', fill3='#0a0a0a', accent='#ffffff', text='#ffffff', text_x=286, en_x=39, icon_color='#858585', glow='#ffffff'),
    dict(key='agent', cn='代理人培养', en='AGENT', type='primary', icon='tri', action='chev', fill1='#b8e600', fill2='#d8ff33', fill3='#a4d900', accent='#d8ff33', text='#050505', text_x=258, en_x=72, icon_color='#050505', glow='#d8ff33'),
]

states = [
    dict(key='default', label='默认态', bright=1.00, stroke='#050505', stroke_w=4, glow_opacity=0.00, lift=0, disabled=False, pressed=False, hover=False),
    dict(key='hover', label='悬停态', bright=1.16, stroke='#f2f2f2', stroke_w=3.2, glow_opacity=0.72, lift=-3, disabled=False, pressed=False, hover=True),
    dict(key='pressed', label='按下态', bright=0.72, stroke='#1a1a1a', stroke_w=5, glow_opacity=0.00, lift=2, disabled=False, pressed=True, hover=False),
    dict(key='disabled', label='不可用态', bright=0.62, stroke='#3a3a3a', stroke_w=4, glow_opacity=0.00, lift=0, disabled=True, pressed=False, hover=False),
]

shape = 'M64 25H744L758 40V112H681L639 169H48L33 154V55Z'
right_shape = 'M681 112H758L721 169H639Z'

def colors(button, state):
    is_dark = button['type'] == 'dark'
    if state['disabled']:
        fill1, fill2, fill3 = '#2e2e2e', '#555555', '#242424'
        text, icon = '#151515', '#151515'
    elif state['pressed']:
        if is_dark:
            fill1, fill2, fill3 = '#111111', '#242424', '#050505'
            text, icon = '#6b6b6b', '#3f3f3f'
        elif button['key'] == 'agent':
            fill1, fill2, fill3 = '#7fa000', '#9ec000', '#536900'
            text, icon = '#080808', '#222900'
        else:
            fill1, fill2, fill3 = '#b84e00', '#d06200', '#803900'
            text, icon = '#080808', '#e57b13'
    else:
        fill1, fill2, fill3 = button['fill1'], button['fill2'], button['fill3']
        text, icon = button['text'], button['icon_color']
    return fill1, fill2, fill3, text, icon

def icon_svg(button, state, icon_color):
    shift = state['lift']
    if button['icon'] == 'tri':
        return f'''
  <g transform="translate(0 {shift})" fill="{icon_color}">
    <path d="M121 63 143 98 130 98 122 85 109 108 98 92 113 66Z"/>
    <path d="M105 92 90 118 121 118 115 108 105 108 111 97Z"/>
    <path d="M130 100 146 128 113 128 119 117 132 117 126 105Z"/>
    <path d="M90 96 79 119 102 119 109 130 88 130 80 126 82 118Z"/>
  </g>'''
    return f'''
  <g transform="translate(78 {59 + shift})" fill="{icon_color}" opacity=".95">
    <circle cx="45" cy="18" r="17"/><circle cx="22" cy="25" r="13" opacity=".82"/><circle cx="69" cy="25" r="13" opacity=".82"/>
    <path d="M18 70C18 48 31 38 45 38S72 48 72 70Z"/>
    <path d="M2 67C2 50 13 42 25 42 19 50 15 58 15 70H2Z" opacity=".82"/>
    <path d="M88 67C88 50 77 42 65 42 71 50 75 58 75 70H88Z" opacity=".82"/>
    <path d="M18 70H72" stroke="#111" stroke-width="3" opacity=".25"/>
  </g>'''

def action_svg(button, state):
    shift = state['lift']
    stroke = '#151515' if state['disabled'] else '#ffffff'
    if state['disabled']:
        return f'''
  <g transform="translate(671 {117 + shift}) scale(.78)" stroke="{stroke}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <rect x="21" y="20" width="18" height="22" rx="3"/>
    <path d="M24 20V13C24 5 36 5 36 13V20"/>
    <circle cx="30" cy="31" r="3.2" fill="{stroke}" stroke="none"/>
  </g>'''
    if button['action'] == 'plus':
        return f'''
  <g transform="translate(0 {shift})" stroke="{stroke}" stroke-width="7" stroke-linecap="square">
    <path d="M701 128V154M688 141H714"/>
  </g>'''
    return f'''
  <g transform="translate(0 {shift})" fill="none" stroke="{stroke}" stroke-width="6" stroke-linecap="square" stroke-linejoin="miter">
    <path d="M699 128 710 140 699 153"/>
  </g>'''

def svg_button(button, state):
    fill1, fill2, fill3, text, icon_color = colors(button, state)
    sid = f"{button['key']}-{state['key']}"
    shift = state['lift']
    texture = '#e65600' if button['key'] == 'start' else '#94da00' if button['key'] == 'agent' else '#353738'
    bg = f'<circle cx="126" cy="98" r="72" fill="{button["accent"]}" opacity=".28"/>' if button['type'] == 'primary' else '<path d="M66 49H159Q201 83 184 135H64Z" fill="#2e3031" opacity=".28"/>'
    glow_display = '' if state['glow_opacity'] > 0 else 'display="none"'
    panel_filter = f'filter="url(#pressedFilter-{sid})"' if state['pressed'] else f'filter="url(#disabledFilter-{sid})" opacity=".72"' if state['disabled'] else f'filter="url(#normalFilter-{sid})"'
    hover_lines = ''
    if state['hover']:
        hover_lines = f'''
        <path d="M48 37H738L750 48" fill="none" stroke="#ffffff" stroke-width="2.2" opacity=".9"/>
        <path d="M45 158H631" fill="none" stroke="{button['glow']}" stroke-width="2" opacity=".65"/>'''
    pressed_overlay = f'<rect x="33" y="25" width="725" height="144" clip-path="url(#{sid}-clip)" fill="#000" opacity=".2"/>' if state['pressed'] else ''
    text_shadow = f'filter="url(#textShadow-{sid})"' if button['type'] == 'dark' and not state['disabled'] else ''
    disabled_overlay = '<rect x="33" y="25" width="725" height="144" clip-path="url(#{sid}-clip)" fill="#9a9a9a" opacity=".08"/>'.replace('{sid}', sid) if state['disabled'] else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="831" height="214" viewBox="-20 -20 831 214">
  <defs>
    <clipPath id="{sid}-clip"><path d="{shape}"/></clipPath>
    <linearGradient id="fill-{sid}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{fill1}"/><stop offset=".48" stop-color="{fill2}"/><stop offset="1" stop-color="{fill3}"/></linearGradient>
    <filter id="normalFilter-{sid}" x="-8%" y="-20%" width="116%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="1.2" flood-color="#000" flood-opacity=".7"/></filter>
    <filter id="pressedFilter-{sid}" x="-8%" y="-20%" width="116%" height="140%"><feComponentTransfer><feFuncR type="linear" slope="{state['bright']}"/><feFuncG type="linear" slope="{state['bright']}"/><feFuncB type="linear" slope="{state['bright']}"/></feComponentTransfer><feDropShadow dx="0" dy="1" stdDeviation=".7" flood-color="#000" flood-opacity=".9"/></filter>
    <filter id="disabledFilter-{sid}" x="-8%" y="-20%" width="116%" height="140%"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope=".72"/><feFuncG type="linear" slope=".72"/><feFuncB type="linear" slope=".72"/></feComponentTransfer><feDropShadow dx="0" dy="1" stdDeviation=".8" flood-color="#000" flood-opacity=".55"/></filter>
    <filter id="glow-{sid}" x="-12%" y="-28%" width="124%" height="156%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="textShadow-{sid}" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="3" dy="4" stdDeviation="0" flood-color="#777" flood-opacity=".75"/></filter>
  </defs>
  <path d="{shape}" fill="{button['glow']}" opacity="{state['glow_opacity']}" filter="url(#glow-{sid})" {glow_display}/>
  <g transform="translate(0 {shift})" {panel_filter}>
    <path d="{shape}" fill="url(#fill-{sid})" stroke="{state['stroke']}" stroke-width="{state['stroke_w']}" stroke-linejoin="round"/>
    <g clip-path="url(#{sid}-clip)">
      {bg}
      <g fill="{texture}" opacity=".22">
        <path d="M222 58 505 47 491 69 218 83Z"/><path d="M263 83H608L638 117 555 138 218 145Z" opacity=".8"/>
        <path d="M650 47 704 34 747 34 720 69 646 69 626 76Z"/><path d="M675 86 742 88 714 126 626 128Z" opacity=".8"/>
        <path d="M513 33H635L612 66H501Z" opacity=".55"/>
      </g>
      <path d="M57 36 76 36 57 56 43 56Z" fill="{button['accent']}" opacity=".45"/>
    </g>
    <path d="{right_shape}" fill="#050505" opacity="{'.75' if state['disabled'] else '1'}"/>
    {hover_lines}
    {pressed_overlay}
    {disabled_overlay}
  </g>
  {icon_svg(button, state, icon_color)}
  <g transform="translate({button['text_x']} {61 + shift}) skewX(-8)" fill="{text}" font-family="Arial Black, Impact, 'Microsoft YaHei', sans-serif" font-weight="900" {text_shadow}>
    <text x="0" y="45" font-size="45">{button['cn']}</text>
    <text x="{button['en_x']}" y="81" font-size="24" letter-spacing="1">- {button['en']} -</text>
  </g>
  {action_svg(button, state)}
</svg>
'''

for state in states:
    out_dir = states_root / state['key']
    out_dir.mkdir(exist_ok=True)
    for button in buttons:
        (out_dir / f"{button['key']}.svg").write_text(svg_button(button, state), encoding='utf-8')

broken = root / 'generate_states.ps1'
if broken.exists():
    broken.unlink()

for path in sorted(states_root.glob('*/*.svg')):
    print(path, path.stat().st_size)

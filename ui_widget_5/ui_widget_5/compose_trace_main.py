from pathlib import Path
root=Path(r"K:\my-ai-some-test\ui_widget_5\ui_widget_5")
out=root/'vector'/'elements'/'main_buttons_trace_composed.svg'
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="298" viewBox="0 0 440 298">
<defs>
  <style><![CDATA[.title{font-family:Arial,'Arial Black','Microsoft YaHei',sans-serif;font-size:31px;font-weight:900;font-style:italic}.sub{font-family:Arial,'Arial Black',sans-serif;font-size:15px;font-weight:900;font-style:italic}]]></style>
  <symbol id="people" viewBox="0 0 64 64"><g fill="#8c8c8c"><circle cx="32" cy="19" r="10"/><circle cx="20" cy="25" r="9" opacity=".85"/><circle cx="44" cy="25" r="9" opacity=".85"/><path d="M14 56c2-15 10-24 18-24s16 9 18 24H39c-1-8-3-12-7-12s-7 4-7 12Z"/><path d="M4 56c2-12 8-19 18-20-5 5-8 12-8 20Z" opacity=".75"/><path d="M60 56c-2-12-8-19-18-20 5 5 8 12 8 20Z" opacity=".75"/></g></symbol>
</defs>
'''

def button(y, fill, title, sub, icon='logo', plus=False):
    color={'orange':'#ff7a00','dark':'#1a1a1a','lime':'#c6f000'}[fill]
    fg='#fff' if fill=='dark' else '#000'
    circle={'orange':'#ff7a00','dark':'#2a2a2a','lime':'#c6f000'}[fill]
    lines=[]
    lines.append(f'<g transform="translate(0 {y})">')
    lines.append(f'<clipPath id="clip{y}"><path d="M18 0H424L438 14V52L414 88H18L2 72V18Z"/></clipPath>')
    lines.append(f'<path d="M18 0H424L438 14V52L414 88H18L2 72V18Z" fill="{color}" stroke="#000" stroke-width="3.5" stroke-linejoin="round"/>')
    lines.append('<path d="M22 5H419L434 20V51L410 83H22L7 68V21Z" fill="none" stroke="#fff" stroke-width="1.2" opacity=".14"/>')
    if fill!='dark':
        lines.append('<image href="../../trace_inputs/sub1/orange_texture.png" x="132" y="0" width="255" height="88" opacity=".55" clip-path="url(#clip%s)"/>' % y)
    else:
        lines.append('<path d="M125 20h180l-18 13H138z" fill="#222" opacity=".45"/><path d="M300 9h84l-50 74h-73z" fill="#2b2b2b" opacity=".65"/>')
    lines.append(f'<circle cx="58" cy="44" r="35" fill="{circle}" opacity=".75"/>')
    if icon=='logo':
        lines.append('<image href="../../trace_inputs/sub1/orange_logo.png" x="31" y="18" width="54" height="54"/>')
    else:
        lines.append('<use href="#people" x="31" y="18" width="54" height="54"/>')
    lines.append('<image href="../../trace_inputs/sub1/orange_wedge.png" x="365" y="53" width="74" height="35"/>')
    if plus:
        lines.append('<rect x="397" y="53" width="31" height="31" rx="4" fill="#000"/><path d="M412.5 60v17M404 68.5h17" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
    else:
        lines.append('<image href="../../trace_inputs/sub1/orange_arrow.png" x="400" y="51" width="34" height="34"/>')
    lines.append('<image href="../../trace_inputs/sub1/orange_corner.png" x="8" y="5" width="24" height="20"/>')
    lines.append(f'<text x="235" y="48" text-anchor="middle" class="title" fill="{fg}">{title}</text>')
    lines.append(f'<text x="235" y="70" text-anchor="middle" class="sub" fill="{fg}">{sub}</text>')
    lines.append('</g>')
    return '\n'.join(lines)
svg += button(0,'orange','\u6218\u6597\u5f00\u59cb','- START -','logo',False)
svg += button(105,'dark','\u7f16\u961f\u914d\u7f6e','- LINEUP -','people',True)
svg += button(210,'lime','\u4ee3\u7406\u4eba\u57f9\u517b','- AGENT -','logo',False)
svg += '\n</svg>\n'
out.write_text(svg,encoding='utf-8')
(root/'compare'/'main_buttons_trace_composed.svg').write_text(svg,encoding='utf-8')
print(out)

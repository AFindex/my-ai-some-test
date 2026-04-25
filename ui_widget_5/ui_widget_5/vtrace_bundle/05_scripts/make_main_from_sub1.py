from pathlib import Path
root=Path(r"K:\my-ai-some-test\ui_widget_5\ui_widget_5")
out=root/'vector'/'elements'/'main_buttons_from_sub1.svg'
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="298" viewBox="0 0 440 298">
<defs>
  <linearGradient id="orange" x1="0" x2="1"><stop stop-color="#ff6b00"/><stop offset="1" stop-color="#ff7a00"/></linearGradient>
  <linearGradient id="lime" x1="0" x2="1"><stop stop-color="#b8f400"/><stop offset="1" stop-color="#c6f000"/></linearGradient>
  <linearGradient id="dark" x1="0" x2="1"><stop stop-color="#1c1c1c"/><stop offset="1" stop-color="#151515"/></linearGradient>
  <style><![CDATA[
    .frame{stroke:#000;stroke-width:3.4;stroke-linejoin:round;stroke-linecap:round}.inner{stroke:#fff;stroke-width:1.25;opacity:.13;fill:none}.title{font-family:Arial,'Arial Black','Microsoft YaHei',sans-serif;font-size:31px;font-weight:900;font-style:italic}.sub{font-family:Arial,'Arial Black',sans-serif;font-size:15px;font-weight:900;font-style:italic}.tex{opacity:.13}.tex2{opacity:.08}.corner{stroke:#111;stroke-width:2.2;stroke-linecap:round;fill:none}.slash{stroke:#fff;stroke-width:2;stroke-linecap:round;opacity:.23}
  ]]></style>
  <symbol id="logo" viewBox="0 0 64 64"><path d="M32 6 58 52H43L32 32 21 52H6Z" fill="#000"/><path d="M32 15 44 38 35 38 32 32 25 45H15Z" fill="#ff8a00"/><path d="M32 15 24 30 32 30 39 43 49 43Z" fill="#000"/></symbol>
  <symbol id="people" viewBox="0 0 64 64"><g fill="#8c8c8c"><circle cx="32" cy="19" r="10"/><circle cx="20" cy="25" r="9" opacity=".85"/><circle cx="44" cy="25" r="9" opacity=".85"/><path d="M14 56c2-15 10-24 18-24s16 9 18 24H39c-1-8-3-12-7-12s-7 4-7 12Z"/><path d="M4 56c2-12 8-19 18-20-5 5-8 12-8 20Z" opacity=".75"/><path d="M60 56c-2-12-8-19-18-20 5 5 8 12 8 20Z" opacity=".75"/></g></symbol>
  <symbol id="arrow" viewBox="0 0 28 34"><path d="M9 7 20 17 9 27" fill="none" stroke="#fff" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="plus" viewBox="0 0 34 34"><rect x="1" y="1" width="32" height="32" rx="5" fill="#000"/><path d="M17 8v18M8 17h18" stroke="#fff" stroke-width="5" stroke-linecap="round"/></symbol>
</defs>
'''

def shape_path(y): return f'M18 {y}H424L438 {y+14}V{y+52}L414 {y+88}H18L2 {y+72}V{y+18}Z'
def body_path(y): return f'M22 {y+5}H419L434 {y+20}V{y+51}L410 {y+83}H22L7 {y+68}V{y+21}Z'
def tex(fill,y,variant):
    color = '#d75600' if fill=='orange' else ('#050505' if fill=='dark' else '#8cc900')
    op = '.16' if fill!='dark' else '.10'
    return f'''<g clip-path="url(#clip{variant})" fill="{color}" opacity="{op}"><path d="M112 {y+20}h120l-16 13H124z"/><path d="M278 {y+10}h82l-48 72h-72z" opacity=".45"/><path d="M356 {y+22}h66l-46 52h-58z" opacity=".28"/><path d="M210 {y+52}h54l-18 16h-68z" opacity=".20"/></g>'''
def button(y, fill, title, subtitle, icon, action):
    variant=str(y); fill_url={'orange':'url(#orange)','dark':'url(#dark)','lime':'url(#lime)'}[fill]; fg='#fff' if fill=='dark' else '#000'; circle={'orange':'#ff7a00','dark':'#222','lime':'#aee800'}[fill]
    title_y=y+48 if fill!='dark' else y+46; sub_y=y+70 if fill!='dark' else y+68
    action_symbol = f'<use href="#plus" x="392" y="{y+51}" width="32" height="32"/>' if action=='plus' else f'<use href="#arrow" x="397" y="{y+50}" width="28" height="34"/>'
    return f'''<g id="btn{y}"><clipPath id="clip{variant}"><path d="{shape_path(y)}"/></clipPath><path class="frame" d="{shape_path(y)}" fill="{fill_url}"/><path class="inner" d="{body_path(y)}"/>{tex(fill,y,variant)}<circle cx="58" cy="{y+44}" r="35" fill="{circle}" opacity=".75"/><use href="#{icon}" x="31" y="{y+18}" width="54" height="54"/><path d="M365 {y+88}H414L438 {y+52}V{y+88}Z" fill="#000"/>{action_symbol}<path class="corner" d="M10 {y+22} 27 {y+5}M15 {y+24} 24 {y+15}"/><g clip-path="url(#clip{variant})"><path class="slash" d="M345 {y+73}l-5 7M352 {y+73}l-5 7M359 {y+73}l-5 7M366 {y+73}l-5 7"/></g><text x="235" y="{title_y}" text-anchor="middle" class="title" fill="{fg}">{title}</text><text x="235" y="{sub_y}" text-anchor="middle" class="sub" fill="{fg}">{subtitle}</text></g>'''
svg += button(0,'orange','\u6218\u6597\u5f00\u59cb','- START -','logo','arrow')
svg += button(105,'dark','\u7f16\u961f\u914d\u7f6e','- LINEUP -','people','plus')
svg += button(210,'lime','\u4ee3\u7406\u4eba\u57f9\u517b','- AGENT -','logo','arrow')
svg += '\n</svg>\n'
out.write_text(svg, encoding='utf-8')
(root/'compare'/'main_buttons_from_sub1.svg').write_text(svg, encoding='utf-8')
print(out)

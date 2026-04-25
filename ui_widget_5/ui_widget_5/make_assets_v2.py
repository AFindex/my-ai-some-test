from pathlib import Path
import json
root = Path(r"K:\my-ai-some-test\ui_widget_5\ui_widget_5")
vector = root / "vector"
elements = vector / "elements"
web = root / "web"
compare = root / "compare"
for p in (vector, elements, web, compare): p.mkdir(parents=True, exist_ok=True)

BASE_W, BASE_H = 1672, 941


def defs():
    return '''<defs>
  <linearGradient id="gOrange" x1="0" x2="1"><stop stop-color="#ff5b00"/><stop offset=".45" stop-color="#ff7900"/><stop offset="1" stop-color="#ff8a00"/></linearGradient>
  <linearGradient id="gLime" x1="0" x2="1"><stop stop-color="#b4f900"/><stop offset="1" stop-color="#caff00"/></linearGradient>
  <linearGradient id="gCyan" x1="0" x2="1"><stop stop-color="#18d9df"/><stop offset="1" stop-color="#25c6cd"/></linearGradient>
  <linearGradient id="gPurple" x1="0" x2="1"><stop stop-color="#9442ff"/><stop offset="1" stop-color="#7224df"/></linearGradient>
  <linearGradient id="gBlue" x1="0" x2="1"><stop stop-color="#338cff"/><stop offset="1" stop-color="#286bd5"/></linearGradient>
  <linearGradient id="gPink" x1="0" x2="1"><stop stop-color="#ff438f"/><stop offset="1" stop-color="#ff61a5"/></linearGradient>
  <linearGradient id="gDark" x1="0" x2="1"><stop stop-color="#202020"/><stop offset=".58" stop-color="#181818"/><stop offset="1" stop-color="#111"/></linearGradient>
  <linearGradient id="gLight" x1="0" x2="1"><stop stop-color="#f5f5f5"/><stop offset="1" stop-color="#ddd"/></linearGradient>
  <filter id="softShadow" x="-10%" y="-30%" width="120%" height="170%"><feDropShadow dx="0" dy="3" stdDeviation="2" flood-opacity=".22"/></filter>
  <style><![CDATA[
    .ink{stroke:#050505;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.ink2{stroke:#050505;stroke-width:3;stroke-linejoin:round;stroke-linecap:round}.hair{stroke:#373737;stroke-width:2;fill:none}.label{font-family:Arial,'Arial Black','Microsoft YaHei',sans-serif;font-weight:900;font-style:italic}.upright{font-style:normal}.tiny{font-size:14px}.small{font-size:18px}.mid{font-size:28px}.big{font-size:38px}.num{font-size:27px;letter-spacing:-.6px}.resourceWord{font-size:11px;letter-spacing:-.7px}.white{fill:#fff}.muted{fill:#8b8b8b}.black{fill:#050505}.orangeText{fill:#ff5a00}.bolt{fill:#fff;opacity:.07}.boltDark{fill:#050505;opacity:.08}.cut{fill:#fff;opacity:.13}.lineDecor{stroke:#fff;stroke-width:2;opacity:.12}.barcode{stroke:#050505;stroke-width:3;stroke-dasharray:1 4}
  ]]></style>
  <pattern id="diagDark" width="54" height="54" patternUnits="userSpaceOnUse" patternTransform="skewX(-28)"><rect width="54" height="54" fill="transparent"/><rect x="0" width="16" height="54" fill="#fff" opacity=".025"/></pattern>
  <symbol id="tri" viewBox="0 0 60 60"><path d="M30 6 54 48H6Z" fill="none" stroke="currentColor" stroke-width="9" stroke-linejoin="round"/><path d="M30 6v19M17 48l15-24M43 48 29 24" stroke="currentColor" stroke-width="9" stroke-linecap="round"/></symbol>
  <symbol id="people" viewBox="0 0 70 70"><g fill="currentColor"><circle cx="24" cy="24" r="11"/><circle cx="46" cy="24" r="11"/><circle cx="35" cy="19" r="12" opacity=".7"/><path d="M9 58c2-16 12-24 26-24s24 8 26 24H45c-1-8-4-13-10-13s-10 5-10 13Z"/><path d="M3 58c2-12 9-19 20-21-5 5-8 12-8 21Z" opacity=".7"/><path d="M67 58c-2-12-9-19-20-21 5 5 8 12 8 21Z" opacity=".7"/></g></symbol>
  <symbol id="back" viewBox="0 0 50 50"><circle cx="25" cy="25" r="23" fill="#fff"/><path d="M30 14 19 25l11 11" fill="none" stroke="#111" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="home" viewBox="0 0 50 50"><circle cx="25" cy="25" r="23" fill="#fff"/><path d="m13 27 12-12 12 12v12H15V27Z" fill="#111"/><rect x="22" y="30" width="7" height="9" fill="#fff"/></symbol>
  <symbol id="reset" viewBox="0 0 50 50"><circle cx="25" cy="25" r="23" fill="#e7e7e7"/><path d="M35 20a13 13 0 0 0-21 3M14 23h-7v-7M15 31a13 13 0 0 0 21-3M36 28h7v7" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="save" viewBox="0 0 50 50"><circle cx="25" cy="25" r="23" fill="#e7e7e7"/><path d="M14 13h25v25H11V16Z" fill="#111"/><rect x="18" y="15" width="15" height="9" fill="#fff"/><rect x="18" y="30" width="14" height="6" fill="#fff"/></symbol>
  <symbol id="boltIcon" viewBox="0 0 50 50"><circle cx="25" cy="25" r="23" fill="#000" opacity=".08"/><path d="M29 5 14 30h12l-5 16 17-26H26Z" fill="#111"/></symbol>
  <symbol id="gift" viewBox="0 0 50 50"><circle cx="25" cy="25" r="23" fill="#000" opacity=".08"/><path d="M10 21h30v21H10Z" fill="#111"/><path d="M8 16h34v10H8Z" fill="#111"/><path d="M25 16v26M10 26h30" stroke="#8e35ff" stroke-width="4"/><path d="M24 16c-10-8-16 0-9 5M26 16c10-8 16 0 9 5" fill="none" stroke="#111" stroke-width="5"/></symbol>
  <symbol id="plus" viewBox="0 0 40 40"><rect x="2" y="2" width="36" height="36" rx="7" fill="#020202"/><path d="M20 10v20M10 20h20" stroke="#fff" stroke-width="6" stroke-linecap="round"/></symbol>
  <symbol id="star" viewBox="0 0 92 92"><path d="M46 5 58 31l28 4-20 20 5 28-25-14-25 14 5-28L6 35l28-4Z" fill="#ffd900" stroke="#050505" stroke-width="5" stroke-linejoin="round"/></symbol>
  <symbol id="staroff" viewBox="0 0 92 92"><path d="M46 5 58 31l28 4-20 20 5 28-25-14-25 14 5-28L6 35l28-4Z" fill="#242424" stroke="#050505" stroke-width="5" stroke-linejoin="round"/></symbol>
  <symbol id="wheel" viewBox="0 0 92 92"><circle cx="46" cy="46" r="42" fill="#111" stroke="#050505" stroke-width="4"/><circle cx="46" cy="46" r="31" fill="#edf6ff" stroke="#88a6c8" stroke-width="4"/><circle cx="46" cy="46" r="8" fill="#111"/><g fill="#6f92bd"><path d="M42 15h8l4 23H38Z"/><path d="M77 42v8l-23 4V38Z"/><path d="M50 77h-8l-4-23h16Z"/><path d="M15 50v-8l23-4v16Z"/><path d="m25 22 6-5 15 18-11 10Z"/><path d="m70 25 5 6-18 15-10-11Z"/><path d="m67 70-6 5-15-18 11-10Z"/><path d="m22 67-5-6 18-15 10 11Z"/></g></symbol>
  <symbol id="phone" viewBox="0 0 92 92"><g transform="rotate(14 46 46)"><rect x="24" y="9" width="44" height="74" rx="7" fill="#111" stroke="#050505" stroke-width="4"/><rect x="29" y="18" width="34" height="52" rx="2" fill="#32d9ff"/><path d="M30 57 63 22v18L39 70H29Z" fill="#ff4eb0" opacity=".9"/><path d="M29 42h34v20H29Z" fill="#caff00" opacity=".75"/><circle cx="46" cy="76" r="3" fill="#fff"/></g></symbol>
  <symbol id="hex" viewBox="0 0 92 92"><circle cx="46" cy="46" r="42" fill="#111"/><path d="M46 12 75 29v34L46 80 17 63V29Z" fill="#eaf4ff" stroke="#91a8bf" stroke-width="4"/><path d="M46 21 66 33v25L46 70 26 58V33Z" fill="none" stroke="#9bb4cf" stroke-width="5"/><path d="M46 21v49M26 33l40 25M66 33 26 58" stroke="#6d86a4" stroke-width="4"/></symbol>
  <symbol id="check" viewBox="0 0 70 70"><circle cx="35" cy="35" r="33" fill="#111"/><path d="m17 36 12 12 25-29" fill="none" stroke="#b9ff00" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</defs>'''


def doc(inner, w=BASE_W, h=BASE_H, vb=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}">\n{defs()}\n{inner}\n</svg>'


def p(x,y,w,h):
    return f'M{x+18} {y}H{x+w-18}L{x+w} {y+18}V{y+h-36}L{x+w-28} {y+h}H{x+18}L{x} {y+h-18}V{y+18}Z'


def corner_marks(x,y,w,h,color='#ff5b00'):
    return f'<path d="M{x+10} {y+6}h18M{x+6} {y+10}v18M{x+w-28} {y+h-6}h18M{x+w-6} {y+h-28}v18" stroke="{color}" stroke-width="2" opacity=".75" fill="none"/>'


def slashes(x,y,count=7,color='#fff',length=13,opacity='.18'):
    return ''.join(f'<path d="M{x+i*7} {y}l-5 {length}" stroke="{color}" stroke-width="2" opacity="{opacity}"/>' for i in range(count))


def main_button(x,y,w,h,fill,label,sub,icon='tri',dark=False,arrow=True):
    fg = '#fff' if dark else '#050505'
    icon_color = '#777' if dark else '#050505'
    clip_id = f'clip_btn_{x}_{y}'
    wedge_w = 82
    wedge_path = f'M{x+w-64} {y+h-37}H{x+w-18}L{x+w} {y+h-56}V{y+h}H{x+w-82}Z'
    action_mark = (f'<use href="#plus" x="{x+w-58}" y="{y+h-46}" width="36" height="36"/>' if dark else f'<path d="M{x+w-36} {y+h-31}l10 8-10 8" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    return (
        f'<g class="ui-button">'
        f'<clipPath id="{clip_id}"><path d="{p(x,y,w,h)}"/></clipPath>'
        f'<path d="{p(x,y,w,h)}" fill="{fill}" stroke="#050505" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="{p(x+4,y+5,w-8,h-10)}" fill="none" stroke="#fff" stroke-width="1.2" opacity=".12"/>'
        f'<g clip-path="url(#{clip_id})"><path class="bolt" d="M{x+w-93} {y+5}h58l-50 66h-58z"/><path class="boltDark" d="M{x+112} {y+21}h130l-12 14H{x+126}z"/><path class="boltDark" d="M{x+w-205} {y+8}h48l-40 48h-46z" opacity=".06"/></g>'
        f'<path d="{wedge_path}" fill="#050505" stroke="#050505" stroke-width="3" stroke-linejoin="round"/>'
        f'<g clip-path="url(#{clip_id})">{slashes(x+w-117,y+h-16,5,"#fff",6,".12")}</g>'
        f'<circle cx="{x+56}" cy="{y+h/2}" r="32" fill="#000" opacity=".075"/>'
        f'<use href="#{icon}" x="{x+31}" y="{y+h/2-24}" width="48" height="48" color="{icon_color}"/>'
        f'<text x="{x+w/2-12}" y="{y+46}" text-anchor="middle" class="label mid" fill="{fg}">{label}</text>'
        f'<text x="{x+w/2-12}" y="{y+71}" text-anchor="middle" class="label tiny" fill="{fg}">{sub}</text>'
        f'{action_mark}'
        f'<path d="M{x+10} {y+6}h12M{x+6} {y+10}v16" stroke="#111" stroke-width="2" opacity=".75" fill="none"/>'
        f'</g>'
    )

def secondary(x,y,w,h,fill,label,icon,light=False):
    fg = '#050505' if light else '#fff'
    clip_id = f'clip_sec_{x}_{y}'
    return f'''<g class="secondary"><clipPath id="{clip_id}"><path d="{p(x,y,w,h)}"/></clipPath><path class="ink" d="{p(x,y,w,h)}" fill="{fill}"/><path fill="url(#diagDark)" d="{p(x,y,w,h)}" clip-path="url(#{clip_id})"/><path class="bolt" d="M{x+w-84} {y+6}h50l-48 70h-58z" clip-path="url(#{clip_id})"/><circle cx="{x+45}" cy="{y+h/2}" r="32" fill="#000" opacity=".08"/><use href="#{icon}" x="{x+20}" y="{y+h/2-25}" width="50" height="50"/><text x="{x+w/2+16}" y="{y+52}" text-anchor="middle" class="label mid" fill="{fg}">{label}</text>{slashes(x+w-24,y+h-20,2,'#111' if light else '#fff',8,'.18')}</g>'''


def resource(x,y,w,h,fill,num,icon,white_end=False):
    end_fill = 'url(#gLight)' if white_end else fill
    text_fg = '#111' if white_end else '#050505'
    clip_id = f'clip_res_{x}_{y}'
    cap_path = f'M{x+w-150} {y}H{x+w-18}L{x+w} {y+18}V{y+h-18}L{x+w-28} {y+h}H{x+w-174}Z'
    return f'''<g class="resource"><clipPath id="{clip_id}"><path d="{p(x+45,y,w-45,h)}"/></clipPath><path class="ink" d="{p(x+45,y,w-45,h)}" fill="url(#gDark)"/><path fill="url(#diagDark)" d="{p(x+45,y,w-45,h)}" clip-path="url(#{clip_id})"/><path class="ink" d="{cap_path}" fill="{end_fill}"/><circle cx="{x+50}" cy="{y+h/2}" r="43" fill="#191919" stroke="#050505" stroke-width="4"/><use href="#{icon}" x="{x+9}" y="{y+h/2-41}" width="82" height="82"/><text x="{x+118}" y="{y+46}" class="label num white">{num}</text><use href="#plus" x="{x+w-235}" y="{y+20}" width="36" height="36"/><text x="{x+w-111}" y="{y+58}" class="label resourceWord" fill="{text_fg}">RESOURCE</text>{slashes(x+w-31,y+h-17,2,'#111',8,'.45')}</g>'''


def list_item(x,y,w,h,fill,grade,title,sub,lvl):
    clip_id = f'clip_list_{x}_{y}'
    cap_path = f'M{x+w-64} {y}H{x+w-18}L{x+w} {y+18}V{y+h-18}L{x+w-28} {y+h}H{x+w-82}Z'
    return f'''<g class="listitem"><clipPath id="{clip_id}"><path d="{p(x,y,w,h)}"/></clipPath><path class="ink" d="{p(x,y,w,h)}" fill="url(#gDark)"/><path fill="url(#diagDark)" d="{p(x,y,w,h)}" clip-path="url(#{clip_id})"/><path d="{cap_path}" fill="{fill}" class="ink"/><circle cx="{x+46}" cy="{y+h/2}" r="36" fill="#111" stroke="{fill}" stroke-width="5"/><text x="{x+46}" y="{y+h/2+13}" text-anchor="middle" class="label big" fill="{fill}">{grade}</text><text x="{x+94}" y="{y+34}" class="label small white">{title}</text><text x="{x+94}" y="{y+58}" class="label tiny muted">{sub}</text><text x="{x+w-128}" y="{y+57}" class="label tiny muted">????</text><text x="{x+w-64}" y="{y+57}" class="label mid white">{lvl}</text><path d="M{x+w-32} {y+22}l8 8-8 8M{x+w-22} {y+22}l8 8-8 8" fill="none" stroke="{fill}" stroke-width="3" stroke-linecap="round"/>{slashes(x+w-126,y+12,11,'#fff',10,'.10')}{corner_marks(x,y,w,h,fill)}</g>'''


labels='''<g id="section_labels" class="label"><text x="49" y="62" class="orangeText mid">01</text><text x="89" y="62" class="small">主按钮</text><text x="550" y="62" class="orangeText mid">02</text><text x="596" y="62" class="small">次要按钮</text><text x="1118" y="62" class="orangeText mid">03</text><text x="1158" y="62" class="small">资源条</text><text x="49" y="450" class="orangeText mid">04</text><text x="89" y="450" class="small">列表项</text><text x="550" y="470" class="orangeText mid">05</text><text x="592" y="470" class="small">标签页</text><text x="550" y="617" class="orangeText mid">06</text><text x="592" y="617" class="small">开关</text><text x="1118" y="470" class="orangeText mid">07</text><text x="1158" y="470" class="small">进度条</text><text x="1118" y="603" class="orangeText mid">08</text><text x="1158" y="603" class="small">星级评价</text><text x="49" y="763" class="orangeText mid">09</text><text x="89" y="763" class="small">图标按钮组</text><text x="860" y="763" class="orangeText mid">10</text><text x="899" y="763" class="small">通知提示条</text></g>'''
main=f'''<g id="main_buttons">{main_button(49,86,440,88,'url(#gOrange)','战斗开始','- START -','tri')}{main_button(49,191,440,88,'url(#gDark)','编队配置','- LINEUP -','people',True)}{main_button(49,296,440,88,'url(#gLime)','代理人培养','- AGENT -','tri')}</g>'''
secondary_group=f'''<g id="secondary_buttons">{secondary(550,94,245,82,'url(#gDark)','返回','back')}{secondary(812,94,245,82,'url(#gDark)','主界面','home')}{secondary(550,200,245,82,'url(#gLight)','重置','reset',True)}{secondary(812,200,245,82,'url(#gLight)','保存','save',True)}{secondary(550,306,245,82,'url(#gCyan)','快速挑战','boltIcon',True)}{secondary(812,306,245,82,'url(#gPurple)','一键领取','gift')}</g>'''
resources=f'''<g id="resource_bars">{resource(1120,94,505,72,'url(#gLight)','1234567','wheel',True)}{resource(1120,200,505,72,'url(#gCyan)','9876 / 120','phone')}{resource(1120,306,505,72,'url(#gPink)','54321','hex')}</g>'''
lists=f'''<g id="list_items">{list_item(49,467,450,76,'#ff6900','S','主线剧情 · 第一章','CHAPTER 01','20')}{list_item(49,550,450,76,'#8d35ff','A','作战任务 · 突袭','MISSION','30')}{list_item(49,633,450,76,'#338cff','B','资源收集 · 实战','RESOURCE','10')}</g>'''
tabs='''<g id="tabs"><path class="ink" d="M568 498H1070l-18 28v30H568l-18-18v-22Z" fill="url(#gDark)"/><path fill="url(#diagDark)" d="M568 498H1070l-18 28v30H568l-18-18v-22Z"/><path class="ink" d="M568 498h106l-20 58H550v-40Z" fill="url(#gOrange)"/><path d="M672 498h334l-15 58H654Z" fill="#1a1a1a" opacity=".65"/><text x="620" y="534" text-anchor="middle" class="label small black">全部</text><path d="M608 545h25" stroke="#111" stroke-width="4"/><text x="720" y="534" text-anchor="middle" class="label small muted">攻击</text><text x="803" y="534" text-anchor="middle" class="label small muted">防御</text><text x="888" y="534" text-anchor="middle" class="label small muted">支援</text><text x="968" y="534" text-anchor="middle" class="label small muted">特殊</text><path d="M1008 514h53l-27 30z" fill="#111"/><path d="M1024 518h20l-7 9v16h-6v-16z" fill="#fff"/></g>'''
switches='''<g id="switches"><rect x="550" y="641" width="148" height="50" rx="25" fill="url(#gLime)" class="ink"/><text x="615" y="674" text-anchor="middle" class="label mid black">ON</text><circle cx="673" cy="666" r="21" fill="#fff" class="ink"/><rect x="734" y="641" width="137" height="50" rx="25" fill="#191919" class="ink"/><text x="822" y="674" text-anchor="middle" class="label mid muted">OFF</text><circle cx="759" cy="666" r="20" fill="#555" class="ink"/><rect x="909" y="641" width="148" height="50" rx="25" fill="url(#gPurple)" class="ink"/><text x="974" y="674" text-anchor="middle" class="label mid white">ON</text><circle cx="1032" cy="666" r="21" fill="#fff" class="ink"/></g>'''
progress='''<g id="progress"><path class="ink" d="M1138 489H1604l20 20v14l-20 20H1138l-18-18v-18Z" fill="url(#gDark)"/><path fill="url(#diagDark)" d="M1138 489H1604l20 20v14l-20 20H1138l-18-18v-18Z"/><rect x="1142" y="503" width="302" height="24" rx="5" fill="url(#gCyan)"/><text x="1530" y="524" class="label mid" fill="#18d6ff">68%</text>{slashes(1588,529,5,'#fff')}</g>'''
rating='''<g id="rating"><use href="#star" x="1131" y="622" width="78" height="78"/><use href="#star" x="1233" y="622" width="78" height="78"/><use href="#star" x="1335" y="622" width="78" height="78"/><use href="#star" x="1437" y="622" width="78" height="78"/><use href="#staroff" x="1539" y="622" width="78" height="78"/></g>'''
icons='''<g id="icon_buttons"><g fill="url(#gDark)" class="ink"><path d="M66 785h65l20 20v60l-20 20H66l-17-17v-66z"/><path d="M178 785h69l20 20v60l-20 20h-69l-17-17v-66z"/><path d="M292 785h69l20 20v60l-20 20h-69l-17-17v-66z"/><path d="M405 785h69l20 20v60l-20 20h-69l-17-17v-66z"/><path d="M519 785h69l20 20v60l-20 20h-69l-17-17v-66z"/><path d="M632 785h75l20 20v60l-20 20h-75l-17-17v-66z"/></g><path fill="url(#diagDark)" d="M49 785h678v100H49z" opacity=".5"/><g fill="#fff"><rect x="79" y="814" width="17" height="17" rx="3" fill="#ff6a00"/><rect x="103" y="814" width="17" height="17" rx="3" fill="#ff6a00"/><rect x="79" y="840" width="17" height="17" rx="3" fill="#ff6a00"/><rect x="103" y="840" width="17" height="17" rx="3" fill="#ff6a00"/><path d="M196 825h45l8 17-10 14h-41l-10-14z"/><circle cx="216" cy="846" r="4" fill="#111"/><circle cx="329" cy="835" r="28" fill="none" stroke="#fff" stroke-width="6"/><path d="M329 804v62M298 835h62" stroke="#fff" stroke-width="5"/><rect x="426" y="815" width="28" height="42" rx="3"/><path d="M434 827h12M434 839h12M434 851h12" stroke="#111" stroke-width="4"/><rect x="538" y="817" width="42" height="35" rx="9"/><circle cx="548" cy="835" r="3" fill="#111"/><circle cx="559" cy="835" r="3" fill="#111"/><circle cx="570" cy="835" r="3" fill="#111"/><path d="M672 813l6 11 13 2-10 9 3 13-12-6-12 6 2-13-10-9 13-2Z"/></g><circle cx="469" cy="799" r="8" fill="#ff4b1f"/><text x="469" y="804" class="label tiny white" text-anchor="middle">!</text></g>'''
toast='''<g id="toast"><path class="ink" d="M878 785H1608l17 17v51l-30 32H878l-18-18v-64Z" fill="url(#gDark)"/><path fill="url(#diagDark)" d="M878 785H1608l17 17v51l-30 32H878l-18-18v-64Z"/><path class="ink" d="M878 785h124l-42 100H878l-18-18v-64Z" fill="url(#gLime)"/><use href="#check" x="890" y="805" width="65" height="65"/><text x="956" y="870" text-anchor="middle" class="label tiny black">- CHECK -</text><text x="1015" y="833" class="label big white">挑战成功</text><text x="1016" y="864" class="label small muted">任务已完成，奖励已发放</text><path class="bolt" d="M1395 794h170l-76 91h-160z"/><circle cx="1522" cy="842" r="50" fill="none" stroke="#b9ff00" stroke-width="12" opacity=".12"/><text x="1586" y="820" class="label mid black">×</text><path class="barcode" d="M1470 862h72"/></g>'''
full = '<rect width="1672" height="941" fill="#fff"/>' + labels + main + secondary_group + resources + lists + tabs + switches + progress + rating + icons + toast
(vector/'redraw.svg').write_text(doc(full), encoding='utf-8')
parts = {
    'main_buttons':(main,49,86,440,298),'secondary_buttons':(secondary_group,550,94,507,294),'resource_bars':(resources,1120,94,505,284),'list_items':(lists,49,467,450,242),'tabs':(tabs,550,498,520,58),'switches':(switches,550,641,507,50),'progress_bar':(progress,1120,489,505,54),'rating_stars':(rating,1131,622,486,78),'icon_buttons':(icons,49,785,678,100),'toast':(toast,860,785,765,100)
}
manifest=[]
for name,(content,x,y,w,h) in parts.items():
    (elements/f'{name}.svg').write_text(doc(content,w,h,f'{x} {y} {w} {h}'), encoding='utf-8')
    manifest.append({'name':name,'file':f'elements/{name}.svg','reference_crop':f'../reference_crops/{name}.png','source_rect':{'x':x,'y':y,'width':w,'height':h},'type':'vector_redraw_optimized'})
(vector/'manifest.json').write_text(json.dumps({'widget':'ui_widget_5','source_image':'../src.png','design_size':{'width':1672,'height':941},'elements':manifest},ensure_ascii=False,indent=2), encoding='utf-8')
(web/'redraw.svg').write_text((vector/'redraw.svg').read_text(encoding='utf-8'), encoding='utf-8')
for f in elements.glob('*.svg'):
    (compare/f.name).write_text(f.read_text(encoding='utf-8'), encoding='utf-8')
print('optimized svg assets')

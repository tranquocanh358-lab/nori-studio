"""Chụp từng thay đổi của trang thật một lần. Không bấm nút liên hệ."""
from pathlib import Path
import json, shutil, sys, hashlib
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[4]
SITE = ROOT/'trang-mau/ladipage/thu'
CACHE = Path(sys.argv[1]).resolve()
J = json.loads((CACHE/'line.json').read_text())
UI = CACHE/'ui'
UI.mkdir(exist_ok=True)
events = [(-1, '')] + [(e['t'], e) for e in J['PHIM']] + [
    (e['t']+.05, e['v']) for e in J['BAM'] if e['v']!='ket']


def serve(route):
    url = route.request.url
    if url.startswith('https://fonts.googleapis.com/'):
        return route.fulfill(path=CACHE/'font'/ (url.split('/')[-1] if url.endswith('ttf') else 'local.css'),
                             headers={'Access-Control-Allow-Origin':'*'})
    if url.startswith('http://localhost/'):
        f = SITE/url.split('/')[-1]
        if f.is_file():
            return route.fulfill(path=f)
    route.abort()


# Toạ độ con trỏ và máy quay không làm thay đổi ảnh DOM.
digest=hashlib.sha256(json.dumps(events,sort_keys=True).encode())
for path in (Path(__file__), SITE/'index.html', *sorted((CACHE/'font').iterdir())):
    digest.update(path.read_bytes())
stamp=CACHE/'ui.sha256'
if (stamp.exists() and stamp.read_text()==digest.hexdigest() and
        (CACHE/'ui.json').exists() and all((UI/f'{i}.png').is_file() for i in range(len(events)))):
    sys.exit(0)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = b.new_page(viewport={'width':390,'height':694}, device_scale_factor=3, reduced_motion='reduce')
    page.route('**/*',serve)
    page.goto('http://localhost/index.html')
    page.add_style_tag(content="""
        html{scrollbar-width:none}
        .nha img,.quang,.bien,.chot{visibility:hidden}
        .canh::after{display:none}
        .ngay .canh::before{background:var(--nen)}
        input{caret-color:transparent}
        *{animation:none!important;transition:none!important}
    """)
    page.evaluate('''async()=>{for(const f of document.fonts) await f.load()}''')
    table = []
    for n,(t,e) in enumerate(sorted(events)):
        data = page.evaluate("""e=>{
            if(typeof e==='object'){
                const input=$(e.o)
                input.value+=e.c
                input.dispatchEvent(new Event('input'))
            } else if(e==='ten'||e==='g2') $(e).focus({preventScroll:true})
            else if(e.startsWith('b')) toi(+e[1])
            else if(e) q('.mau button[value='+e+']').click()
            const {x,y,width,height}=q('.nha').getBoundingClientRect()
            const input=document.activeElement
            let caret=null
            if(input.tagName==='INPUT'){
              const ctx=document.createElement('canvas').getContext('2d')
              ctx.font='600 18px "Be Vietnam Pro"'
              ctx.letterSpacing='-0.187px'
              const r=input.getBoundingClientRect()
              caret=[r.x+16+ctx.measureText(input.value).width,r.y+29]
            }
            return {box:[x,y,width,height],step:b,caret,mau,name:$('b-ten').textContent,
                    sub:$('b-khu').textContent,prices:[$('v-g1').textContent,$('v-g2').textContent]}
        }""",e)
        table.append(dict(data,t=t))
        page.screenshot(full_page=True, path=UI/f'{n}.png',clip=dict(x=0,y=0,width=390,height=1240 if data['step']==4 else 694),
                        animations='disabled',caret='hide')
    b.close()
    assert table[-1]['prices']==['1.100.000đ','2.300.000đ'], table[-1]
    assert len(table)==1+len(J['PHIM'])+len(J['BAM'])-1
    print(len(table),table[-1])
    (CACHE/'ui.json').write_text(json.dumps(table,ensure_ascii=False))
    stamp.write_text(digest.hexdigest())

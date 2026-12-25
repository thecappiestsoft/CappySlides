"""Wspólny test układów ekranu: python tools/test_uklady.py [folder na zrzuty] [układ]. Bez układu sprawdza wszystkie naraz."""
import pathlib, re, subprocess, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; Z = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None; sys.stdout.reconfigure(encoding='utf-8'); N = re.search(r'<title>(\w+)', (R / 'index.html').read_text(encoding='utf-8')).group(1)
if len(sys.argv) < 3:
    if Z: Z.mkdir(parents=True, exist_ok=True)
    P = [subprocess.Popen([sys.executable, '-X', 'utf8', __file__, str(Z or ''), u], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8') for u in ('b', 'a', 'e', 'k', 'waski')]; print(''.join(p.communicate()[0] for p in P)); sys.exit(any(p.returncode for p in P))
Z = Z if sys.argv[1] else None; u = sys.argv[2]; n = zle = 0
def ok(w, o):
    global n, zle; n += 1
    if not w: zle += 1; print('  ✗', u, o)
def rowne(a, b, o): ok(a == b, f'{o}: jest {a!r}, ma być {b!r}')
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge'); w = u == 'waski'; kx = b.new_context(viewport={'width': 390, 'height': 800} if w else {'width': 1366, 'height': 768}, locale='pl-PL', color_scheme='light', has_touch=w); g = kx.new_page(); g.set_default_timeout(6000); BL = []; k = g.keyboard; J = g.evaluate; cz = lambda ms=70: g.wait_for_timeout(ms)
    g.on('pageerror', lambda e: BL.append(str(e))); g.on('console', lambda m: BL.append(m.text) if m.type == 'error' else None); g.goto((R / 'index.html').as_uri()); J('CC.gotowe'); zr = lambda x: Z and g.screenshot(path=Z / f'{u}-{x}.png')
    if w: ok(not g.is_visible('dialog'), 'bez pytania na telefonie')
    else: ok(g.is_visible('dialog'), 'wybór przy pierwszym uruchomieniu'); rowne(J("document.querySelector('[data-u][aria-pressed=true]').dataset.u"), 'a', 'domyślny układ'); g.click(f'[data-u={u}]')
    J("CC.probka&&CC.probka()"); cz(300); rowne(J("document.documentElement.dataset.uk"), 'b' if w else u, 'układ')
    KON = """()=>{const p=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),h=c=>{p.clearRect(0,0,1,1);p.fillStyle=c;p.fillRect(0,0,1,1);const d=p.getImageData(0,0,1,1).data;return [d[0],d[1],d[2],d[3]]},hx=a=>'#'+a.slice(0,3).map(v=>v.toString(16).padStart(2,'0')).join(''),W=[];for(const e of document.querySelectorAll('body *')){if(!e.offsetParent||e.closest('.sr,:disabled,option,.slajd,.bezkontrastu'))continue;if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;const s=getComputedStyle(e),f=h(s.color);if(f[3]===0)continue;let t=e,b=[0,0,0,0];while(t&&b[3]<255){b=h(getComputedStyle(t).backgroundColor);if(b[3]<255&&getComputedStyle(t).backgroundImage!=='none')break;t=t.parentElement}if(!b[3]||b[3]<255)continue;const k=CC.kontrast(hx(f),hx(b));if(k<4.5)W.push([e.id||e.className||e.tagName,e.textContent.slice(0,20),+k.toFixed(2)])}return W}"""
    WID = "[document.documentElement.scrollWidth<=innerWidth,document.documentElement.scrollHeight<=innerHeight,(t=>t>=0&&t<=6)(document.getElementById('gora').getBoundingClientRect().top),document.getElementById('dol').getBoundingClientRect().bottom<=innerHeight+1]"
    MA = "[...document.querySelectorAll('#gora button,#gora input,#karty button,#pas button,#pop button,#pop input,#dol button,#dol select,#dol a,#srodek button')].filter(e=>e.offsetParent&&(e.offsetWidth<24||e.offsetHeight<24||!(e.getAttribute('aria-label')||e.textContent.trim()||e.labels&&e.labels.length))).map(e=>e.outerHTML.slice(0,90))"
    jest = set(['cofnij', 'ponow', 'skroty', 'motyw']); ZB = "[...document.querySelectorAll('#pas [data-p],#pop [data-p]')].map(e=>e.dataset.p)"
    def zbierz(o): cz(40); jest.update(J(ZB)); rowne(J(KON), [], 'kontrast ' + o); rowne(J(MA), [], 'rozmiar i nazwy ' + o); rowne(J("[...document.querySelectorAll('#pop button:not(.barwy *)')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)"), [], 'napisy ' + o); q = J("(e=>e.hidden?null:(r=>[r.left,r.top,r.right,r.bottom])(e.getBoundingClientRect()))(document.getElementById('pop'))"); ok(not q or q[0] >= 0 and q[1] >= 0 and q[2] <= g.viewport_size['width'] and q[3] <= g.viewport_size['height'] + 1, f'okienko na ekranie {o}: {q}')
    ME = J('CC.pol.MENU.map(m=>m.id)')
    for m in ('jasny', 'ciemny'):
        rowne(J(WID), [True] * 4, 'nic nie wystaje'); zbierz(m)
        if u in ('b', 'waski'): g.click('#wszystkie'); [(g.click(f'#pop [data-z={x}]'), zbierz(x + ' ' + m), zr(f'{x}-{m}')) for x in ME]; k.press('Escape')
        elif u != 'e': [(g.click(f'#slowa [data-m={x}]'), zbierz(x + ' ' + m), zr(f'{x}-{m}')) for x in ME]; k.press('Escape')
        for x in J("CC.pol.WSTAZKA.map(k=>k.id)") if u == 'e' else [None]:
            if x: g.click(f'#k-{x}'); zbierz(f'karta {x} {m}'); zr(f'{x}-{m}'); ok(J("(e=>e.scrollWidth<=e.clientWidth)(document.getElementById('pas'))"), 'karta mieści się: ' + x)
            for y in J("[...document.querySelectorAll('#pas [data-pop]')].map(e=>e.dataset.pop)"): g.click(f'#pas [data-pop={y}]'); zbierz(f'lista {y} {m}'); k.press('Escape')
        if u == 'e': g.click(f'#karty [data-m={ME[0]}]'); zbierz('plik ' + m); k.press('Escape')
        zr(m); g.click('#motyw')
    rowne(sorted(set(J("Object.keys(CC.pol.D)")) - jest), [], 'każde polecenie jest w układzie')
    if u in ('a', 'k'): rowne(J("(e=>e.scrollWidth<=e.clientWidth)(document.getElementById('pas'))"), True, 'pasek mieści się w oknie')
    ok(J("(e=>{const r=e.getBoundingClientRect();return e.href==='https://cappysoft.pl/'&&r.height>=24&&r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight})(document.querySelector('#dol .stopka'))"), 'stopka')
    k.press('F6'); cz(); ok(J("!!document.activeElement.closest('#app')"), 'F6 przenosi')
    for sz, wy in ((320, 640), (640, 380), (390, 800)) if w else ((1100, 700), (794, 674), (620, 760)) if u == 'a' else ((1000, 700),):
        g.set_viewport_size({'width': sz, 'height': wy}); cz(250); s = J("(e=>[e.clientWidth,e.clientHeight])(document.getElementById('srodek'))"); ok(all(J(WID)) and s[0] > 250 and s[1] > 110, f'okno {sz}×{wy}: {J(WID)} {s}'); zr(f'{sz}')
        if u == 'a':
            rowne([J("(e=>e.scrollWidth<=e.clientWidth)(document.getElementById('pas'))"), J("(e=>e.scrollWidth<=e.clientWidth)(document.getElementById('gora'))"), J("(e=>e.scrollWidth<=e.clientWidth)(document.getElementById('dol'))")], [True] * 3, f'okno {sz}')
        if u == 'a':
            for x in ME: g.click(f'#slowa [data-m={x}]'); cz(40); q = J("(m=>{const p=document.getElementById('pop'),a=p.getBoundingClientRect(),b=document.querySelector(`#slowa [data-m=${m}]`).getBoundingClientRect();return [Math.round(a.top-b.bottom),p.scrollHeight-p.clientHeight,a.right<=innerWidth]})", x); ok(0 <= q[0] <= 8 and q[1] <= 1 and q[2], f'menu {x} bez przewijania, {sz}: {q}'); zr(f'{sz}-{x}'); k.press('Escape')
    g.click('#jezyk'); cz(200); ok(J("document.documentElement.lang") == 'en' and not J("/[ąćęłńóśźż]/i.test(document.getElementById('gora').innerText+document.getElementById('pas').innerText+document.getElementById('dol').innerText)"), 'angielski'); rowne(BL, [], 'błędy w konsoli'); b.close()
print('BŁĘDY:' if zle else 'OK:', N, u, zle or '', n, 'sprawdzeń'); sys.exit(1 if zle else 0)

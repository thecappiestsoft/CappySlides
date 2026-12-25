"""PPTX: zapis z aplikacji → python-pptx, LibreOffice (PDF i PPTX) → ponowny odczyt. python tools/test_pptx.py [folder na wyniki]"""
import base64, concurrent.futures as cf, json, pathlib, re, subprocess, sys, tempfile, zipfile
from lxml import etree
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; Z = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(tempfile.mkdtemp()); Z.mkdir(parents=True, exist_ok=True); sys.stdout.reconfigure(encoding='utf-8'); n = zle = 0
def ok(w, o):
    global n, zle; n += 1
    if not w: zle += 1; print('  ✗', o)
def rowne(a, b, o): ok(a == b, f'{o}: jest {a!r}, ma być {b!r}')
SO = r'C:\Program Files\LibreOffice\program\soffice.exe'
def lo(plik, f, kat): kat.mkdir(exist_ok=True); subprocess.run([SO, f'-env:UserInstallation={(Z / ("prof" + f)).as_uri()}', '--headless', '--convert-to', f, '--outdir', str(kat), str(plik)], capture_output=True, timeout=150); return next(kat.glob('*.' + f), None)
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge'); kx = b.new_context(viewport={'width': 1366, 'height': 768}, locale='pl-PL'); kx.add_init_script("localStorage['cappyslides-uklad']='a'"); g = kx.new_page(); BL = []; g.on('pageerror', lambda e: BL.append(str(e))); g.goto((R / 'index.html').as_uri()); g.evaluate('CC.gotowe'); g.add_script_tag(path=str(R / 'tools/wzor.js')); B64 = "async b=>{const u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}"
    a = Z / 'wzor.pptx'; a.write_bytes(base64.b64decode(g.evaluate(f"wzor().then(async P=>{{CC.ap.P=P;CC.ap.R.poOtwarciu('wzór');window.WZ=JSON.parse(JSON.stringify(P));return ({B64})(await CC.pptx.zapisz(P,'wzór'))}})")))
    # XML poprawny, wszystkie powiązania istnieją, każda część ma typ
    z = zipfile.ZipFile(a); N = set(z.namelist()); ct = etree.fromstring(z.read('[Content_Types].xml')); typy = {e.get('PartName')[1:] for e in ct if e.tag.endswith('Override')}; rozs = {e.get('Extension') for e in ct if e.tag.endswith('Default')}
    for x in N:
        if x.endswith(('.xml', '.rels')): etree.fromstring(z.read(x))
        ok(x == '[Content_Types].xml' or x in typy or x.rsplit('.')[-1] in rozs, 'typ części ' + x)
        if x.endswith('.rels'):
            kat = pathlib.PurePosixPath(x).parent.parent
            for e in etree.fromstring(z.read(x)):
                if e.get('TargetMode') != 'External': c = []; [c.pop() if s == '..' else c.append(s) for s in (str(kat / e.get('Target'))).split('/') if s != '.']; ok('/'.join(c) in N, f'{x} → {e.get("Target")}')
    ok(typy <= N, f'typy bez części: {typy - N}')
    for x in N:
        if re.match(r'ppt/slides/slide\d+\.xml', x): I = [e.get('id') for e in etree.fromstring(z.read(x)).iter('{*}cNvPr')]; rowne(len(I), len(set(I)), 'identyfikatory ' + x)
    from pptx import Presentation
    T = Presentation(str(a)); S = list(T.slides); rowne(len(S), 10, 'slajdy'); rowne(S[0].shapes.title.text, 'Zażółć gęślą jaźń & <test>', 'tytuł'); rowne(S[0].notes_slide.notes_text_frame.text, 'Pierwsza linia\nDruga <linia>', 'notatki'); rowne([s.slide_layout.name for s in S][:4], ['Slajd tytułowy', 'Tytuł i treść', 'Tylko tytuł', 'Tekst i obraz'], 'układy'); rowne(len(T.slide_layouts), 10, 'liczba układów')
    r = [r for q in S[1].placeholders[1].text_frame.paragraphs for r in q.runs]; rowne([x.text for x in r if x.font.bold], ['gruby'], 'pogrubienie'); rowne([x.hyperlink.address for x in r if x.hyperlink.address], ['https://cappysoft.pl/'], 'link'); rowne([s.chart.chart_type.name for q in S[4:8] for s in q.shapes if s.has_chart], ['COLUMN_CLUSTERED', 'BAR_CLUSTERED', 'LINE_MARKERS', 'PIE'], 'wykresy'); w = [s for s in S[4].shapes if s.has_chart][0].chart; rowne([(s.name, list(s.values)) for s in w.plots[0].series], [('Klasa A', [12, 7.5, 9]), ('Klasa B', [5, None, 11])], 'dane wykresu')
    import io, openpyxl; e = openpyxl.load_workbook(io.BytesIO(w.part.chart_workbook.xlsx_part.blob)); rowne([[c.value for c in r] for r in e.active.iter_rows()][:2], [['', 'Klasa A', 'Klasa B'], ['Pn', 12, 5]], 'arkusz w wykresie'); rowne([[c.text for c in r.cells] for s in S[8].shapes if s.has_table for r in s.table.rows], [['Imię', 'Punkty'], ['Ola', '12'], ['Żaneta & Jan', '9,5']], 'tabela'); rowne([s._element.nvPicPr.cNvPr.get('descr') for s in S[3].shapes if s.shape_type == 13], ['Żółte koło na zielonym tle'], 'opis obrazu')
    CZ = f"async([s,n])=>{{const b=Uint8Array.from(atob(s),c=>c.charCodeAt(0));const r=await CC.pptx.wczytaj(b);return {{p:r.p,u:r.uwagi}}}}"; czyt = lambda f: g.evaluate(CZ, [base64.b64encode(pathlib.Path(f).read_bytes()).decode(), ''])
    def skrot(P): return [dict(uk=s['uk'], not_=s.get('not', ''), ukryty=s.get('ukryty', 0), krok=s.get('krok', 0), el=[(e['t'], e.get('ks') or '', e.get('rola') or '', round(e['x'] / 3), round(e['y'] / 3), round(e['w'] / 3), '\n'.join(''.join(f['s'] for f in q['f']) for q in e.get('ak') or [])) for e in s['el'] if e['t'] != 'tekst' or any(q['f'] for q in e['ak'])]) for s in P['sl']]
    W = g.evaluate('WZ'); q = czyt(a); rowne(q['u'], [], 'uwagi po własnym pliku'); [rowne(y, x, f'slajd {i + 1} po odczycie') for i, (x, y) in enumerate(zip(skrot(W), skrot(q['p'])))]; rowne([q['p']['motyw'], q['p']['nr'], q['p'].get('wm')], ['kapibara', 1, None], 'motyw'); f = lambda P: [(x['s'], x.get('b', 0), x.get('i', 0), x.get('u', 0), x.get('g', ''), x.get('k', ''), x.get('z', ''), x.get('h', '')) for a in P['sl'][1]['el'][1]['ak'] for x in a['f']]; rowne(f(q['p']), f(W), 'formatowanie'); rowne([(a.get('p'), a.get('l', 0)) for a in q['p']['sl'][1]['el'][1]['ak']], [('pkt', 0), ('pkt', 1), ('nr', 0), ('nr', 0)], 'listy'); rowne([e.get('d') for s in q['p']['sl'][4:8] for e in s['el'] if e['t'] == 'wykres'], [e.get('d') for s in W['sl'][4:8] for e in s['el'] if e['t'] == 'wykres'], 'dane po odczycie'); rowne([s.get('tlo') for s in q['p']['sl']], [s.get('tlo') for s in W['sl']], 'tła'); rowne([e.get('f') for e in q['p']['sl'][2]['el'][1:13]], [e.get('f') for e in W['sl'][2]['el'][1:13]], 'barwy motywu'); rowne([q['p']['sl'][i].get('przej', q['p']['przej']) for i in (0, 3)], ['fade', 'push'], 'przejścia')
    with cf.ThreadPoolExecutor(3) as ex: pdf, px, odp = ex.map(lambda f: lo(a, f, Z / ('lo' + f)), ('pdf', 'pptx', 'odp'))
    ok(pdf and pdf.stat().st_size > 5000, 'LibreOffice otwiera plik'); q = czyt(px); rowne(len(q['p']['sl']), 10, 'slajdy po LibreOffice'); rowne(S[0].shapes.title.text, next((''.join(f['s'] for f in e['ak'][0]['f']) for e in q['p']['sl'][0]['el'] if e.get('rola') == 'tytul'), None), 'tytuł po LibreOffice'); rowne([s['not'] for s in q['p']['sl']][0], 'Pierwsza linia\nDruga <linia>', 'notatki po LibreOffice'); rowne([sum(e['t'] == t for s in q['p']['sl'] for e in s['el']) for t in ('wykres', 'tabela', 'obraz')], [4, 1, 1], 'obiekty po LibreOffice'); print('  uwagi po LibreOffice:', q['u'])
    # plik z domyślnego szablonu python-pptx: obce układy, dziedziczone położenie
    T = Presentation(); s = T.slides.add_slide(T.slide_layouts[1]); s.shapes.title.text = 'Obcy tytuł'; s.placeholders[1].text = 'Pierwszy\nDrugi'; from pptx.util import Inches as I; s = T.slides.add_slide(T.slide_layouts[5]); s.shapes.title.text = 'Grupa'; gr = s.shapes.add_group_shape(); [gr.shapes.add_shape(1, I(1 + i * 2), I(2), I(1.5), I(1)) for i in range(2)]; T.save(Z / 'obcy.pptx'); q = czyt(Z / 'obcy.pptx'); rowne([q['p']['h'], [len(s['el']) for s in q['p']['sl']], [e['ak'][0]['f'][0]['s'] for e in q['p']['sl'][0]['el']]], [960, [2, 3], ['Obcy tytuł', 'Pierwszy']], 'obcy plik'); e = q['p']['sl'][0]['el'][0]; ok(e['w'] > 900 and e['rz'] > 40 and q['p']['sl'][0]['el'][1]['ak'][0].get('p') == 'pkt', f'dziedziczenie z układu {e}')
    KOM = "async s=>{try{await CC.pptx.wczytaj(Uint8Array.from(atob(s),c=>c.charCodeAt(0)));return 'otwarty'}catch(e){return e.message}}"; c = a.read_bytes(); rowne([g.evaluate(KOM, base64.b64encode(x).decode()) for x in (c[:len(c) // 2], b'PK\x03\x04' + b'\0' * 50)], ['Ten plik jest uszkodzony albo niepełny.'] * 2, 'uszkodzone pliki')
    # obrazki obu wersji do porównania okiem
    if len(sys.argv) > 1:
        import pypdfium2, PIL.Image as PI; d = pypdfium2.PdfDocument(str(pdf)); L = [d[i].render(scale=.62).to_pil() for i in range(len(d))]; A = []
        g.evaluate("(()=>{CC.ap.P=WZ;CC.ap.R.poOtwarciu('w')})()")
        for i in range(len(L)): g.evaluate(f"document.body.insertAdjacentHTML('beforeend','<div id=TT style=\"position:fixed;left:0;top:0;z-index:99\"></div>');TT.innerHTML=CC.sl.html(CC.ap.P,CC.ap.P.sl[{i}],{i})"); g.locator('#TT').screenshot(path=Z / 't.png'); g.evaluate('TT.remove()'); A.append(PI.open(Z / 't.png').convert('RGB').resize(L[0].size))
        w, h = L[0].size; K = PI.new('RGB', (w * 2, h * len(L))); [(K.paste(x, (0, i * h)), K.paste(y, (w, i * h))) for i, (x, y) in enumerate(zip(A, L))]; K.crop((0, 0, w * 2, h * 5)).save(Z / 'por1.png'); K.crop((0, h * 5, w * 2, h * len(L))).save(Z / 'por2.png')
    rowne(BL, [], 'błędy strony'); b.close()
print('BŁĘDY:' if zle else 'OK:', zle or '', n, 'sprawdzeń PPTX'); sys.exit(1 if zle else 0)

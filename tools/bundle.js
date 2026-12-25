/* Składa aplikację w jeden plik HTML: node tools/bundle.js → dist/<nazwa folderu>.html */
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'), N = /<title>(\w+)/.exec(fs.readFileSync(path.join(R, 'index.html'), 'utf8'))[1], cz = f => fs.readFileSync(path.join(R, f), 'utf8');
const ikona = 'data:image/svg+xml;base64,' + Buffer.from(cz('icon.svg')).toString('base64');
const h = cz('index.html').replace(/<link rel="stylesheet" href="([^"]+)">/g, (_, f) => `<style>\n${cz(f)}</style>`).replace(/<script src="([^"]+)"><\/script>/g, (_, f) => `<script>\n${cz(f).replace(/<\/script/gi, '<\\/script')}</script>`).replace(/(href|src)="icon\.svg"/g, (_, a) => `${a}="${ikona}"`);
if (/(?:src|href)="(?!data:|https:\/\/cappysoft\.pl")/.test(h.replace(/<script>[\s\S]*?<\/script>/g, ''))) throw new Error('Został odnośnik do osobnego pliku.');
fs.mkdirSync(path.join(R, 'dist'), { recursive: true }); fs.writeFileSync(path.join(R, `dist/${N}.html`), h); console.log(`dist/${N}.html`, Math.round(h.length / 1024) + ' kB');

// Confere se toda chave de texto usada no código, t('…'), existe no dicionário nos dois idiomas. Uso: node testes/textos.mjs
import fs from 'fs';
import { t, setLang } from '../js/jogo/i18n.js';
globalThis.document = { documentElement: {} };
const usadas = new Map(), dir = new URL('../js/jogo/', import.meta.url);
for (const f of fs.readdirSync(dir)) for (const m of fs.readFileSync(new URL(f, dir), 'utf8').matchAll(/\bt\('(\w+)'|quem\w+(?=')/g)) usadas.set(m[1] || m[0], f);
let falhas = 0;
for (const l of ['pt', 'en']) { setLang(l); for (const [k, f] of usadas) if (t(k) === k) { falhas++; console.log(`✗ falta ${k} (${l}), usada em ${f}`); } }
// resultado guardado de série real tem de dizer que é real: sem `serie`, a bancada escreveria "dados fictícios"
const J = JSON.parse(fs.readFileSync(new URL('../conteudo/jogo.json', import.meta.url)));
for (const d of J.projeto.decisoes) if (/^voos/.test(d.lab?.fixos?.tab || '') && d.lab.fixos.serie !== 'voos') { falhas++; console.log(`✗ projeto, ${d.tema.pt}: falta dizer que os dados são reais`); }
console.log(falhas ? `${falhas} textos faltando` : `textos ok: ${usadas.size} chaves`);
process.exit(falhas ? 1 : 0);

// Confere os exercícios que dependem de conta: bancada, cortina, desenho e disco. A solução escrita precisa cumprir o que se pede, com os números de verdade.
// Uso: node ferramentas/conferir_bancadas.mjs [--ver]
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { S } from './bancadas_node.mjs';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), C = JSON.parse(fs.readFileSync(path.join(R, 'conteudo/jogo.json'), 'utf8'));
const falhas = [], n = { bancada: 0, cortina: 0, desenhar: 0, disco: 0, grafico: 0 }, ver = process.argv.includes('--ver');
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9, media = a => a.reduce((x, y) => x + y, 0) / a.length;
const T = {
  bancada(onde, ex) {
    const ids = ex.campos.map(c => c.id), visto = {}; let u;
    for (const v0 of ex.solucao) {
      const v = { ...Object.fromEntries(ex.campos.map(c => [c.id, c.ini])), ...v0 };
      for (const c of ex.campos) { if (!c.ops.some(o => o.v === v[c.id])) falhas.push(`${onde}: ${c.id}=${v[c.id]} não existe`); (visto[c.id] ||= new Set()).add(v[c.id]); }
      u = S.experimento(ex.lab, { ...ex.fixos, ...v }); if (ver) console.log(onde, JSON.stringify(v), Object.entries(u).filter(x => typeof x[1] === 'number').map(([k, x]) => `${k}=${x.toFixed(3)}`).join(' '));
      for (const k of ex.colunas) if (!Number.isFinite(u[k])) falhas.push(`${onde}: coluna ${k} sem número`);
    }
    if (Object.keys(ex.solucao[0]).some(k => !ids.includes(k))) falhas.push(`${onde}: campo desconhecido na solução`);
    for (const m of ex.metas) if (!cumpre(u, m)) falhas.push(`${onde}: a solução não cumpre ${m.m} ${m.op} ${m.x} (deu ${u[m.m]})`);
    for (const [k, vs] of Object.entries(ex.cobrir || {})) for (const x of vs) if (!visto[k]?.has(x)) falhas.push(`${onde}: a solução não passa por ${k}=${x}`);
    // toda combinação que a pessoa pode escolher precisa dar resultado
    const todas = ex.campos.reduce((a, c) => a.flatMap(x => c.ops.map(o => ({ ...x, [c.id]: o.v }))), [{}]); let cabem = 0;
    for (const v of todas) { try { const r = S.experimento(ex.lab, { ...ex.fixos, ...v }); if (ex.metas.length && ex.metas.every(m => cumpre(r, m))) cabem++; } catch (e) { falhas.push(`${onde}: ${e.message}`); } }
    if (ver && ex.metas.length) console.log(`   ${cabem} de ${todas.length} configurações cumprem as metas`);
    if (ex.metas.length && cabem === todas.length) falhas.push(`${onde}: qualquer configuração cumpre as metas`);
    if (ex.solucao.length > 9) falhas.push(`${onde}: mais rodadas do que o caderno guarda`);
    if (ex.prever && !ex.prever.ops[ex.prever.certa]) falhas.push(`${onde}: previsão sem certa`);
  },
  cortina(onde, ex) {
    const os = S.cortes(S.serie(ex.serie).y.length - (ex.pula || 0), ex.h, ex.cortes, ex.passo), y = S.serie(ex.serie).y, m = ex.m ?? S.serie(ex.serie).m;
    const er = ex.metodos.map(k => media(os.map(o => S.medir(y.slice(o, o + ex.h), S.prever(k.metodo, y.slice(0, o), ex.h, { m, ...k })).mae)));
    if (ver) console.log(onde, er.map(x => x.toFixed(2)).join(' × ')); if (er.indexOf(Math.min(...er)) !== ex.certa) falhas.push(`${onde}: quem vence não é o método ${ex.certa} (${er.join(', ')})`);
  },
  desenhar(onde, ex) {
    const s = S.serie(ex.serie), m = ex.m ?? s.m; for (const o of S.cortes(s.y.length, ex.h, ex.cortes, ex.passo)) { const e = S.medir(s.y.slice(o, o + ex.h), S.prever(ex.ref || 'sazonal', s.y.slice(0, o), ex.h, { m })).mae; if (ver) console.log(onde, o, e.toFixed(2)); if (e > ex.max * .9) falhas.push(`${onde}: na data ${o} nem o palpite simples cumpre (${e})`); }
  },
  disco(onde, ex) { const f = k => S.forca(S.serie(ex.serie).y, k), c = f(ex.certo); if (ver) console.log(onde, c.toFixed(2)); for (let k = ex.min; k <= ex.max; k++) if (k % ex.certo && f(k) >= c - .05) falhas.push(`${onde}: ${k} encaixa tanto quanto ${ex.certo}`); },
};
const passar = (onde, ex) => { if (T[ex.tipo]) { n[ex.tipo]++; T[ex.tipo](onde, ex); } for (const c of ex.contexto || []) if (c.tipo === 'grafico') { n.grafico++; if (c.serie) S.serie(c.serie); } };
for (const m of Object.values(C.missoes)) [...m.etapas, m.transf, ...m.revisao].forEach((e, i) => passar(`${m.id}.${i + 1}`, e));
(C.projeto?.decisoes || []).forEach((d, i) => d.lab && passar(`projeto.${i + 1}`, d.lab));
console.log(Object.entries(n).map(([k, v]) => `${v} ${k}`).join(', '));
if (falhas.length) { console.log('FALHOU:\n  ' + falhas.join('\n  ')); process.exit(1); }
console.log('ok: todo exercício de conta tem solução, com os números de verdade');

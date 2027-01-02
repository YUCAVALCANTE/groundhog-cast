// Groundhog.cast: ler a série que a pessoa cola ou abre na oficina. Só contas, sem tela: testes/textos.mjs roda isto no Node.
// Nada é adivinhado em silêncio: o que foi decidido (separador, decimal, ordem, buraco) volta em `avisos`, e a tela mostra as primeiras linhas lidas.
const FALTA = /^(|n\/?[ad]|#n\/?[ad]|nan|null|none|nulo|vazio|[-–—?.])$/i;
const MES = { jan: 1, feb: 2, fev: 2, mar: 3, apr: 4, abr: 4, may: 5, mai: 5, jun: 6, jul: 7, aug: 8, ago: 8, sep: 9, set: 9, oct: 10, out: 10, nov: 11, dec: 12, dez: 12 };
const limpo = x => x.replace(/^"([\s\S]*)"$/, '$1').replace(/""/g, '"').trim();
const semMoeda = x => x.replace(/[\s\u00a0\u202f]|R\$|US\$|[$€£%]|\b(BRL|USD|EUR|GBP)|(BRL|USD|EUR|GBP)\b/gi, '').replace(/[−–](?=[\d.,])/, '-');
const pareceNumero = x => /^[-+]?[\d.,]*\d[\d.,]*(e[-+]?\d+)?$/i.test(semMoeda(x));
function partir(l, sep) { // respeita as aspas: "1.234,5" é uma casa só
  if (!sep) return [limpo(l)]; if (sep === ' ') return l.split(/\s+/).map(limpo);
  const o = []; let a = '', dentro = false; for (const c of l) { if (c === '"') dentro = !dentro; if (c === sep && !dentro) { o.push(a); a = ''; } else a += c; } o.push(a); return o.map(x => limpo(x.trim()));
}
const maioria = (a, f) => a.filter(f).length > a.length / 2;

// Devolve o separador e, quando a vírgula pode ser as duas coisas, `duvida`: a tela avisa e deixa a pessoa trocar.
function separador(ls, pedido) {
  if (maioria(ls, l => l.includes(';'))) return { sep: ';' }; if (maioria(ls, l => l.includes('\t'))) return { sep: '\t' };
  const cab = partir(ls[0], ','), temCab = ls.length > 1 && cab.every(x => !pareceNumero(x) && !lerData(x, false) && !lerData(x, true)), corpo = temCab ? ls.slice(1) : ls, com = corpo.filter(l => l.includes(','));
  if (com.length > corpo.length / 2) {
    const P = com.map(l => partir(l, ',')).filter(p => p.length > 1); if (!P.length) return { sep: null }; const dois = P.every(p => p.length === 2); if (pedido && dois) return { sep: pedido === 2 ? ',' : null, duvida: true };
    const um = P.map(p => p[0]), inteiro = um.every(x => /^\d+$/.test(x)), conta = inteiro && um.every((x, i) => i ? +x === +um[i - 1] + 1 : +x < 2 || +x > 1499 && +x < 2100);
    if (temCab && cab.length > 1) return { sep: ',', duvida: dois && inteiro && !conta && P.every(p => /^\d+$/.test(p[1])) }; // "id,valor" e ",y" mandam no resto
    const so = f => com.every(l => f.test(limpo(l))); // a linha inteira é um número só: moeda, porcentagem, milhar com decimal
    if (so(/^[-−–]?\s*(R\$|US\$|[$€£]|BRL|USD|EUR|GBP)\s*[-−–]?\d[\d.,\s\u00a0]*$/i) || so(/^[-−–]?\d[\d.,]*\s*(%|€|BRL|USD|EUR|GBP)$/i) || so(/^[-−–]?\d{1,3}(\.\d{3})*,\d+$/) && com.some(l => l.includes('.'))) return { sep: null };
    const sobe = dois && inteiro && um.length > 2 && um.every((x, i) => !i || +x === +um[i - 1] + 1), nomeNum = dois && um.every(x => /[a-z]\W*\d+$/i.test(x) && !lerData(x, false)); // ambíguo: a tela pergunta
    if (conta) return { sep: ',', duvida: dois && P.every(p => /^\d+$/.test(p[1])) };
    if (!so(/^-?\d{1,3}(,\d{3})+(\.\d+)?$/) && (maioria(P, p => p.length > 2) || maioria(um, x => !/^-?\d+$/.test(x)))) return { sep: ',', duvida: nomeNum };
    if (sobe) return { sep: null, duvida: true };
  }
  return { sep: maioria(ls, l => /^\d{1,4}[-/.]\d{1,2}([-/.]\d{1,4})?\s+\S+$/.test(l)) ? ' ' : null };
}
// o formato vale para a coluna inteira: "1.234" só é mil se todas as linhas com ponto tiverem essa cara
function formato(cs, en) {
  const v = cs.map(semMoeda).filter(x => /[.,]/.test(x)), p = v.filter(x => x.includes('.')), c = v.filter(x => x.includes(','));
  const ambos = v.find(x => x.includes('.') && x.includes(',')); if (ambos) return { dec: ambos.lastIndexOf(',') > ambos.lastIndexOf('.') ? ',' : '.' };
  if (p.length && c.length) return { erro: 'mistura' };
  if (c.length) { const mil = c.every(x => /^-?[1-9]\d{0,2}(,\d{3})+$/.test(x)); return mil && (en || c.some(x => x.split(',').length > 2)) ? { dec: '.', mil: c[0] } : { dec: ',', ...(mil ? { duvida: c[0] } : {}) }; }
  if (p.length) { const mil = p.every(x => /^-?[1-9]\d{0,2}(\.\d{3})+$/.test(x)); return mil && (!en || p.some(x => x.split('.').length > 2)) ? { dec: ',', mil: p[0] } : { dec: '.', ...(mil ? { duvida: p[0] } : {}) }; }
  return { dec: '.' };
}
const valorDe = (x, dec) => { let v = semMoeda(x); v = dec === ',' ? v.replace(/\./g, '').replace(',', '.') : v.replace(/,/g, ''); return /^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(v) ? Number(v) : NaN; };

// ---------- datas ----------
const utc = (a, m, d = 1, h = 0, mi = 0) => { const t = Date.UTC(a, m - 1, d, h, mi), x = new Date(t); return m >= 1 && m <= 12 && x.getUTCDate() === d && x.getUTCMonth() === m - 1 && h < 24 && mi < 60 ? t : NaN; };
const seculo = a => a < 100 ? a + (a < 70 ? 2000 : 1900) : a;
function lerData(x, mdy) {
  let m = /^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})(?:[T ](\d{1,2}):(\d{2})(?::\d{2}(?:\.\d+)?)?Z?)?$/.exec(x); if (m) return { t: utc(+m[1], +m[2], +m[3], +(m[4] || 0), +(m[5] || 0)), g: m[4] != null ? 'H' : 'D' };
  m = /^(\d{1,2})[-/.](\d{1,2})[-/.](\d{4}|\d{2})(?:[T ](\d{1,2}):(\d{2})(?::\d{2})?)?$/.exec(x); if (m) { const [d, e] = mdy ? [+m[2], +m[1]] : [+m[1], +m[2]]; return { t: utc(seculo(+m[3]), e, d, +(m[4] || 0), +(m[5] || 0)), g: m[4] != null ? 'H' : 'D' }; }
  m = /^(\d{4})[-/.](\d{1,2})$/.exec(x); if (m) return { t: utc(+m[1], +m[2]), g: 'M' };
  m = /^(\d{1,2})[-/.](\d{4})$/.exec(x); if (m) return { t: utc(+m[2], +m[1]), g: 'M' };
  m = /^([a-zç]{3})[a-zç]*\.?(?:[-/ ]| de )(\d{4}|\d{2})$/i.exec(x); if (m && MES[m[1].toLowerCase()]) return { t: utc(seculo(+m[2]), MES[m[1].toLowerCase()]), g: 'M' };
  m = /^(1[5-9]\d\d|20\d\d)$/.exec(x); if (m) return { t: utc(+m[1], 1), g: 'A' };
  return null;
}
function lerDatas(rs, en) {
  const bar = rs.map(x => /^(\d{1,2})[-/.](\d{1,2})[-/.]\d{2,4}/.exec(x)).filter(Boolean), mdy = bar.some(m => +m[2] > 12) || en && !bar.some(m => +m[1] > 12);
  const d = rs.map(x => lerData(x, mdy)); return { d, mdy: bar.length ? mdy : null };
}
const DIA = 864e5, iso = (t, g) => new Date(t).toISOString().slice(0, { A: 4, M: 7, D: 10, H: 16 }[g]);

export function lerSerie(txt, { en = false, coluna = null, virgula = null } = {}) {
  let ls = String(txt).replace(/^\ufeff/, '').replace(/[−–](?=[\d.,])/g, '-').split(/\r\n|\n|\r/).map((l, i) => ({ n: i + 1, l: l.trim() })).filter(x => !/^[\s;,"]*$/.test(x.l));
  if (!ls.length) return { erro: 'curta' }; if (ls.length > 5001) return { erro: 'longa' };
  const avisos = [], { sep, duvida } = separador(ls.map(x => x.l), virgula); if (duvida) avisos.push({ t: 'duas', n: sep ? 2 : 1 }); let R = ls.map(x => ({ n: x.n, c: partir(x.l, sep), l: x.l }));
  const ehData = x => !!lerData(x, false) && !/^\d{4}$/.test(x) || !!lerData(x, true) && !/^\d{4}$/.test(x);
  let cab = null; if (R[0].c.some(Boolean) && R[0].c.every(x => !pareceNumero(x) && !ehData(x) && (x === '' || !FALTA.test(x)))) cab = R.shift();
  if (!R.length) return { erro: 'curta' };
  const conta = {}; R.forEach(r => { conta[r.c.length] = (conta[r.c.length] || 0) + 1; });
  let k = cab ? cab.c.length : +Object.entries(conta).sort((a, b) => b[1] - a[1])[0][0];
  // "2026-01-01,10,5" sem cabeçalho: duas colunas de números ou um decimal? Em português, o palpite é o decimal, e a tela deixa trocar
  const resto = /^(\d+|\d{3}\.\d+)\s*(%|€|BRL|USD|EUR|GBP)?$/i, antes = /^(R\$|US\$|[$€£]|BRL|USD|EUR|GBP)?\s*-?(\d+|\d{1,3}(\.\d{3})+)$/i;
  const disputa = R.filter(r => r.c.length === 3 && r.c[1] && r.c[2]).map(r => r.n); let mostra = null;
  if (sep === ',' && !cab && disputa.length && R.every(r => ehData(r.c[0]) && (r.c.length === 3 ? antes.test(r.c[1]) && resto.test(r.c[2]) || !r.c[1] && !r.c[2] : r.c.length === 2 && (FALTA.test(r.c[1]) || antes.test(r.c[1]) || resto.test(r.c[1]))))) { const junta = virgula ? virgula === 1 : !en || R.some(r => r.c.length === 2) || R.some(r => /[^\d.-]/.test(r.c[1] + r.c[2])); if (junta) { R.forEach(r => r.c.length === 3 && r.c.splice(1, 2, r.c[1] && `${r.c[1]},${r.c[2]}`)); k = 2; } else k = 3; avisos.push({ t: 'duas', n: junta ? 1 : 2 }); mostra = disputa[0]; }
  // vírgula separando as colunas e também a casa decimal: "2026-01-01,10,5" com cabeçalho de duas colunas
  if (sep === ',' && cab && R.some(r => r.c.length === k + 1)) { R.forEach(r => { if (r.c.length === k + 1 && antes.test(r.c[k - 1]) && resto.test(r.c[k])) r.c.splice(k - 1, 2, `${r.c[k - 1]},${r.c[k]}`); }); avisos.push({ t: 'virgula' }); }
  R.forEach(r => { while (r.c.length > k && r.c[r.c.length - 1] === '') r.c.pop(); while (r.c.length < k) r.c.push(''); });
  const sobra = R.find(r => r.c.length > k); if (sobra) return { erro: 'colunas', linha: sobra.n, tem: sobra.c.length, espera: k };
  const col = i => R.map(r => r.c[i]), cheias = i => col(i).filter(x => !FALTA.test(x)), todas = Array.from({ length: k }, (_, i) => i);
  const seq = i => { const v = col(i); return v.length > 2 && v.every((x, j) => /^\d+$/.test(x) && (j ? +x === +v[j - 1] + 1 : true)) && (+v[0] < 2 || lerData(v[0])?.g === 'A' || i === 0 && k > 1 && (cab || virgula === 2)); };
  let iRot = k > 1 ? todas.find(i => cheias(i).length && cheias(i).filter(ehData).length > .6 * cheias(i).length && !cheias(i).every(x => /^-?\d+[.,]\d+$/.test(x))) ?? (seq(0) || !maioria(cheias(0), pareceNumero) ? 0 : null) : null;
  const cand = todas.filter(i => i !== iRot && cheias(i).length && maioria(cheias(i), pareceNumero)), nomeCol = i => cab?.c[i] || '';
  const iv = coluna != null && cand.includes(coluna) ? coluna : cand.find(i => /^(valor|value|vendas?|sales?|y|qtde?|quantidade|quantity|total|demanda|demand)\b/i.test(nomeCol(i))) ?? cand[0] ?? k - 1;
  const F = formato(cheias(iv), en); if (F.erro) return { erro: F.erro, ...exemplosMistura(R, iv) };
  if (F.mil) avisos.push({ t: 'milhar', v: F.mil, lido: valorDe(F.mil, F.dec) }); else if (F.duvida) avisos.push({ t: 'decimal', v: F.duvida, lido: valorDe(F.duvida, F.dec) });
  let L = []; for (const r of R) { const x = r.c[iv], v = FALTA.test(x) ? null : valorDe(x, F.dec); if (v !== null && !Number.isFinite(v)) return { erro: 'texto', linha: r.n, valor: x }; L.push({ n: r.n, v, txt: x, rot: iRot == null ? null : r.c[iRot] }); }
  let sr = null;
  if (iRot != null) {
    const { d } = lerDatas(L.map(x => x.rot), en), bons = d.filter(x => x && Number.isFinite(x.t)).length;
    if (bons >= .6 * L.length && !(seq(iRot) && d[0]?.g !== 'A')) {
      const ruim = d.findIndex(x => !x || !Number.isFinite(x.t)); if (ruim >= 0) return { erro: 'data', linha: L[ruim].n, valor: L[ruim].rot };
      L.forEach((x, i) => { x.t = d[i].t; }); const g = d.some(x => x.g === 'H') ? 'H' : d[0].g;
      const ordem = L.every((x, i) => !i || x.t >= L[i - 1].t), visto = new Map(); for (const x of L) { if (visto.has(x.t)) return { erro: 'repetida', valor: x.rot, linhas: [visto.get(x.t), x.n] }; visto.set(x.t, x.n); }
      if (!ordem) { L = [...L].sort((a, b) => a.t - b.t); avisos.push({ t: 'ordem' }); }
      sr = calendario(L, g, avisos); if (sr.L) L = sr.L;
    }
  }
  const a = L.findIndex(x => x.v !== null); let z = L.length - 1; while (z >= 0 && L[z].v === null) z--;
  if (a > 0 || z >= 0 && z < L.length - 1) avisos.push({ t: 'pontas', n: (a > 0 ? a : 0) + L.length - 1 - z });
  L = a < 0 ? [] : L.slice(a, z + 1); if (L.filter(x => x.v !== null).length < 12) return { erro: 'curta' }; if (L.length > 5000) return { erro: 'longa' };
  const vazios = L.filter(x => x.v === null).length; if (vazios > L.length / 2) return { erro: 'vazia', n: vazios, de: L.length };
  const nome = nomeCol(iv), freq = sr?.freq; const serie = freq ? { freq, cada: sr.cada, ini: iso(L[0].t, { A: 'A', M: 'M', H: 'H' }[freq] || 'D') } : { rot: L.map((x, i) => x.rot || String(i + 1)) };
  if (sr?.uteis) serie.rot = [...L.map(x => iso(x.t, 'D')), ...proximosUteis(L[L.length - 1].t, Math.ceil(L.length / 4) + 1)];
  else if (!freq && iRot == null) serie.rot = Array.from({ length: L.length * 2 }, (_, i) => String(i + 1));
  return { y: L.map(x => x.v), serie, nome: /^(valor|value|y|)$/i.test(nome) ? null : nome, vazios, avisos, coluna: iv, colunas: cand.map(i => ({ i, nome: nomeCol(i) || String(i + 1) })), amostra: L.filter(x => x.txt != null).filter((x, i, a) => i < 2 || (mostra && !a.slice(0, 3).some(z => z.n === mostra) ? x.n === mostra : i === 2)).map(x => ({ n: x.n, rot: x.rot, txt: x.txt, v: x.v })) };
}
const exemplosMistura = (R, iv) => { const p = R.find(r => r.c[iv].includes('.')), c = R.find(r => r.c[iv].includes(',')); return { linhas: [p.n, c.n], valores: [p.c[iv], c.c[iv]] }; };
const proximosUteis = (t, n) => { const o = []; while (o.length < n) { t += DIA; const s = new Date(t).getUTCDay(); if (s % 6) o.push(iso(t, 'D')); } return o; };
// de quanto em quanto a série anda, e as datas que faltam no meio
function calendario(L, g, avisos) {
  const mesDe = t => { const d = new Date(t); return d.getUTCFullYear() * 12 + d.getUTCMonth(); }, dd = L.map(x => new Date(x.t).getUTCDate()), fimMes = L.every(x => new Date(x.t + DIA).getUTCDate() === 1);
  const mensal = g === 'M' || g === 'D' && L.length > 2 && (new Set(dd).size === 1 || fimMes) && L.every((x, i) => !i || x.t - L[i - 1].t > 27 * DIA);
  const freq = g === 'A' ? 'A' : mensal ? 'M' : g === 'H' ? 'H' : 'D', pos = freq === 'A' ? t => mesDe(t) / 12 : freq === 'M' ? mesDe : freq === 'H' ? t => t / 36e5 : t => t / DIA;
  const p = L.map(x => pos(x.t)), dif = p.slice(1).map((v, i) => v - p[i]), c = {}; dif.forEach(d => { c[d] = (c[d] || 0) + 1; });
  const cada = +Object.entries(c).sort((a, b) => b[1] - a[1] || a[0] - b[0])[0]?.[0] || 1, inteiro = dif.every(d => Number.isInteger(+(d / cada).toFixed(6)));
  if (!inteiro) { avisos.push({ t: 'irregular' }); return {}; }
  const falta = dif.reduce((s, d) => s + Math.round(d / cada) - 1, 0);
  if (freq === 'D' && cada === 1 && falta && L.every(x => new Date(x.t).getUTCDay() % 6)) { let u = 0; for (let t = L[0].t; t <= L[L.length - 1].t; t += DIA) if (new Date(t).getUTCDay() % 6) u++; if (u - L.length <= .2 * u) { const tem = new Map(L.map(x => [x.t, x])), N = []; for (let t = L[0].t; t <= L[L.length - 1].t; t += DIA) if (new Date(t).getUTCDay() % 6) N.push(tem.get(t) || { t, v: null, rot: iso(t, 'D') }); avisos.push({ t: 'uteis' }); if (N.length > L.length) avisos.push({ t: 'saltos', n: N.length - L.length }); return { L: N, uteis: true }; } }
  if (falta > .2 * (L.length + falta)) { avisos.push({ t: 'irregular' }); return {}; }
  if (!falta) return { freq: freq === 'M' && cada === 12 ? 'A' : freq, cada: freq === 'M' && cada === 12 ? 1 : cada };
  const N = [L[0]]; for (let i = 1; i < L.length; i++) { const k = Math.round(dif[i - 1] / cada); for (let j = 1; j < k; j++) { const t = freq === 'D' ? L[i - 1].t + j * cada * DIA : freq === 'H' ? L[i - 1].t + j * cada * 36e5 : Date.UTC(0, mesDe(L[i - 1].t) + j * cada * (freq === 'A' ? 12 : 1), 1); N.push({ t, v: null, rot: null }); } N.push(L[i]); }
  avisos.push({ t: 'saltos', n: falta }); return { L: N, freq, cada };
}
// Buraco no passado: reta entre os vizinhos; no fim do passado, o último valor conhecido. Cada corte preenche só com o que já tinha acontecido.
export function preencher(y) {
  const o = [...y]; for (let i = 0; i < o.length; i++) if (o[i] == null) { let f = i; while (f < o.length && o[f] == null) f++; const a = o[i - 1], b = o[f]; for (let k = i; k < f; k++) o[k] = a == null ? b : b == null ? a : a + (b - a) * (k - i + 1) / (f - i + 1); i = f; }
  return o;
}

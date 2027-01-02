// Groundhog.cast: o gráfico na folha lisa que sai do livro. Real, previsto e palpite simples mudam de traço, de ponta e de rótulo, além da cor.
// Todo gráfico leva um resumo em texto e uma tabela com os números.
import { tx, L } from './i18n.js';
import { h, s } from './ui.js';

const MES = () => L('jan fev mar abr mai jun jul ago set out nov dez', 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec').split(' ');
const SEM = () => L('dom seg ter qua qui sex sáb', 'Sun Mon Tue Wed Thu Fri Sat').split(' ');
// a data de cada ponto, a partir do começo da série e da frequência dela
export function dataDe(sr, i, curta) {
  if (sr.rot) return sr.rot[i] ?? `+${i - sr.rot.length + 1}`; // série da pessoa: o rótulo que veio no arquivo
  if (!sr.ini) return String(i + 1);
  if (sr.freq === 'A') return String(Number(sr.ini) + i);
  const [a, m, d] = sr.ini.split('-').map(Number);
  if (sr.freq === 'M') { const t = m - 1 + i; return `${MES()[t % 12]}${curta && t % 12 ? '' : `/${String(a + Math.floor(t / 12)).slice(2)}`}`; }
  const x = new Date(Date.UTC(a, m - 1, d + i * (sr.freq === 'S' ? 7 : 1))), dia = L(`${x.getUTCDate()}/${x.getUTCMonth() + 1}`, `${MES()[x.getUTCMonth()]} ${x.getUTCDate()}`);
  return sr.freq === 'S' || curta ? dia : `${SEM()[x.getUTCDay()]} ${dia}`;
}
export const fmt = (v, c) => { const k = c ?? (Math.abs(v) >= 100 || Number.isInteger(v) ? 0 : Math.abs(v) >= 10 ? 1 : 2); return v.toFixed(k).replace('.', L(',', '.')); };
function degraus(lo, hi, n = 4) {
  const b = (hi - lo || 1) / n, p = 10 ** Math.floor(Math.log10(b)), q = [1, 2, 2.5, 5, 10].find(k => k * p >= b) * p, o = [];
  for (let v = Math.ceil(lo / q) * q; v <= hi + 1e-9; v += q) o.push(+v.toFixed(6));
  return o;
}
export const ROT = { real: () => L('Aconteceu', 'Actual'), prev: () => L('Previsto', 'Forecast'), ref: () => L('Palpite simples', 'Simple guess'), mao: () => L('Seu desenho', 'Your drawing') };
const legenda = (ks, nomes = {}) => h('ul', { class: 'gr-leg' }, ks.map(k => h('li', {}, s('svg', { viewBox: '0 0 34 12', width: 34, height: 12, 'aria-hidden': 'true' }, s('line', { x1: 1, x2: 33, y1: 6, y2: 6, class: `l-${k}` }), ponta(k, 17, 6, 3.4)), ` ${nomes[k] || ROT[k]()}`)));
export function ponta(k, x, y, r = 3) {
  if (k === 'prev' || k === 'mao') return s('rect', { x: x - r, y: y - r, width: 2 * r, height: 2 * r, class: `p-${k}` });
  if (k === 'ref') return s('path', { d: `M${x} ${y - r * 1.25}L${x + r * 1.2} ${y + r}H${x - r * 1.2}Z`, class: 'p-ref' });
  return s('circle', { cx: x, cy: y, r, class: 'p-real' });
}
// g = { s: série, o: índice do corte, hist, real?, prev?, ref?, mao?, faixa? }. Sem o: a série inteira, sem cortina.
export function linhas(g, { titulo, resumo, nomes, semTabela, marcas = [] } = {}) {
  const sr = g.s, hist = g.hist, nh = hist.length, h2 = Math.max(0, ...['real', 'prev', 'ref', 'mao'].map(k => g[k]?.length || 0), g.h || 0), n = nh + h2, ini = (g.o ?? nh) - nh;
  const W = 560, H = 250, x0 = 46, x1 = W - 12, y0 = 20, y1 = H - 34, tudo = [...hist, ...(g.real || []), ...(g.prev || []), ...(g.ref || []), ...(g.mao || []), ...(g.faixa || []).flat()].filter(Number.isFinite);
  let lo = Math.min(...tudo), hi = Math.max(...tudo); const fo = (hi - lo || 1) * .1; lo = lo >= 0 ? Math.max(0, lo - fo) : lo - fo; hi += fo;
  const X = i => x0 + (i + .5) * (x1 - x0) / n, Y = v => y1 - (v - lo) / (hi - lo) * (y1 - y0), d = (a, k0) => a.map((v, i) => [v, i + k0]).filter(p => p[0] != null).map(([v, i], j) => `${j ? 'L' : 'M'}${X(i).toFixed(1)} ${Y(v).toFixed(1)}`).join('');
  const cada = Math.max(1, Math.ceil(n / 7)), un = tx(sr.un), liga = (k, a) => a?.length ? [s('path', { d: d(k === 'mao' || !nh ? a : [hist[nh - 1], ...a], k === 'mao' || !nh ? nh : nh - 1), class: `l-${k}` }), a.map((v, i) => v == null ? null : ponta(k, X(nh + i), Y(v), h2 > 20 ? 1.8 : 3.2))] : null;
  const ks = ['real', 'prev', 'ref', 'mao'].filter(k => k === 'real' ? hist.length : g[k]?.length), xc = x0 + nh * (x1 - x0) / n;
  const desc = resumo || [`${tx(sr.nome)}.`, L(`O passado vai de ${dataDe(sr, ini)} a ${dataDe(sr, ini + nh - 1)}, entre ${fmt(Math.min(...hist))} e ${fmt(Math.max(...hist))} ${un}.`, `The past runs from ${dataDe(sr, ini)} to ${dataDe(sr, ini + nh - 1)}, between ${fmt(Math.min(...hist))} and ${fmt(Math.max(...hist))} ${un}.`),
    ...['real', 'prev', 'ref', 'mao'].filter(k => g[k]?.length).map(k => `${nomes?.[k] || ROT[k]()}: ${g[k].slice(0, 14).map(v => v == null ? '?' : fmt(v)).join(', ')}${g[k].length > 14 ? '…' : ''}.`)].join(' ');
  const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': desc, class: 'gr-svg' },
    h2 && (g.o != null) ? s('rect', { x: xc, y: y0 - 8, width: x1 - xc + 6, height: y1 - y0 + 8, class: 'gr-futuro' }) : null,
    degraus(lo, hi).map(v => [s('line', { x1: x0, x2: x1, y1: Y(v), y2: Y(v), class: 'gr-grade' }), s('text', { x: x0 - 6, y: Y(v) + 4, 'text-anchor': 'end' }, fmt(v, v % 1 ? undefined : 0))]),
    Array.from({ length: n }, (_, i) => i % cada === 0 ? s('text', { x: X(i), y: y1 + 17, 'text-anchor': 'middle' }, dataDe(sr, ini + i, true)) : null),
    s('line', { x1: x0, x2: x1, y1: y1, y2: y1, class: 'gr-eixo' }), s('text', { x: x0 - 40, y: 11, class: 'gr-un' }, un),
    g.faixa ? s('path', { d: `${d(g.faixa.map(f => f[1]), nh)}${g.faixa.map((f, i) => [f[0], i]).reverse().map(([v, i]) => `L${X(nh + i)} ${Y(v)}`).join('')}Z`, class: 'gr-faixa' }) : null,
    s('path', { d: d(hist, 0), class: 'l-real' }), n < 62 ? hist.map((v, i) => v == null ? null : ponta('real', X(i), Y(v), n > 40 ? 2 : 2.7)) : null,
    marcas.map(m => s('g', { class: 'gr-marca' }, s('line', { x1: X(m.i), x2: X(m.i), y1: y0, y2: y1 }), s('text', { x: X(m.i), y: y0 - 4, 'text-anchor': m.i > n * .7 ? 'end' : 'middle' }, tx(m.t)))),
    liga('ref', g.ref), liga('real', g.real), liga('prev', g.prev), liga('mao', g.mao),
    h2 && g.o != null ? s('g', { class: 'gr-cortina' }, s('line', { x1: xc, x2: xc, y1: y0 - 8, y2: y1 }), s('text', { x: xc + 6, y: y0 + 4 }, L('futuro', 'future'))) : null);
  const fig = h('figure', { class: 'graf folha-lisa' }, titulo ? h('figcaption', { class: 'gr-tit' }, tx(titulo)) : null, svg, ks.length > 1 ? legenda(ks, nomes) : null, semTabela ? null : numeros(g, ini, nomes));
  return Object.assign(fig, { escala: { X, Y, lo, hi, nh, x0, x1, y0, y1, W, H, inv: y => lo + (y1 - y) / (y1 - y0) * (hi - lo) } });
}
function numeros(g, ini, nomes = {}) {
  const ks = ['real', 'prev', 'ref', 'mao'].filter(k => g[k]?.length), nh = g.hist.length;
  const linha = (i, cs) => h('tr', {}, h('th', { scope: 'row' }, dataDe(g.s, i)), cs.map(c => h('td', { class: 'num' }, c == null ? '—' : fmt(c))));
  return h('details', { class: 'gr-num' }, h('summary', {}, L('Ver os números', 'See the numbers')), h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Números do gráfico', 'Chart numbers') }, h('table', { class: 'tab-papel' },
    h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, L('Data', 'Date')), h('th', { scope: 'col' }, ROT.real()), ks.filter(k => k !== 'real').map(k => h('th', { scope: 'col' }, nomes[k] || ROT[k]())), g.faixa ? [h('th', { scope: 'col' }, L('De', 'From')), h('th', { scope: 'col' }, L('Até', 'To'))] : null)),
    h('tbody', {}, g.hist.map((v, i) => linha(ini + i, [v, ...ks.filter(k => k !== 'real').map(() => null), ...(g.faixa ? [null, null] : [])])),
      Array.from({ length: Math.max(0, ...ks.map(k => g[k].length)) }, (_, i) => linha(ini + nh + i, [g.real?.[i], ...ks.filter(k => k !== 'real').map(k => g[k][i]), ...(g.faixa ? g.faixa[i] : [])]))))));
}
// pegadas: a autocorrelação de cada atraso, com a faixa do que o acaso costuma dar
export function pegadas(r, lim, m) {
  const W = 560, H = 220, x0 = 40, x1 = W - 10, Y = v => 104 - v * 84, l = (x1 - x0) / r.length, X = i => x0 + (i + .5) * l;
  return h('figure', { class: 'graf folha-lisa' }, h('figcaption', { class: 'gr-tit' }, L('Pegadas: quanto a série parece consigo mesma, k passos atrás', 'Footprints: how much the series resembles itself, k steps back')), s('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', class: 'gr-svg', 'aria-label': r.map((v, i) => `${i + 1}: ${fmt(v, 2)}`).join('; ') },
    s('rect', { x: x0, width: x1 - x0, y: Y(lim), height: Y(-lim) - Y(lim), class: 'gr-acaso' }), [-1, -.5, 0, .5, 1].map(v => [s('line', { x1: x0, x2: x1, y1: Y(v), y2: Y(v), class: v ? 'gr-grade' : 'gr-eixo' }), s('text', { x: x0 - 6, y: Y(v) + 4, 'text-anchor': 'end' }, fmt(v, v % 1 ? 1 : 0))]),
    r.map((v, i) => s('g', { class: Math.abs(v) > lim ? 'pegada forte' : 'pegada' }, s('line', { x1: X(i), x2: X(i), y1: Y(0), y2: Y(v) }), s('ellipse', { cx: X(i), cy: Y(v), rx: 4.6, ry: 6 }))),
    r.map((_, i) => (r.length < 13 || (i + 1) % (m > 1 && m < 13 ? m : 4) === 0) ? s('text', { x: X(i), y: 211, 'text-anchor': 'middle' }, String(i + 1)) : null)),
  h('p', { class: 'small' }, L('Dentro da faixa clara, a pegada pode ser só acaso.', 'Inside the light band, a footprint may be pure chance.')));
}
// barras deitadas para comparar poucos valores
export function barras(itens, { titulo, casas } = {}) {
  const mx = Math.max(...itens.map(i => i.v)) || 1;
  return h('figure', { class: 'graf folha-lisa' }, titulo ? h('figcaption', { class: 'gr-tit' }, tx(titulo)) : null, h('ul', { class: 'gr-barras' }, itens.map(i => h('li', { class: i.cls || null }, h('span', { class: 'gb-n' }, i.n), h('span', { class: 'gb-t', 'aria-hidden': 'true' }, s('svg', { viewBox: '0 0 100 10', preserveAspectRatio: 'none' }, s('rect', { x: 0, y: 0, width: Math.max(.8, i.v / mx * 100), height: 10 }))), h('b', {}, i.t ?? fmt(i.v, casas))))));
}

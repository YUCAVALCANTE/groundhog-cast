// Groundhog.cast: o gráfico na folha lisa que sai do livro. Real, previsto e palpite simples mudam de traço, de ponta e de rótulo, além da cor.
// Todo gráfico leva um resumo em texto e uma tabela com os números.
import { tx, L } from './i18n.js';
import { h, s } from './ui.js';

const MES = () => L('jan fev mar abr mai jun jul ago set out nov dez', 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec').split(' ');
const SEM = () => L('dom seg ter qua qui sex sáb', 'Sun Mon Tue Wed Thu Fri Sat').split(' ');
// a data de cada ponto, a partir do começo da série e da frequência dela (sr.cada: de quantos em quantos dias ou horas)
export const quando = (sr, i) => { const [d, hm] = sr.ini.split('T'), [a, m = 1, dia = 1] = d.split('-').map(Number), [ho = 0, mi = 0] = (hm || '').split(':').map(Number), k = i * (sr.cada || 1); return new Date(sr.freq === 'A' ? Date.UTC(a + k, 0, 1) : sr.freq === 'M' ? Date.UTC(a, m - 1 + k, 1) : sr.freq === 'H' ? Date.UTC(a, m - 1, dia, ho + k, mi) : Date.UTC(a, m - 1, dia + k * (sr.freq === 'S' ? 7 : 1))); };
const mesAno = x => `${MES()[x.getUTCMonth()]}/${String(x.getUTCFullYear()).slice(2)}`, diaMes = x => L(`${x.getUTCDate()}/${x.getUTCMonth() + 1}`, `${x.getUTCDate()} ${MES()[x.getUTCMonth()]}`);
export function dataDe(sr, i, curta) {
  if (sr.rot) return sr.rot[i] ?? `+${i - sr.rot.length + 1}`; // sem data que dê para contar: o rótulo que veio no arquivo
  if (!sr.ini) return String(i + 1);
  const x = quando(sr, i); if (sr.freq === 'A') return String(x.getUTCFullYear());
  if (sr.freq === 'M') return mesAno(x); if (sr.freq === 'H') return `${diaMes(x)} ${x.getUTCHours()}${L('h', ':00')}`;
  return sr.freq === 'S' ? `${diaMes(x)}/${String(x.getUTCFullYear()).slice(2)}`.replace(/ (\w+)\/(\d\d)$/, ' $1 $2') : curta ? diaMes(x) : `${SEM()[x.getUTCDay()]} ${diaMes(x)}`;
}
// Que datas escrever no eixo: janeiro com o ano, começo de mês, segunda-feira. Nunca um mês solto numa série de mais de um ano.
function eixo(sr, ini, n, larg) {
  const todos = Array.from({ length: n }, (_, i) => i), cabe = (is, f) => { const m = Math.max(...is.map(i => f(i).length), 1) * 6.9 + 9; const pos = i => { const b = f(i).length * 3.3 - 4; return Math.max(b, Math.min(larg - b, (i + .5) * larg / n)); }; return is.length && is.every((i, j) => !j || pos(i) - pos(is[j - 1]) >= m); }, tenta = ops => { for (const [is, f] of ops) if (is.length > 1 && cabe(is, f)) return is.map(i => [i, f(i)]); const [is, f] = ops[ops.length - 1]; return is.filter((_, j) => j % Math.ceil(is.length / 4) === 0).map(i => [i, f(i)]); };
  const passos = (f, ks) => ks.map(k => [todos.filter(i => i % k === 0), f]), bruto = i => dataDe(sr, ini + i, true).slice(0, 12);
  if (sr.rot || !sr.ini) return tenta(passos(bruto, [1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000, 2000]));
  const D = todos.map(i => quando(sr, ini + i)), ano = i => String(D[i].getUTCFullYear()), ma = i => mesAno(D[i]), dm = i => diaMes(D[i]), virou = (i, f) => i === 0 ? false : f(D[i]) !== f(D[i - 1]), mesK = k => todos.filter(i => virou(i, x => x.getUTCMonth()) && D[i].getUTCMonth() % k === 0), anoK = k => todos.filter(i => (i === 0 ? D[0].getUTCMonth() === 0 && D[0].getUTCDate() < 8 : virou(i, x => x.getUTCFullYear())) && D[i].getUTCFullYear() % k === 0);
  if (sr.freq === 'A') return tenta([1, 2, 5, 10, 20, 50, 100].map(k => [todos.filter(i => D[i].getUTCFullYear() % k === 0), ano]));
  const anos = [1, 2, 5, 10, 20].map(k => [anoK(k), ano]);
  if (sr.freq === 'M') { const M = k => [todos.filter(i => D[i].getUTCMonth() % k === 0), ma]; return tenta(n <= 30 ? [M(1), M(2), M(3), M(6), ...anos] : [...anos.filter(a => a[0].length > 2), M(6), M(12)]); }
  if (sr.freq === 'H') return tenta([...[1, 3, 6, 12].map(k => [todos.filter(i => D[i].getUTCHours() % k === 0), i => D[i].getUTCHours() ? `${D[i].getUTCHours()}h` : dm(i)]), ...[1, 2, 7, 14].map(k => [todos.filter(i => virou(i, x => x.getUTCDate()) && Math.floor(D[i] / 864e5) % k === 0), dm]), [mesK(1), ma], [mesK(3), ma], ...anos]);
  const seg = k => [todos.filter(i => D[i].getUTCDay() === 1 && Math.floor(D[i] / 6048e5) % k === 0), dm], semanas = n * (sr.cada || 1) * (sr.freq === 'S' ? 7 : 1) <= 200 ? [seg(1), seg(2), seg(4)] : [];
  return tenta([...(n <= 31 && !sr.cada && sr.freq === 'D' ? passos(dm, [1, 2]) : []), ...semanas, [mesK(1), ma], [mesK(3), ma], [mesK(6), ma], ...anos]);
}
// poucas casas em número grande, e casas bastantes em número miúdo para ele não virar 0,00
export const fmt = (v, c) => { const a = Math.abs(v), k = c ?? (a >= 100 || Number.isInteger(v) ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : Math.min(9, Math.max(2, 1 - Math.floor(Math.log10(a))))); const [i, d] = v.toFixed(k).replace('-', '−').split('.'); return (i.replace('−', '').length > 4 ? i.replace(/\B(?=(\d{3})+$)/g, L('.', ',')) : i) + (d ? L(',', '.') + d : ''); };
function degraus(lo, hi, n = 4) {
  const b = (hi - lo || 1) / n, p = 10 ** Math.floor(Math.log10(b)), q = [1, 2, 2.5, 5, 10].find(k => k * p >= b) * p, o = [];
  for (let v = Math.ceil(lo / q) * q; v <= hi + q * 1e-6; v += q) o.push(+v.toPrecision(10));
  return o;
}
export const ROT = { real: () => L('Aconteceu', 'Actual'), prev: () => L('Previsto', 'Forecast'), ref: () => L('Palpite simples', 'Simple guess'), mao: () => L('Seu desenho', 'Your drawing') };
const legenda = (ks, nomes = {}) => h('ul', { class: 'gr-leg' }, ks.map(k => h('li', {}, s('svg', { viewBox: '0 0 34 12', width: 34, height: 12, 'aria-hidden': 'true' }, s('line', { x1: 1, x2: 33, y1: 6, y2: 6, class: `l-${k}` }), ponta(k, 17, 6, 3.4)), ` ${nomes[k] || ROT[k]()}`)));
export function ponta(k, x, y, r = 3) {
  if (k === 'prev' || k === 'mao') return s('rect', { x: x - r, y: y - r, width: 2 * r, height: 2 * r, class: `p-${k}` });
  if (k === 'ref') return s('path', { d: `M${x} ${y - r * 1.25}L${x + r * 1.2} ${y + r}H${x - r * 1.2}Z`, class: 'p-ref' });
  return s('circle', { cx: x, cy: y, r, class: 'p-real' });
}
// O desenho usa a largura de verdade do lugar, para a letra não encolher no celular. Muda a largura, redesenha no mesmo <svg>.
let ultima = 0;
function vivo(svg, pinta) {
  let w0 = 0; const faz = w => { w = Math.max(230, Math.round(w)); if (Math.abs(w - w0) < 2) return; w0 = w; pinta(w); };
  faz(ultima || Math.min(600, innerWidth - 90)); new ResizeObserver(e => { const w = e[0].contentRect.width; if (w) { ultima = w; faz(w); } }).observe(svg); return svg;
}
// a cortina de papel plissado: fechada cobre o futuro; aberta fica recolhida na ponta direita, depois do último ponto, com a sanefa em cima
function panejamento(xa, xb, ya, yb, fechada, abrindo, guarda) {
  const larg = fechada || abrindo ? xb - xa : guarda, n = Math.max(4, Math.round(larg / (fechada || abrindo ? 17 : 6.5))), l = larg / n, T = ['cp-a', 'cp-b', 'cp-c', 'cp-b'];
  const pregas = Array.from({ length: n }, (_, i) => { const x = i * l; return s('path', { d: `M${x.toFixed(1)} ${ya}h${l.toFixed(1)}V${yb - (i % 2 ? 0 : 4)}q${(-l / 2).toFixed(1)} ${i % 2 ? 5 : 7} ${(-l).toFixed(1)} 0Z`, class: T[i % 4] }); });
  const m = Math.max(3, Math.round((xb - xa) / 24)), k = (xb - xa) / m;
  const g = s('g', { class: 'gr-cortina', 'aria-hidden': 'true' }, s('g', { transform: `translate(${(xb - larg).toFixed(1)} 0)` }, s('g', { class: abrindo ? 'cp-pano cp-abre' : 'cp-pano' }, pregas)),
    s('path', { d: `M${xa - 3} ${ya - 7}H${xb + 3}V${ya + 4}${Array.from({ length: m }, (_, i) => `a${(k / 2 + 3 / m).toFixed(2)} 7 0 0 1 ${(-(k + 6 / m)).toFixed(2)} 0`).join('')}Z`, class: 'cp-sanefa' }));
  g.style.setProperty('--fecho', (guarda / (xb - xa)).toFixed(3)); return g; // até onde o pano se recolhe
}
// g = { s: série, o: índice do corte, hist, real?, prev?, ref?, mao?, faixa?, fechada?, abrindo? }. Sem o: a série inteira, sem cortina.
export function linhas(g, { titulo, resumo, nomes, semTabela, marcas = [] } = {}) {
  const sr = g.s, hist = g.hist, nh = hist.length, h2 = Math.max(0, ...['real', 'prev', 'ref', 'mao'].map(k => g[k]?.length || 0), g.h || 0), n = nh + h2, ini = (g.o ?? nh) - nh, hv = hist.filter(Number.isFinite);
  const tudo = [...hist, ...(g.real || []), ...(g.prev || []), ...(g.ref || []), ...(g.mao || []), ...(g.faixa || []).flat()].filter(Number.isFinite);
  let lo = Math.min(...tudo), hi = Math.max(...tudo); const fo = (hi - lo || Math.abs(hi) || 1) * .1; lo = lo >= 0 ? Math.max(0, lo - fo) : lo - fo; hi += fo;
  const un = tx(sr.un) || '', ks = ['real', 'prev', 'ref', 'mao'].filter(k => k === 'real' ? nh : g[k]?.length);
  const desc = resumo || [`${tx(sr.nome)}.`, L(`O passado vai de ${dataDe(sr, ini)} a ${dataDe(sr, ini + nh - 1)}, entre ${fmt(Math.min(...hv))} e ${fmt(Math.max(...hv))} ${un}.`, `The past runs from ${dataDe(sr, ini)} to ${dataDe(sr, ini + nh - 1)}, between ${fmt(Math.min(...hv))} and ${fmt(Math.max(...hv))} ${un}.`),
    ...['real', 'prev', 'ref', 'mao'].filter(k => g[k]?.length).map(k => `${nomes?.[k] || ROT[k]()}: ${g[k].slice(0, 14).map(v => v == null ? '?' : fmt(v)).join(', ')}${g[k].length > 14 ? '…' : ''}.`)].join(' ');
  const svg = s('svg', { role: 'img', 'aria-label': desc, class: 'gr-svg' }), fig = h('figure', { class: 'graf folha-lisa' }, titulo ? h('figcaption', { class: 'gr-tit' }, tx(titulo)) : null, svg, ks.length > 1 ? legenda(ks, nomes) : null, semTabela ? null : numeros(g, ini, nomes));
  const gy = degraus(lo, hi), ty = gy.map(v => fmt(v, v % 1 ? undefined : 0)), x0 = Math.max(30, 11 + 7.2 * Math.max(...ty.map(t => t.length)));
  vivo(svg, W => {
    const H = W < 460 ? 236 : 260, xf = W - 10, guarda = h2 && g.o != null ? (W < 460 ? 15 : 22) : 0, x1 = xf - guarda, y0 = 32, y1 = H - 26, X = i => x0 + (i + .5) * (x1 - x0) / n, Y = v => y1 - (v - lo) / (hi - lo) * (y1 - y0), xc = x0 + nh * (x1 - x0) / n, esp = (x1 - x0) / n;
    const d = (a, k0) => { let j = 0; return a.map((v, i) => v == null ? '' : `${j++ ? 'L' : 'M'}${X(i + k0).toFixed(1)} ${Y(v).toFixed(1)}`).join(''); }, r = esp < 9 ? 1.9 : 3.2;
    const solta = k => k === 'mao' || !nh || g.fechada; // com a cortina fechada, nada aponta para o que vem depois
    const liga = (k, a) => a?.length ? [s('path', { d: d(solta(k) ? a : [hist[nh - 1], ...a], solta(k) ? nh : nh - 1), class: `l-${k}` }), esp < 3 ? null : a.map((v, i) => v == null ? null : ponta(k, X(nh + i), Y(v), r))] : null;
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`); svg.replaceChildren(s('g', {},
      h2 && g.o != null ? s('rect', { x: xc, y: y0, width: xf - xc, height: y1 - y0, class: 'gr-futuro' }) : null,
      gy.map((v, i) => [s('line', { x1: x0, x2: xf, y1: Y(v), y2: Y(v), class: 'gr-grade' }), s('text', { x: x0 - 7, y: Math.min(Y(v) + 4, y1), 'text-anchor': 'end' }, ty[i])]),
      eixo(sr, ini, n, x1 - x0).map(([i, r]) => [s('line', { x1: X(i), x2: X(i), y1: y1, y2: y1 + 5, class: 'gr-eixo' }), s('text', { x: Math.max(x0 + r.length * 3.3 - 4, Math.min(xf - r.length * 3.3 + 4, X(i))), y: y1 + 19, 'text-anchor': 'middle' }, r)]),
      s('line', { x1: x0, x2: xf, y1: y1, y2: y1, class: 'gr-eixo' }), un ? s('text', { x: 2, y: 13, class: 'gr-un' }, un) : null,
      g.faixa ? s('path', { d: `${d(g.faixa.map(f => f[1]), nh)}${g.faixa.map((f, i) => [f[0], i]).reverse().map(([v, i]) => `L${X(nh + i).toFixed(1)} ${Y(v).toFixed(1)}`).join('')}Z`, class: 'gr-faixa' }) : null,
      s('path', { d: d(hist, 0), class: `l-real${esp < 2.4 ? ' fino' : ''}` }), esp > 7 ? hist.map((v, i) => v == null ? null : ponta('real', X(i), Y(v), esp < 11 ? 2 : 2.7)) : null,
      marcas.map(m => s('g', { class: 'gr-marca' }, s('line', { x1: X(m.i), x2: X(m.i), y1: y0, y2: y1 }), s('text', { x: X(m.i), y: y0 - 5, 'text-anchor': m.i > n * .7 ? 'end' : 'middle' }, tx(m.t)))),
      g.desenhando ? s('g', { class: 'gr-pano-leve' }, panejamento(xc, xf, y0, y1, true, false, guarda)) : h2 && g.o != null && !g.fechada && !g.abrindo ? panejamento(xc, xf, y0, y1, false, false, guarda) : null,
      liga('ref', g.ref), liga('real', g.real), liga('prev', g.prev), liga('mao', g.mao),
      h2 && g.o != null && (g.fechada || g.abrindo) ? panejamento(xc, xf, y0, y1, g.fechada, g.abrindo, guarda) : null,
      h2 && g.o != null ? s('text', { x: xf, y: 13, class: 'gr-fut-t', 'text-anchor': 'end' }, L('futuro', 'future')) : null));
    fig.escala = { X, Y, lo, hi, nh, x0, x1, y0, y1, W, H, inv: y => lo + (y1 - y) / (y1 - y0) * (hi - lo) };
  });
  return fig;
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
  const svg = s('svg', { role: 'img', class: 'gr-svg', 'aria-label': r.map((v, i) => `${i + 1}: ${fmt(v, 2)}`).join('; ') });
  vivo(svg, W => {
    const H = 224, x0 = 42, x1 = W - 8, Y = v => 104 - v * 84, l = (x1 - x0) / r.length, X = i => x0 + (i + .5) * l, rx = Math.min(6.4, l * .46), ciclo = m > 1 && m < 32 ? m : 5, mostra = i => l > 21 || (i + 1) % (l * ciclo > 21 ? ciclo : ciclo * Math.ceil(21 / (l * ciclo))) === 0;
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`); svg.replaceChildren(s('g', {}, s('rect', { x: x0, width: x1 - x0, y: Y(lim), height: Y(-lim) - Y(lim), class: 'gr-acaso' }), [-1, -.5, 0, .5, 1].map(v => [s('line', { x1: x0, x2: x1, y1: Y(v), y2: Y(v), class: v ? 'gr-grade' : 'gr-eixo' }), s('text', { x: x0 - 7, y: Y(v) + 4, 'text-anchor': 'end' }, fmt(v, v % 1 ? 1 : 0))]),
      r.map((v, i) => s('g', { class: Math.abs(v) > lim ? 'pegada forte' : 'pegada' }, s('line', { x1: X(i), x2: X(i), y1: Y(0), y2: Y(v) }), Math.abs(v) > lim ? patinha(X(i), Y(v), rx, v < 0) : s('circle', { cx: X(i), cy: Y(v), r: Math.min(3.4, l * .3) }))),
      r.map((_, i) => mostra(i) ? s('text', { x: X(i), y: 215, 'text-anchor': 'middle' }, String(i + 1)) : null)));
  });
  return h('figure', { class: 'graf folha-lisa' }, h('figcaption', { class: 'gr-tit' }, L('Pegadas: quanto a série parece consigo mesma, k passos atrás', 'Footprints: how much the series resembles itself, k steps back')), svg,
    h('p', { class: 'small' }, L('Dentro da faixa azul, a pegada pode ser só acaso.', 'Inside the blue band, a footprint may be pure chance.')));
}
// uma pata de marmota: a almofada e quatro dedos com garra
const PATA = 'M0-.8c3.600 0 6.600 2.900 6.600 6 0 2.600-1.900 4.300-4 4.300-1 0-1.700-.4-2.600-.4s-1.600.4-2.600.4c-2.100 0-4-1.700-4-4.300 0-3.100 3-6 6.600-6ZM-9.500-1a2 2.800-20 1 1 .1 0ZM-4-3.800a2 2.900-6 1 1 .1 0ZM4-3.800a2 2.900 6 1 1-.1 0ZM9.500-1a2 2.800 20 1 1-.1 0Z';
const patinha = (x, y, r, baixo) => s('g', { transform: `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${(r / 8).toFixed(3)} ${((baixo ? -r : r) / 8).toFixed(3)})` }, s('path', { d: PATA }));
// barras deitadas para comparar poucos valores
export function barras(itens, { titulo, casas } = {}) {
  const mx = Math.max(...itens.map(i => i.v)) || 1;
  return h('figure', { class: 'graf folha-lisa' }, titulo ? h('figcaption', { class: 'gr-tit' }, tx(titulo)) : null, h('ul', { class: 'gr-barras' }, itens.map(i => h('li', { class: i.cls || null }, h('span', { class: 'gb-n' }, i.n), h('span', { class: 'gb-t', 'aria-hidden': 'true' }, s('svg', { viewBox: '0 0 100 10', preserveAspectRatio: 'none' }, s('rect', { x: 0, y: 0, width: Math.max(.8, i.v / mx * 100), height: 10 }))), h('b', {}, i.t ?? fmt(i.v, casas))))));
}

// Groundhog.cast: a bancada. A pessoa prevê, escolhe a configuração, roda e lê o caderno. As contas são de verdade (js/jogo/series.js)
// e o palpite simples aparece sempre. Cada rodada vira uma linha do caderno; o gráfico vem depois da tabela, nunca no lugar dela.
import { tx, L } from './i18n.js';
import { h, rico, limpar, anunciar } from './ui.js';
import { experimento, serie as dados, tabelado } from './series.js';
import { linhas, pegadas, barras, fmt } from './grafico.js';

const pct = x => { const v = x * 100; return `${(v !== 0 && Math.abs(v) < 1 ? v.toFixed(1) : v.toFixed(0)).replace('.', L(',', '.'))}%`; };
const num = x => Number.isFinite(x) ? fmt(x, Math.abs(x) >= 100 ? 0 : Math.abs(x) >= 2 ? 1 : 2) : L('não dá', 'undefined'), d2 = x => fmt(x, 2), int = x => fmt(x, 0), sinal = f => x => (x > 0 ? '+' : '') + f(x);
export const MEDIDAS = {
  mae: [() => L('Erro médio (MAE)', 'Average error (MAE)'), num], maeref: [() => L('Palpite simples', 'Simple guess'), num], ganho: [() => L('Ganho sobre o palpite', 'Gain over the guess'), sinal(pct)],
  rmse: [() => 'RMSE', num], mape: [() => 'MAPE', pct], mase: [() => 'MASE', d2], vies: [() => L('Viés', 'Bias'), sinal(num)], viesp: [() => L('Viés', 'Bias'), sinal(pct)], rmsse: [() => 'RMSSE', d2], maeesp: [() => L('Erro nos dias especiais', 'Error on special days'), num],
  meia: [() => L('Meia-vida da memória', 'Memory half-life'), num], prometido: [() => L('Erro no teste', 'Error in the test'), num], vida: [() => L('Erro na vida real', 'Error in real life'), num],
  r1: [() => L('Pegada do dia anterior', 'Footprint one step back'), d2], rm: [() => L('Pegada da estação', 'Season footprint'), d2], fora: [() => L('Pegadas fora do acaso', 'Footprints beyond chance'), int], dp: [() => L('Espalhamento', 'Spread'), num],
  enganos: [() => L('Pares que parecem ligados', 'Pairs that look linked'), pct], tipica: [() => L('Correlação típica', 'Typical correlation'), d2],
  forca: [() => L('Força da estação', 'Season strength'), pct], resto: [() => L('Tamanho do resto', 'Size of the remainder'), num], cresce: [() => L('Resto no fim ÷ no meio', 'Remainder, end ÷ middle'), d2],
  custo: [() => L('Custo por dia (R$)', 'Cost per day (R$)'), num], faltam: [() => L('Faltam por dia', 'Short per day'), num], sobram: [() => L('Sobram por dia', 'Left over per day'), num], dias: [() => L('Dias com falta', 'Days running out'), pct],
  cobertura: [() => L('Acertos da faixa', 'Range hits'), pct], largura: [() => L('Largura da faixa', 'Range width'), num],
  customes: [() => L('Custo por mês (R$ milhões)', 'Cost per month (R$ million)'), d2], ganhou: [() => L('Venceu, de 24 datas', 'Won, out of 24 dates'), int],
  falsos: [() => L('Alarmes falsos', 'False alarms'), int], demora: [() => L('Dias até avisar', 'Days until the alert'), int],
  ljung: [() => L('Resíduo sem padrão (p)', 'Patternless residual (p)'), d2], aic: [() => 'AIC', int],
};
let serie = 0;
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9;

// o desenho da última rodada, conforme o experimento
export function desenho(tipo, rodadas) {
  const u = rodadas[rodadas.length - 1]; if (!u) return null;
  if (tipo === 'linha') return linhas(u.r.graf, { titulo: L(`A última data testada (rodada ${rodadas.length})`, `The last date tested (run ${rodadas.length})`) });
  if (tipo === 'pegadas') return pegadas(u.r.acf, u.r.lim, u.r.m);
  const [k, rot] = tipo.split(':');
  if (k === 'barras') return barras(rodadas.map((r, i) => ({ n: L(`Rodada ${i + 1}`, `Run ${i + 1}`), v: Math.max(0, r.r[rot]), t: MEDIDAS[rot][1](r.r[rot]), cls: i === rodadas.length - 1 ? 'ultimo' : null })), { titulo: MEDIDAS[rot][0]() });
  return null;
}

// de onde vêm os números: conta feita agora, biblioteca rodada antes, dado real ou inventado
const origem = ex => { const id = ex.fixos?.serie, tb = ex.lab === 'tabela' ? tabelado(ex.fixos.tab) : null, real = id && dados(id).real;
  return h('p', { class: 'small bc-origem' }, tb ? L(`Resultados de verdade, calculados antes com ${tb.feito}, porque a conta é pesada para o navegador.`, `Real results, computed beforehand with ${tb.feito}, because the sums are heavy for a browser.`) : L('Conta feita agora, no seu aparelho.', 'Worked out just now, on your device.'), ' ', real ? L('Dados reais.', 'Real data.') : ex.lab === 'coincidencia' ? '' : L('Dados fictícios de Seis Semanas.', 'Fictional data from Six Weeks.')); };

export function bancada(ex) {
  const n = ++serie, v = Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? null])), rodadas = []; let previu = null, rodando = false, travado = false, sujo = true;
  const volta = h('div', { class: 'ms-volta' }), entradas = [], estado = h('p', { class: 'cd-estado', role: 'status' });
  const aviso = h('p', { class: 'ms-aviso', hidden: true }, L('Você mudou a configuração. Rode de novo.', 'You changed the setup. Run it again.'));
  const opcoes = (nome, ops, marcado, aoMudar) => ops.map((o, i) => { const id = `${nome}-${i}`, inp = h('input', { type: 'radio', name: nome, id, value: String(i), onchange: () => aoMudar(i) }); if (marcado === i) inp.checked = true; return h('div', { class: 'ms-op' }, inp, h('label', { for: id }, rico(o, 'span'))); });
  const prever = ex.prever ? h('fieldset', { class: 'ms-campo um prever' }, h('legend', {}, L('Antes de rodar: ', 'Before running: '), rico(ex.prever.q, 'span')), opcoes(`pv${n}`, ex.prever.ops, null, i => { if (rodadas.length) return; previu = i; })) : null;
  const campos = ex.campos.map((c, ci) => { const f = h('fieldset', { class: 'ms-campo um' }, h('legend', {}, tx(c.rot)), c.nota ? rico(c.nota, 'p', { class: 'small' }) : null, h('div', { class: 'ms-ops' }, opcoes(`bc${n}-${ci}`, c.ops.map(o => o.t), c.ops.findIndex(o => o.v === v[c.id]), i => { v[c.id] = c.ops[i].v; if (rodadas.length) { sujo = true; aviso.hidden = false; volta.classList.add('velha'); } }))); entradas.push([c, f]); return f; });
  const rot = (id, x) => tx(ex.campos.find(c => c.id === id).ops.find(o => o.v === x).t).replace(/[*`]/g, '');
  const metas = h('ul', { class: 'bc-metas' });
  const cobre = () => Object.entries(ex.cobrir || {}).map(([id, vs]) => [id, vs.filter(x => !rodadas.some(r => r.v[id] === x))]).filter(x => x[1].length);
  function pintarMetas() {
    const u = sujo ? null : rodadas[rodadas.length - 1], li = (ok, x) => h('li', { class: ok ? 'passou' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '), h('span', { class: 'visualmente-oculto' }, ok ? L('Cumprido: ', 'Met: ') : L('Falta: ', 'To do: ')), rico(x, 'span'));
    limpar(metas).append((ex.metas || []).map(m => li(u && cumpre(u.r, m), m.t)), ex.cobrir ? li(!cobre().length, ex.cobrirTx) : null);
  }
  // caderno mais largo que a coluna: em vez de cortar, cada rodada vira um bloco
  const olhoCad = new ResizeObserver(() => { const cx = volta.querySelector('.tab-rolagem'), tb = cx?.firstElementChild; if (!tb) return; tb.classList.remove('em-blocos'); tb.classList.toggle('em-blocos', cx.scrollWidth > cx.clientWidth + 1); });
  function mostrar() {
    limpar(volta).append(h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Caderno de rodadas', 'Notebook of runs') }, h('table', { class: 'tab-papel bc-tab' + (ex.campos.length === 1 ? ' um-campo' : '') + (ex.campos.length + ex.colunas.length > 4 ? ' apertada' : '') }, h('caption', {}, L('Caderno', 'Notebook')), h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, '#'), ex.campos.map(c => h('th', { scope: 'col' }, tx(c.curto || c.rot))), ex.colunas.map(k => h('th', { scope: 'col', class: 'num' }, MEDIDAS[k][0]())))),
      h('tbody', {}, rodadas.map((r, i) => h('tr', { class: i === rodadas.length - 1 ? 'ultima' : null }, h('th', { scope: 'row' }, String(i + 1)), ex.campos.map(c => h('td', { 'data-rot': tx(c.curto || c.rot), class: rot(c.id, r.v[c.id]).length > 7 ? 'larga' : null }, rot(c.id, r.v[c.id]))), ex.colunas.map(k => h('td', { class: 'num', 'data-rot': MEDIDAS[k][0]() }, MEDIDAS[k][1](r.r[k])))))))),
      ex.graf ? desenho(ex.graf, rodadas) : null, origem(ex),
      ex.prever && previu != null ? h('p', { class: 'bc-previu' }, h('b', {}, previu === ex.prever.certa ? L('Sua previsão bateu. ', 'Your prediction held. ') : L('Não foi o que você previu. ', 'Not what you predicted. ')), rico(ex.prever.fim, 'span')) : null);
    olhoCad.disconnect(); olhoCad.observe(volta.querySelector('.tab-rolagem'));
  }
  async function executa() {
    if (rodando || travado) return;
    const f = ex.campos.filter(c => v[c.id] == null); if (f.length) { estado.textContent = L(`Falta escolher: ${f.map(c => tx(c.rot)).join(', ')}.`, `Still to choose: ${f.map(c => tx(c.rot)).join(', ')}.`); return; }
    if (ex.prever && previu == null) { estado.textContent = L('Primeiro marque a sua previsão. Errar aqui não conta contra você.', 'Mark your prediction first. Getting it wrong costs nothing.'); return; }
    rodando = true; bt.disabled = true; const p = { ...ex.fixos, ...v }; estado.textContent = L('Medindo…', 'Measuring…');
    await new Promise(ok => setTimeout(ok, 30)); // deixa a tela mostrar "Medindo…"
    const r = experimento(ex.lab, p), igual = rodadas.findIndex(x => JSON.stringify(x.v) === JSON.stringify(v)); if (igual >= 0) rodadas.splice(igual, 1); rodadas.push({ v: { ...v }, r }); if (rodadas.length > (ex.livre ? 60 : 9)) rodadas.shift(); ex.aoRodar?.(rodadas.length);
    rodando = false; bt.disabled = travado; sujo = false; aviso.hidden = true; volta.classList.remove('velha'); estado.textContent = '';
    prever?.querySelectorAll('input').forEach(i => { i.disabled = true; });
    mostrar(); pintarMetas(); anunciar(ex.colunas.map(k => `${MEDIDAS[k][0]()}: ${MEDIDAS[k][1](r[k])}`).join('; '));
  }
  const bt = h('button', { type: 'button', class: 'btn tinta ms-soltar', onclick: executa }, L('Rodar', 'Run'));
  const vazia = () => limpar(volta).append(h('div', { class: 'ms-vazia' }, h('img', { src: 'img/mesa/oficina.webp', alt: '', width: 240, height: 240 }), h('p', {}, L('O caderno está em branco. Escolha a configuração e rode.', 'The notebook is blank. Choose a setup and run it.'))));
  vazia(); pintarMetas();
  const por = nv => { for (const [c, f] of entradas) { v[c.id] = nv[c.id] ?? null; f.querySelectorAll('input').forEach((i, k) => { i.checked = c.ops[k].v === v[c.id]; }); } };
  return {
    el: h('div', { class: 'mesa' }, h('div', { class: 'ms-bilhete' }, ex.livre ? null : h('div', { class: 'ms-pedido' }, h('p', { class: 'q-tit' }, L('O que se pede', 'The goal')), metas), prever, campos, bt, estado), h('div', { class: 'ms-lado' }, aviso, volta)),
    focar: () => bt, valores: () => ({ ...v }),
    // o caderno como planilha: uma linha por rodada, com as medidas sem arredondar
    csv() { const q = x => `"${String(x).replaceAll('"', '""')}"`; const sep = L(';', ','); return [[...ex.campos.map(c => tx(c.curto || c.rot)), ...ex.colunas.map(k => MEDIDAS[k][0]())].map(q).join(sep), ...rodadas.map(r => [...ex.campos.map(c => q(rot(c.id, r.v[c.id]))), ...ex.colunas.map(k => String(+Number(r.r[k]).toPrecision(8)).replace('.', L(',', '.')))].join(sep))].join('\r\n'); },
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (travado) return; por(Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? null]))); rodadas.length = 0; sujo = true; aviso.hidden = true; vazia(); pintarMetas(); } }, L('Limpar o caderno', 'Clear the notebook')),
    conferir() {
      if (!rodadas.length || sujo) return { vazio: L('Rode a configuração escolhida antes de verificar.', 'Run the chosen setup before checking.') };
      const u = rodadas[rodadas.length - 1], fm = (ex.metas || []).filter(m => !cumpre(u.r, m)), fc = cobre();
      if (!fm.length && !fc.length) return { ok: true, v: { ...v }, detalhe: `rodadas ${rodadas.length}` };
      return { ok: false, v: { ...v }, quase: fm.length + fc.length === 1 && rodadas.length > 1, detalhe: `metas ${fm.length}`, porque: fm[0]?.porque,
        msg: fm.length ? L('A última rodada ainda não cumpre tudo o que se pede. Veja a lista com ○.', 'The last run doesn\'t meet everything yet. See the list with ○.') : L(`Falta rodar também: ${fc.flatMap(([id, vs]) => vs.map(x => rot(id, x))).join(', ')}.`, `Still to run: ${fc.flatMap(([id, vs]) => vs.map(x => rot(id, x))).join(', ')}.`) };
    },
    travar() { travado = true; bt.disabled = true; entradas.forEach(([, f]) => f.querySelectorAll('input').forEach(i => { i.disabled = true; })); },
  };
}

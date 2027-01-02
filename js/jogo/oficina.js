// Groundhog.cast: a oficina livre, sem nota. Mesa 1: a série da pessoa, com os métodos disputando nas mesmas datas.
// Mesa 2: as bancadas das missões, soltas. Mesa 3: desenhar contra o palpite simples, com placar.
// O arquivo da pessoa é lido e calculado aqui no aparelho. Nada dele é guardado nem enviado.
import { t, tx, L } from './i18n.js';
import { h, limpar, rico, rodape, anunciar } from './ui.js';
import { bancada } from './bancada.js';
import { desenhar } from './cortina.js';
import { serie, prever, medir, cortes, acf, diferenca, forca, quantil } from './series.js';
import { linhas, pegadas, fmt } from './grafico.js';
import * as E from './estado.js';

const op = (v, pt, en) => ({ v, t: { pt, en: en ?? pt } }), c = (id, pt, en, ops, ini, curto) => ({ id, rot: { pt, en }, ops, ini, curto }), nums = (v, f = String) => v.map(x => op(x, f(x).replace('.', ','), f(x)));
const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
function baixar(nome, blob) { const a = h('a', { href: URL.createObjectURL(blob), download: nome }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); E.ajustar('oficina', 1); }
const media = a => a.reduce((x, y) => x + y, 0) / a.length;

// ---------- ler o que a pessoa colou: uma coluna de valores, ou data e valor ----------
export function lerSerie(txt) {
  const ls = txt.replace(/^\ufeff/, '').split(/\r?\n/).map(x => x.trim()).filter(Boolean);
  const sep = ls.some(l => l.includes(';')) ? ';' : ls.some(l => l.includes('\t')) ? '\t' : ls.filter(l => l.includes(',')).length > ls.length / 2 && !ls.every(l => /^"?-?[\d.]+,\d+"?$/.test(l)) ? ',' : null;
  const num = x => { let v = x.replace(/^"|"$/g, '').replace(/\s|R\$|%/g, ''); if (v === '') return NaN; if (sep !== ',' && v.includes(',')) v = v.replace(/\./g, '').replace(',', '.'); return Number(v); };
  let linhas_ = ls.map(l => (sep ? l.split(sep) : [l]).map(x => x.trim()));
  const val = l => l.length > 1 ? l[l.length - 1] : l[0];
  let nome = null; if (linhas_.length && Number.isNaN(num(val(linhas_[0]))) && val(linhas_[0])) { nome = val(linhas_[0]).replace(/^"|"$/g, ''); linhas_ = linhas_.slice(1); }
  const y = linhas_.map(l => num(val(l))), rot = linhas_.map((l, i) => l.length > 1 ? l[0].replace(/^"|"$/g, '') : String(i + 1));
  const ruim = linhas_.findIndex((l, i) => Number.isNaN(y[i]) && val(l) !== ''); if (ruim >= 0) return { erro: 'texto', linha: ruim + 1 + (nome ? 1 : 0), valor: val(linhas_[ruim]) };
  if (y.filter(Number.isFinite).length < 12) return { erro: 'curta' }; if (y.length > 5000) return { erro: 'longa' };
  if (Number.isNaN(y[0]) || Number.isNaN(y[y.length - 1])) return { erro: 'ponta' };
  // dia vazio não é zero: entra a linha reta entre os vizinhos, e a tela avisa quantos foram
  let buracos = 0; for (let i = 0; i < y.length; i++) if (Number.isNaN(y[i])) { let f = i; while (Number.isNaN(y[f])) f++; const a = y[i - 1]; for (let k = i; k < f; k++) { y[k] = a + (y[f] - a) * (k - i + 1) / (f - i + 1); buracos++; } }
  return { y, rot, nome, buracos };
}
// o ciclo mais provável: o menor atraso cuja pegada chega perto da maior, depois de tirar a tendência
export function cicloDe(y) {
  const mx = Math.min(60, Math.floor(y.length / 3)); if (mx < 2) return 1;
  const r = acf(diferenca(y), mx).slice(2), top = Math.max(...r); if (top < Math.max(.25, 2 / Math.sqrt(y.length))) return 1;
  const m = r.findIndex(v => v >= .85 * top) + 2; return forca(y, m) > .25 ? m : 1;
}
const METODOS = [
  ['ultimo', ['Repetir o último valor', 'Repeat the last value'], () => 2], ['media', ['Média de tudo', 'Average of everything'], () => 2], ['movel', ['Média dos últimos períodos', 'Average of the last periods'], () => 3], ['deriva', ['Último valor mais a tendência', 'Last value plus the trend'], () => 3],
  ['sazonal', ['Mesmo período do ciclo passado', 'Same period of the last cycle'], m => m > 1 ? m : 1e9], ['sazderiva', ['Ciclo passado mais a tendência', 'Last cycle plus the trend'], m => m > 1 ? 2 * m : 1e9],
  ['ses', ['Suavização simples', 'Simple smoothing'], () => 4], ['holt', ['Holt amortecido', 'Damped Holt'], () => 6], ['hw', ['Holt-Winters', 'Holt-Winters'], m => m > 1 ? 2 * m + 2 : 1e9],
];
const params = (k, m) => ({ m, k: m > 1 ? m : 5, auto: k === 'holt' || k === 'hw', amort: k === 'holt' ? .9 : 1, alfa: k === 'ses' ? .3 : undefined });
export function disputar(y, m, hz, quantos) {
  const ref = m > 1 ? 'sazonal' : 'ultimo', cabe = METODOS.filter(([, , min]) => Number.isFinite(min(m)) && min(m) < 1e8), minimo = Math.max(...cabe.map(([, , f]) => f(m)), 8);
  const passo = Math.max(1, Math.min(hz, Math.floor((y.length - hz - minimo) / Math.max(1, quantos - 1)))), os = cortes(y.length, hz, quantos, passo).filter(o => o >= minimo); if (!os.length) return null;
  const tab = cabe.map(([id, nome]) => { const por = os.map(o => { const real = y.slice(o, o + hz), prev = prever(id, y.slice(0, o), hz, params(id, m)); return { mae: medir(real, prev).mae, erros: real.map((v, i) => v - prev[i]) }; }); return { id, nome, mae: media(por.map(x => x.mae)), por }; });
  const base = tab.find(x => x.id === ref); tab.forEach(x => { x.razao = x.mae / (base.mae || 1e-9); x.ganhou = x.por.filter((p, i) => p.mae < base.por[i].mae).length; }); tab.sort((a, b) => a.mae - b.mae);
  return { os, tab, base, ref };
}

// ---------- mesa 1 ----------
const EXEMPLOS = ['voos', 'pao', 'feira', 'co2'];
function mesaSerie() {
  const area = h('textarea', { id: 'of-csv', rows: '8', spellcheck: 'false', 'aria-describedby': 'of-aj' }), arq = h('input', { type: 'file', id: 'of-arq', accept: '.csv,.txt,.tsv,text/csv', class: 'visualmente-oculto' }), saida = h('div', { class: 'of-res' });
  const ERRO = { texto: x => L(`A linha ${x.linha} tem “${x.valor}” no lugar do valor. Deixe só números na última coluna.`, `Row ${x.linha} has “${x.valor}” where the value should be. Keep only numbers in the last column.`), curta: () => L('Preciso de pelo menos 12 valores, um por linha, do mais antigo para o mais novo.', 'I need at least 12 values, one per line, oldest first.'), longa: () => L('É muita coisa para esta mesa: até 5.000 linhas.', 'That\'s too much for this table: up to 5,000 rows.'), ponta: () => L('A série não pode começar nem terminar com valor vazio.', 'The series can\'t start or end with an empty value.') };
  const falha = D => { limpar(saida).append(h('p', { class: 'retorno aviso', role: 'alert' }, ERRO[D.erro](D))); };
  const por = id => { const s = serie(id); area.value = ['data;valor', ...s.y.map((v, i) => `${rotulo(s, i)};${String(v).replace('.', L(',', '.'))}`)].join('\n'); ler(); };
  const rotulo = (s, i) => { const [a, m, d] = s.ini.split('-').map(Number); return s.freq === 'M' ? new Date(Date.UTC(a, m - 1 + i, 1)).toISOString().slice(0, 7) : new Date(Date.UTC(a, m - 1, d + i)).toISOString().slice(0, 10); };
  arq.addEventListener('change', async () => { const f = arq.files[0]; arq.value = ''; if (!f) return; if (f.size > 2e6) { falha({ erro: 'longa' }); return; } area.value = await f.text(); ler(); });
  function ler() {
    const D = lerSerie(area.value); if (D.erro) { falha(D); return; }
    const sr = { nome: { pt: D.nome && !/^(valor|value|y)$/i.test(D.nome) ? D.nome : 'A sua série', en: D.nome && !/^(valor|value|y)$/i.test(D.nome) ? D.nome : 'Your series' }, un: '', y: D.y, rot: D.rot }, n = D.y.length, achado = cicloDe(D.y);
    let m = achado, hz = Math.max(1, Math.min(m > 1 ? m : 6, Math.floor(n / 5))), q = 6, sel = null;
    const campo = (id, rot, v, min, max, mudou) => h('p', {}, h('label', { for: id }, rot), h('input', { type: 'number', id, min, max, step: 1, value: v, inputmode: 'numeric', onchange: e => { const x = Math.round(Math.max(min, Math.min(max, Number(e.target.value) || min))); e.target.value = x; mudou(x); sel = null; pintar(); } }));
    const res = h('div', { role: 'status' });
    const mostra = h('p', {}, L(`${n} valores lidos, de ${D.rot[0]} a ${D.rot[n - 1]}. `, `${n} values read, from ${D.rot[0]} to ${D.rot[n - 1]}. `), D.buracos ? L(`${D.buracos} ${D.buracos > 1 ? 'vazios preenchidos' : 'vazio preenchido'} com a linha reta entre os vizinhos. `, `${D.buracos} ${D.buracos > 1 ? 'blanks' : 'blank'} filled with a straight line between neighbours. `) : '', achado > 1 ? L(`Ela parece se repetir a cada ${achado}.`, `It seems to repeat every ${achado}.`) : L('Não achei um ciclo claro. Se você sabe que existe, escreva abaixo.', 'I found no clear cycle. If you know there is one, write it below.'));
    limpar(saida).append(mostra, linhas({ s: sr, hist: D.y.slice(-Math.min(n, 240)), o: n }, { titulo: L('O que aconteceu', 'What happened'), semTabela: true }),
      n > 24 ? h('details', {}, h('summary', {}, L('Ver as pegadas da série', 'See the footprints')), pegadas(acf(D.y, Math.min(36, Math.floor(n / 3))).slice(1), 1.96 / Math.sqrt(n), m)) : null,
      h('div', { class: 'of-campos' }, campo('of-m', L('Repete a cada (1 = não repete)', 'Repeats every (1 = doesn\'t)'), m, 1, Math.max(1, Math.floor(n / 3)), x => { m = x; }), campo('of-h', L('Quantos períodos prever', 'How many periods to forecast'), hz, 1, Math.max(1, Math.floor(n / 4)), x => { hz = x; }), campo('of-q', L('Em quantas datas testar', 'How many test dates'), q, 1, 20, x => { q = x; })), res);
    function pintar() {
      const R = disputar(D.y, m, hz, q); if (!R) { limpar(res).append(h('p', { class: 'retorno aviso' }, L('A série é curta para este teste. Diminua o ciclo, o horizonte ou o número de datas.', 'The series is too short for this test. Lower the cycle, the horizon or the number of dates.'))); return; }
      const melhor = R.tab[0], esc = R.tab.find(x => x.id === sel) || melhor, prev = prever(esc.id, D.y, hz, params(esc.id, m)), todos = esc.por.flatMap(p => p.erros), dá = todos.length >= 20;
      const ab = todos.map(Math.abs), faixa = dá ? prev.map(v => [v - quantil(ab, .8), v + quantil(ab, .8)]) : null, ganho = 1 - melhor.razao, N = x => fmt(x, Math.abs(x) >= 100 ? 0 : 2);
      const par = !dá || R.os.length < 3;
      const f = linhas({ s: sr, hist: D.y.slice(-Math.min(n, Math.max(3 * m, 30, hz * 3))), o: n, prev, ...(faixa ? { faixa } : {}) }, { titulo: L(`Os próximos ${hz}, com “${esc.nome[0]}”`, `The next ${hz}, with “${esc.nome[1]}”`) });
      limpar(res).append(h('h3', {}, L('Quem errou menos', 'Who missed by less')),
        h('p', {}, melhor.id === R.ref ? L('Nenhum método ganhou do palpite simples nestas datas. Fique com ele: é barato e honesto.', 'No method beat the simple guess on these dates. Keep it: it\'s cheap and honest.') : ganho < .05 ? L('O primeiro da lista ganhou do palpite simples por menos de 5%. É pouco para trocar: pode ter sido sorte.', 'The top one beat the simple guess by less than 5%. That\'s too little to switch: it may be luck.') : L(`“${melhor.nome[0]}” errou ${Math.round(ganho * 100)}% menos que o palpite simples e ganhou dele em ${melhor.ganhou} de ${R.os.length} datas.`, `“${melhor.nome[1]}” missed by ${Math.round(ganho * 100)}% less than the simple guess and beat it on ${melhor.ganhou} of ${R.os.length} dates.`), par ? ` ${L('São poucas datas: desconfie.', 'There are few dates: be wary.')}` : ''),
        h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Erro de cada método', 'Error of each method') }, h('table', { class: 'tab-papel' }, h('caption', {}, L(`Testado em ${R.os.length} ${R.os.length > 1 ? 'datas' : 'data'}, sempre só com o passado`, `Tested on ${R.os.length} ${R.os.length > 1 ? 'dates' : 'date'}, always with only the past`)), h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, L('Método', 'Method')), h('th', { scope: 'col', class: 'num' }, L('Erro médio', 'Average error')), h('th', { scope: 'col', class: 'num' }, L('Erro ÷ erro do palpite', 'Error ÷ guess error')))),
          h('tbody', {}, R.tab.map(x => h('tr', { class: x.id === esc.id ? 'ultima' : null }, h('th', { scope: 'row' }, h('button', { type: 'button', class: 'of-met', 'aria-pressed': String(x.id === esc.id), onclick: () => { sel = x.id; pintar(); res.querySelector(`[data-m=${x.id}]`)?.focus(); }, 'data-m': x.id }, L(...x.nome)), x.id === R.ref ? h('small', {}, L(' palpite simples', ' simple guess')) : null), h('td', { class: 'num' }, N(x.mae)), h('td', { class: 'num' }, `${Math.round(x.razao * 100)}%`)))))),
        f, h('p', { class: 'small' }, faixa ? L('A faixa cobre 80% dos erros que este método cometeu nas datas testadas. O futuro pode errar mais.', 'The band covers 80% of this method\'s errors on the tested dates. The future may miss by more.') : L('Sem faixa: foram menos de 20 erros medidos, pouco para prometer uma chance.', 'No band: fewer than 20 errors were measured, too few to promise a chance.')),
        h('p', { class: 'acoes' }, botao(L('Baixar a previsão (CSV)', 'Download the forecast (CSV)'), 'tinta', () => { baixar('previsao-groundhog.csv', new Blob(['\ufeff', ['passo;previsto;de;ate', ...prev.map((v, i) => [i + 1, v, ...(faixa?.[i] || ['', ''])].map(x => typeof x === 'number' ? String(+x.toFixed(4)).replace('.', L(',', '.')) : x).join(';'))].join('\r\n')], { type: 'text/csv;charset=utf-8' })); anunciar(L('Previsão baixada.', 'Forecast downloaded.')); }),
          botao(L('Levar para o Python', 'Take it to Python'), 'vazado', () => baixar('previsao.py', new Blob([codigo(D.y, m, hz)], { type: 'text/x-python;charset=utf-8' })))));
    }
    pintar();
  }
  const codigo = (y, m, hz) => `# ${L('Previsão com statsmodels. Instale antes: pip install statsmodels', 'Forecasting with statsmodels. Install first: pip install statsmodels')}
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing

y = np.array(${JSON.stringify(y.map(v => +v.toFixed(4)))})
m, h = ${m}, ${hz}

def holt_winters(passado):
    ajuste = ExponentialSmoothing(passado, trend="add", damped_trend=True${m > 1 ? ', seasonal="add", seasonal_periods=m' : ''}).fit()
    return ajuste.forecast(h)

def palpite(passado):
    return np.array([passado[-m + i % m] for i in range(h)])

# ${L('o mesmo teste para os dois, em datas que o método não viu', 'the same test for both, on dates the method has not seen')}
erros = {"holt_winters": [], "palpite": []}
for corte in range(len(y) - ${Math.min(6, Math.max(1, Math.floor((y.length - 2 * m - 2) / hz) - 1))} * h, len(y) - h + 1, h):
    for nome, metodo in [("holt_winters", holt_winters), ("palpite", palpite)]:
        erros[nome].append(np.abs(metodo(y[:corte]) - y[corte:corte + h]).mean())
print({nome: round(float(np.mean(e)), 3) for nome, e in erros.items()})
print(holt_winters(y).round(2))
`;
  por('voos');
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-1' }, h('h2', { id: 'of-1' }, L('A sua série', 'Your series')),
    h('p', { id: 'of-aj' }, L('Cole um valor por linha, do mais antigo para o mais novo, ou data e valor separados por ponto e vírgula. Os métodos disputam nas mesmas datas. Nada sai do seu aparelho.', 'Paste one value per line, oldest first, or date and value separated by a semicolon. The methods compete on the same dates. Nothing leaves your device.')),
    h('div', { class: 'seg of-ex', role: 'group', 'aria-label': L('Séries de exemplo', 'Example series') }, EXEMPLOS.map((id, i) => h('button', { type: 'button', 'aria-pressed': String(!i), onclick: e => { e.currentTarget.parentElement.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === e.currentTarget))); por(id); } }, L(...{ voos: ['Voos no Brasil', 'Flights in Brazil'], pao: ['Pães', 'Bread'], feira: ['Feira', 'Fair'], co2: ['CO₂', 'CO₂'] }[id])))),
    h('p', { class: 'of-area' }, h('label', { for: 'of-csv' }, L('Os seus números', 'Your numbers')), area), h('p', { class: 'acoes' }, botao(L('Prever', 'Forecast'), 'tinta', ler), h('span', { class: 'of-arq' }, arq, h('label', { for: 'of-arq', class: 'btn vazado' }, L('Abrir um arquivo CSV', 'Open a CSV file')))), saida);
}

// ---------- mesa 2 ----------
const SERIES = ids => ids.map(id => { const n = serie(id).nome; return op(id, n.pt, n.en); });
const SN = [op(0, 'Não', 'No'), op(1, 'Sim', 'Yes')], pc = x => `${Math.round(x * 100)}%`;
const BANCADAS = () => [
  { id: 'prever', nome: ['Prever', 'Forecast'], graf: 'linha', colunas: ['mae', 'maeref', 'ganho'], fixos: { auto: true, cortes: 6 }, campos: [c('serie', 'Série', 'Series', SERIES(['pao', 'cafe', 'feira', 'armazem', 'co2', 'voos']), 'pao'), c('metodo', 'Método', 'Method', [op('ultimo', 'Último valor', 'Last value'), op('sazonal', 'Ciclo passado', 'Last cycle'), op('sazderiva', 'Ciclo + tendência', 'Cycle + trend'), op('holt', 'Holt'), op('hw', 'Holt-Winters')], 'sazonal'), c('h', 'Períodos à frente', 'Periods ahead', nums([1, 3, 7, 12]), 7, { pt: 'À frente', en: 'Ahead' })] },
  { id: 'pegadas', nome: ['Pegadas', 'Footprints'], graf: 'pegadas', colunas: ['r1', 'rm', 'fora'], campos: [c('serie', 'Série', 'Series', SERIES(['pao', 'passeio', 'feira', 'co2', 'manchas', 'nilo']), 'pao'), c('D', 'Diferença de um ciclo', 'One-cycle difference', SN, 0, { pt: 'Ciclo', en: 'Cycle' }), c('d', 'Diferença de um passo', 'One-step difference', SN, 0, { pt: 'Passo', en: 'Step' })] },
  { id: 'separar', nome: ['Separar', 'Split'], graf: 'barras:forca', colunas: ['forca', 'resto', 'cresce'], campos: [c('serie', 'Série', 'Series', SERIES(['pao', 'feira', 'armazem', 'co2', 'usina', 'passeio']), 'feira'), c('vezes', 'A estação', 'The season', [op(false, 'Soma', 'Adds'), op(true, 'Multiplica', 'Multiplies')], false)] },
  { id: 'estoque', nome: ['Estoque', 'Stock'], graf: 'barras:custo', colunas: ['custo', 'faltam', 'sobram'], fixos: { serie: 'pao' }, campos: [c('extra', 'Pães a mais que a previsão', 'Loaves above the forecast', nums([-10, 0, 5, 10, 20]), 0, { pt: 'A mais', en: 'Extra' }), c('cf', 'Custo de cada falta (R$)', 'Cost of each one short (R$)', nums([1, 2, 4, 8]), 4, { pt: 'Falta', en: 'Short' }), c('cs', 'Custo de cada sobra (R$)', 'Cost of each one left (R$)', nums([.5, 1, 2, 4]), 1, { pt: 'Sobra', en: 'Left' })] },
  { id: 'faixa', nome: ['Faixa', 'Range'], graf: 'linha', colunas: ['cobertura', 'largura'], campos: [c('serie', 'Série', 'Series', SERIES(['usina', 'pao']), 'usina'), c('jeito', 'De onde vem a margem', 'Where the margin comes from', [op('dentro', 'Dentro do treino', 'Inside training'), op('teste', 'Datas não vistas', 'Unseen dates')], 'dentro', { pt: 'Margem', en: 'Margin' }), c('nivel', 'Chance prometida', 'Promised chance', nums([.5, .8, .95], pc), .8, { pt: 'Promessa', en: 'Promise' }), c('h', 'Períodos à frente', 'Periods ahead', nums([1, 7, 14]), 7, { pt: 'À frente', en: 'Ahead' })] },
  { id: 'alerta', nome: ['Alerta', 'Alert'], graf: 'barras:falsos', colunas: ['falsos', 'demora'], fixos: { serie: 'erros' }, campos: [c('limiar', 'Erro estranho a partir de (desvios)', 'Strange error starts at (deviations)', nums([1.5, 2, 2.5, 3, 4]), 3, { pt: 'Limiar', en: 'Threshold' }), c('seguidos', 'Dias seguidos para tocar', 'Days in a row to ring', nums([1, 2, 3, 4]), 1, { pt: 'Seguidos', en: 'In a row' })] },
];
function mesaBancadas() {
  const B = BANCADAS(), lugar = h('div'); let atual = 'prever';
  const grupo = h('div', { class: 'of-metodos', role: 'group', 'aria-label': L('Bancada', 'Bench') }, B.map(m => h('button', { type: 'button', class: 'of-met', 'aria-pressed': String(m.id === atual), onclick: () => { atual = m.id; grupo.querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', String(B[i].id === atual))); montar(); } }, L(...m.nome))));
  const sobra = () => grupo.classList.toggle('tem-mais', grupo.scrollLeft + grupo.clientWidth < grupo.scrollWidth - 40); grupo.addEventListener('scroll', sobra); new ResizeObserver(sobra).observe(grupo);
  function montar() {
    const m = B.find(x => x.id === atual), bx = botao(L('Baixar o caderno (CSV)', 'Download the notebook (CSV)'), 'vazado mini', () => { baixar(`groundhog-${m.id}.csv`, new Blob(['\ufeff', b.csv()], { type: 'text/csv;charset=utf-8' })); anunciar(L('Caderno baixado.', 'Notebook downloaded.')); }); bx.disabled = true;
    const b = bancada({ livre: true, lab: m.id, fixos: m.fixos || {}, campos: m.campos, colunas: m.colunas, graf: m.graf, aoRodar: () => { bx.disabled = false; } });
    b.recomecar.addEventListener('click', () => { bx.disabled = true; }); limpar(lugar).append(b.el, h('p', { class: 'acoes' }, bx, b.recomecar));
  }
  montar();
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-2' }, h('h2', { id: 'of-2' }, L('Bancadas soltas', 'Free benches')), h('p', {}, L('As bancadas das missões, sem pedido marcado e com mais séries. Mude uma coisa por vez: o caderno guarda cada rodada.', 'The mission benches, with no goal set and more series. Change one thing at a time: the notebook keeps every run.')), grupo, lugar);
}

// ---------- mesa 3 ----------
function mesaCortina() {
  const lugar = h('div'), placar = h('p', { class: 'of-placar', role: 'status' }), DZ = [['pao', 7, 21], ['cafe', 7, 21], ['feira', 6, 30], ['armazem', 6, 30], ['co2', 6, 30]]; let eu = 0, ele = 0, i = 0, d;
  const conta = () => { limpar(placar).append(h('span', {}, L('Você ', 'You '), h('b', {}, String(eu))), h('span', {}, L('Palpite simples ', 'Simple guess '), h('b', {}, String(ele)))); };
  function montar() {
    const [id, hz, hist] = DZ[i++ % DZ.length]; d = desenhar({ serie: id, h: hz, hist, cortes: 5, max: 1e9, aoAbrir: r => { if (r.eu < r.ref) eu++; else ele++; conta(); } });
    limpar(lugar).append(h('p', { class: 'gr-tit' }, tx(serie(id).nome)), d.el, h('p', { class: 'acoes' }, botao(L('Outra série', 'Another series'), 'vazado', montar)));
  }
  conta(); montar();
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-3' }, h('h2', { id: 'of-3' }, L('Você contra o palpite simples', 'You against the simple guess')), h('p', {}, L('Desenhe o que vem, abra a cortina e veja quem errou menos. O palpite simples copia o ciclo passado, e é difícil de bater.', 'Draw what comes next, open the curtain and see who missed by less. The simple guess copies the last cycle, and it\'s hard to beat.')), placar, lugar);
}

export function telaOficina(raiz) {
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel oficina' }, h('h1', { tabindex: '-1' }, t('oficina')), rico(L('Aqui nada vale nota. Traga a sua série, brinque com as bancadas ou desafie o palpite simples.', 'Nothing here is graded. Bring your own series, play with the benches or challenge the simple guess.'), 'p', { class: 'lead' }), mesaSerie(), mesaBancadas(), mesaCortina()), rodape()));
  raiz.querySelector('h1').focus();
}

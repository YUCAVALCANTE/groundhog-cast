// Groundhog.cast: a oficina livre, sem nota. Mesa 1: a série da pessoa, com os métodos disputando nas mesmas datas.
// Mesa 2: as bancadas das missões, soltas. Mesa 3: desenhar contra o palpite simples, com placar.
// O arquivo da pessoa é lido e calculado aqui no aparelho. Nada dele é guardado nem enviado.
import { t, tx, L, getLang } from './i18n.js';
import { h, limpar, rico, rodape, anunciar } from './ui.js';
import { bancada } from './bancada.js';
import { desenhar } from './cortina.js';
import { serie, prever, cortes, acf, diferenca, forca } from './series.js';
import { lerSerie, preencher } from './leitura.js';
import { linhas, pegadas, fmt, dataDe, quando } from './grafico.js';
import * as E from './estado.js';

const op = (v, pt, en) => ({ v, t: { pt, en: en ?? pt } }), c = (id, pt, en, ops, ini, curto) => ({ id, rot: { pt, en }, ops, ini, curto }), nums = (v, f = String) => v.map(x => op(x, f(x).replace('.', ','), f(x)));
const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
function baixar(nome, blob) { const a = h('a', { href: URL.createObjectURL(blob), download: nome }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); E.ajustar('oficina', 1); }
const media = a => a.reduce((x, y) => x + y, 0) / a.length;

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
// Cada corte preenche os próprios buracos só com o que já tinha acontecido; e dia que não foi medido não entra na nota.
const errosEm = (id, y, o, hz, m) => { const prev = prever(id, preencher(y.slice(0, o)), hz, params(id, m)); return y.slice(o, o + hz).map((v, i) => v == null ? null : v - prev[i]); };
const minimoDe = m => Math.max(8, ...METODOS.map(([, , f]) => f(m)).filter(v => v < 1e8));
export function disputar(y, m, hz, quantos) {
  const ref = m > 1 ? 'sazonal' : 'ultimo', cabe = METODOS.filter(([, , min]) => min(m) < 1e8), minimo = minimoDe(m);
  const passo = Math.max(1, Math.min(hz, Math.floor((y.length - hz - minimo) / Math.max(1, quantos - 1)))), os = cortes(y.length, hz, quantos, passo).filter(o => o >= minimo && y.slice(o, o + hz).some(v => v != null)); if (!os.length) return null;
  const tab = cabe.map(([id, nome]) => { const por = os.map(o => media(errosEm(id, y, o, hz, m).filter(v => v != null).map(Math.abs))); return { id, nome, mae: media(por), por }; });
  const base = tab.find(x => x.id === ref); tab.forEach(x => { x.razao = base.mae ? x.mae / base.mae : x.mae ? Infinity : 1; x.ganhou = x.por.filter((p, i) => p < base.por[i]).length; }); tab.sort((a, b) => a.mae - b.mae || (b.id === ref) - (a.id === ref));
  return { os, tab, base, ref };
}
// Margem de 80% para cada distância, com a regra conformal do mundo 10: até 60 datas de corte, e sem promessa com menos de 20 erros medidos.
export function margens(id, y, m, hz, nivel = .8) {
  const o0 = minimoDe(m), fim = y.length - hz, q = Math.min(y.length > 1500 ? 30 : 60, fim - o0 + 1); if (q < 20) return null;
  const E_ = Array.from({ length: q }, (_, i) => errosEm(id, y, fim - i, hz, m)); let pior = 0; const r = [];
  for (let k = 0; k < hz; k++) { const t = E_.map(e => e[k]).filter(v => v != null).map(Math.abs).sort((a, b) => a - b); if (t.length < 20) return null; pior = Math.max(pior, t[Math.min(t.length, Math.ceil((t.length + 1) * nivel)) - 1]); r.push(pior); }
  return { r, q };
}

// ---------- mesa 1 ----------
const EXEMPLOS = ['pao', 'feira', 'co2', 'voos'];
const dec = v => String(+v.toPrecision(8)).replace('.', L(',', '.'));
const diaIso = (sr, i) => sr.rot || !sr.ini ? dataDe(sr, i) : quando(sr, i).toISOString().slice(0, { A: 4, M: 7, H: 16 }[sr.freq] || 10).replace('T', ' '); // a planilha precisa da data inteira, com o ano
const AVISO = {
  duas: a => a.n === 2 ? L('Li a vírgula como divisão entre duas colunas.', 'I read the comma as the split between two columns.') : L('Li a vírgula como parte do número, numa coluna só.', 'I read the comma as part of the number, in a single column.'),
  virgula: () => L('A vírgula separava as colunas e também os decimais. Juntei as duas últimas partes: confira abaixo.', 'Commas split the columns and the decimals too. I joined the last two parts: check below.'),
  milhar: a => L(`Li “${a.v}” como ${dec(a.lido)}, com separador de milhar.`, `I read “${a.v}” as ${dec(a.lido)}, with a thousands separator.`),
  decimal: a => L(`Li “${a.v}” como ${dec(a.lido)}, com casa decimal. Se for milhar, tire o separador.`, `I read “${a.v}” as ${dec(a.lido)}, with decimals. If it's thousands, remove the separator.`),
  ordem: () => L('As datas estavam fora de ordem. Pus da mais antiga para a mais nova.', 'The dates were out of order. I sorted them, oldest first.'),
  saltos: a => L(a.n > 1 ? `Faltavam ${a.n} datas no meio. Deixei essas datas vazias.` : 'Faltava 1 data no meio. Deixei essa data vazia.', a.n > 1 ? `${a.n} dates were missing in between. I left them empty.` : '1 date was missing in between. I left it empty.'),
  pontas: a => L(a.n > 1 ? `Tirei ${a.n} linhas vazias do começo ou do fim.` : 'Tirei 1 linha vazia do começo ou do fim.', a.n > 1 ? `I removed ${a.n} empty rows from the start or the end.` : 'I removed 1 empty row from the start or the end.'),
  uteis: () => L('Só há dias úteis, e tratei a semana como de cinco dias.', 'There are only working days, so I treated the week as five days long.'),
  irregular: () => L('As datas não andam de tanto em tanto. Tratei os valores como uma fila, um depois do outro.', 'The dates don\'t move at a steady pace. I treated the values as a queue, one after another.'),
};
const ERRO = {
  texto: x => L(`A linha ${x.linha} tem “${x.valor}” no lugar do valor. Escreva um número ali, ou deixe vazio se ninguém mediu.`, `Row ${x.linha} has “${x.valor}” where the value should be. Write a number there, or leave it empty if nobody measured it.`),
  data: x => L(`Não entendi a data “${x.valor}”, na linha ${x.linha}. Use dia/mês/ano ou ano-mês-dia.`, `I couldn't read the date “${x.valor}”, on row ${x.linha}. Use month/day/year or year-month-day.`),
  repetida: x => L(`A data “${x.valor}” aparece duas vezes, nas linhas ${x.linhas[0]} e ${x.linhas[1]}. Some as duas ou fique com uma: só você sabe qual é o certo.`, `The date “${x.valor}” appears twice, on rows ${x.linhas[0]} and ${x.linhas[1]}. Add them up or keep one: only you know which is right.`),
  colunas: x => L(`A linha ${x.linha} tem ${x.tem} partes, e as outras têm ${x.espera}. Se a vírgula é decimal, separe as colunas com ponto e vírgula.`, `Row ${x.linha} has ${x.tem} parts, and the others have ${x.espera}. If the comma is a decimal, separate the columns with semicolons.`),
  mistura: x => L(`A linha ${x.linhas[0]} usa ponto (“${x.valores[0]}”) e a linha ${x.linhas[1]} usa vírgula (“${x.valores[1]}”). Use um só jeito de escrever o decimal.`, `Row ${x.linhas[0]} uses a point (“${x.valores[0]}”) and row ${x.linhas[1]} uses a comma (“${x.valores[1]}”). Use just one way to write decimals.`),
  vazia: x => L(`Há ${x.n} valores vazios em ${x.de}. Com mais da metade faltando, qualquer previsão seria inventada.`, `${x.n} of ${x.de} values are empty. With more than half missing, any forecast would be made up.`),
  curta: () => L('Preciso de pelo menos 12 valores, um por linha, do mais antigo para o mais novo.', 'I need at least 12 values, one per line, oldest first.'), longa: () => L('É muita coisa para esta mesa: até 5.000 linhas.', 'That\'s too much for this table: up to 5,000 rows.'),
};
function mesaSerie() {
  const area = h('textarea', { id: 'of-csv', rows: '8', spellcheck: 'false', 'aria-describedby': 'of-aj' }), arq = h('input', { type: 'file', id: 'of-arq', accept: '.csv,.txt,.tsv,text/csv', class: 'visualmente-oculto' }), saida = h('div', { class: 'of-res' });
  const falha = D => { limpar(saida).append(h('p', { class: 'retorno aviso', role: 'alert' }, ERRO[D.erro](D))); };
  let textoVoos = null; const por = id => { const s = serie(id); area.value = [L('data;valor', 'date;value'), ...s.y.map((v, i) => `${rotulo(s, i)};${String(v).replace('.', L(',', '.'))}`)].join('\n'); if (id === 'voos') textoVoos = area.value; ler(null, tx(s.un)); };
  const rotulo = (s, i) => { const [a, m, d] = s.ini.split('-').map(Number); return s.freq === 'M' ? new Date(Date.UTC(a, m - 1 + i, 1)).toISOString().slice(0, 7) : new Date(Date.UTC(a, m - 1, d + i)).toISOString().slice(0, 10); };
  arq.addEventListener('change', async () => { const f = arq.files[0]; arq.value = ''; if (!f) return; if (f.size > 2e6) { falha({ erro: 'longa' }); return; } area.value = await f.text(); ler(); });
  function ler(coluna = null, un = '', virgula = null) {
    const D = lerSerie(area.value, { en: getLang() === 'en', coluna, virgula }); if (D.erro) { falha(D); return; }
    const sr = { ...D.serie, nome: { pt: D.nome || 'A sua série', en: D.nome || 'Your series' }, un }, n = D.y.length, cheia = preencher(D.y), achado = cicloDe(cheia);
    const voos = textoVoos !== null && area.value === textoVoos; let m = achado, hz = Math.max(1, Math.min(m > 1 ? m : 6, Math.floor(n / 5))), q = 6, sel = null;
    const campo = (id, rot, v, min, max, mudou) => h('p', {}, h('label', { for: id }, rot), h('input', { type: 'number', id, min, max, step: 1, value: v, inputmode: 'numeric', onchange: e => { const x = Math.round(Math.max(min, Math.min(max, Number(e.target.value) || min))); e.target.value = x; mudou(x); sel = null; pintar(); } }));
    const res = h('div', { role: 'status' }), qual = D.colunas.length > 1 ? h('p', { class: 'of-col' }, h('label', { for: 'of-col' }, L('Coluna a prever', 'Column to forecast')), h('select', { id: 'of-col', onchange: e => { ler(Number(e.target.value), un, virgula); saida.querySelector('#of-col')?.focus(); } }, D.colunas.map(c => h('option', { value: String(c.i), selected: c.i === D.coluna || null }, /^\d+$/.test(c.nome) ? L(`${c.nome}ª coluna`, `Column ${c.nome}`) : c.nome)))) : null;
    const avisos = [...D.avisos.map(a => AVISO[a.t](a)), D.vazios ? L(D.vazios > 1 ? `${D.vazios} valores vazios. Para calcular, uso a linha reta entre os vizinhos; na nota dos métodos, eles não contam.` : '1 valor vazio. Para calcular, uso a linha reta entre os vizinhos; na nota dos métodos, ele não conta.', D.vazios > 1 ? `${D.vazios} empty values. For the sums I use a straight line between neighbours; they don't count in the methods' scores.` : '1 empty value. For the sums I use a straight line between neighbours; it doesn\'t count in the methods\' scores.') : null].filter(Boolean);
    const duas = D.avisos.find(a => a.t === 'duas'), trocar = duas && !lerSerie(area.value, { en: getLang() === 'en', virgula: 3 - duas.n }).erro ? h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn vazado mini', id: 'of-virg', onclick: () => { ler(null, un, 3 - duas.n); saida.querySelector('#of-virg')?.focus(); } }, duas.n === 2 ? L('É um número só: juntar', 'It\'s a single number: join') : L('São duas colunas: separar', 'They\'re two columns: split'))) : '';
    const comData = D.amostra.some(a => a.rot != null), lido = h('div', { class: 'of-lido' }, h('table', { class: 'tab-papel' }, h('caption', {}, L('Foi assim que eu li estas linhas', 'This is how I read these rows')), h('thead', {}, h('tr', {}, comData ? h('th', { scope: 'col' }, L('Data', 'Date')) : null, h('th', { scope: 'col' }, L('Você escreveu', 'You wrote')), h('th', { scope: 'col', class: 'num' }, L('Eu li', 'I read')))),
      h('tbody', {}, D.amostra.map(a => h('tr', {}, comData ? h('td', {}, a.rot) : null, h('td', {}, h('code', {}, a.txt || L('(vazio)', '(empty)'))), h('td', { class: 'num' }, a.v == null ? L('vazio', 'empty') : dec(a.v)))))), avisos.length ? h('ul', { class: 'of-avisos' }, avisos.map(a => h('li', {}, a))) : null);
    limpar(saida).append(h('p', {}, L(`${n} períodos lidos, de ${dataDe(sr, 0)} a ${dataDe(sr, n - 1)}. `, `${n} periods read, from ${dataDe(sr, 0)} to ${dataDe(sr, n - 1)}. `), achado > 1 ? L(`A série parece se repetir a cada ${achado}.`, `The series seems to repeat every ${achado}.`) : L('Não achei um ciclo claro. Se você sabe que existe, escreva abaixo.', 'I found no clear cycle. If you know there is one, write it below.')), lido, trocar, qual || '', linhas({ s: sr, hist: D.y.slice(-Math.min(n, 240)), o: n }, { titulo: L('O que aconteceu', 'What happened'), semTabela: true }),
      n > 24 ? h('details', {}, h('summary', {}, L('Ver as pegadas da série', 'See the footprints')), pegadas(acf(cheia, Math.min(36, Math.floor(n / 3))).slice(1), 1.96 / Math.sqrt(n), m)) : '',
      h('div', { class: 'of-campos' }, campo('of-m', L('Repete a cada (1 = não repete)', 'Repeats every (1 = doesn\'t)'), m, 1, Math.max(1, Math.floor(n / 3)), x => { m = x; }), campo('of-h', L('Quantos períodos prever', 'How many periods to forecast'), hz, 1, Math.max(1, Math.floor(n / 4)), x => { hz = x; }), campo('of-q', L('Em quantas datas testar', 'How many test dates'), q, 1, 20, x => { q = x; })), res);
    const olho = new ResizeObserver(([e]) => { const tb = e.target.firstElementChild; tb.classList.remove('em-blocos'); tb.classList.toggle('em-blocos', e.target.scrollWidth > e.target.clientWidth + 1); });
    function pintar() {
      const R = disputar(D.y, m, hz, q); if (!R) { limpar(res).append(h('p', { class: 'retorno aviso' }, L('A série é curta para este teste. Diminua o ciclo, o horizonte ou o número de datas.', 'The series is too short for this test. Lower the cycle, the horizon or the number of dates.'))); return; }
      const melhor = R.tab[0], esc = R.tab.find(x => x.id === sel) || melhor, prev = prever(esc.id, cheia, hz, params(esc.id, m)), mg = margens(esc.id, D.y, m, hz), faixa = mg ? prev.map((v, i) => [v - mg.r[i], v + mg.r[i]]) : null, ganho = 1 - melhor.razao;
      const f = linhas({ s: sr, hist: D.y.slice(-Math.min(n, Math.max(3 * m, 30, hz * 3))), o: n, prev, ...(faixa ? { faixa } : {}) }, { titulo: L(`Os próximos ${hz}, com “${esc.nome[0]}”`, `The next ${hz}, with “${esc.nome[1]}”`) });
      limpar(res).append(h('h3', {}, L('Quem errou menos', 'Who missed by less')), voos ? h('p', { class: 'retorno aviso' }, L('Cuidado com este exemplo: o passado inclui 2020 e 2021, e aqui a pandemia entra sem marca. Isso atrapalha os métodos com estação, e a ordem da lista muda conforme as datas do teste. No projeto final, você marca a crise e a estação volta a ganhar.', 'Careful with this example: the past includes 2020 and 2021, and here the pandemic goes in unmarked. That hurts the seasonal methods, and the ranking changes with the test dates. In the final project, you mark the crisis and the season wins again.')) : null,
        h('p', {}, melhor.id === R.ref || ganho <= 0 ? L('Nenhum método ganhou do palpite simples nestas datas. Fique com ele: é barato e honesto.', 'No method beat the simple guess on these dates. Keep it: it\'s cheap and honest.') : ganho < .05 ? L('O primeiro da lista ganhou do palpite simples por menos de 5%. É pouco para trocar: pode ter sido sorte.', 'The top one beat the simple guess by less than 5%. That\'s too little to switch: it may be luck.') : L(`“${melhor.nome[0]}” errou ${Math.round(ganho * 100)}% menos que o palpite simples e ganhou dele em ${melhor.ganhou} de ${R.os.length} datas.`, `“${melhor.nome[1]}” missed by ${Math.round(ganho * 100)}% less than the simple guess and beat it on ${melhor.ganhou} of ${R.os.length} dates.`), R.os.length < 3 ? ` ${L('São poucas datas: desconfie.', 'There are few dates: be wary.')}` : ''),
        h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Erro de cada método', 'Error of each method') }, h('table', { class: 'tab-papel of-tab' }, h('caption', {}, L(`Testado em ${R.os.length} ${R.os.length > 1 ? 'datas' : 'data'}, sempre só com o passado`, `Tested on ${R.os.length} ${R.os.length > 1 ? 'dates' : 'date'}, always with only the past`)), h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, L('Método', 'Method')), h('th', { scope: 'col', class: 'num' }, L('Erro médio', 'Average error')), h('th', { scope: 'col', class: 'num' }, L('Contra o palpite', 'Against the guess')))),
          h('tbody', {}, R.tab.map(x => h('tr', { class: x.id === esc.id ? 'ultima' : null }, h('th', { scope: 'row' }, h('button', { type: 'button', class: 'of-met', 'aria-pressed': String(x.id === esc.id), onclick: () => { sel = x.id; pintar(); res.querySelector(`[data-m=${x.id}]`)?.focus(); }, 'data-m': x.id }, L(...x.nome)), x.id === R.ref ? h('small', {}, L(' palpite simples', ' simple guess')) : null), h('td', { class: 'num', 'data-rot': L('Erro médio', 'Average error') }, fmt(x.mae)), h('td', { class: 'num', 'data-rot': L('Contra o palpite', 'Against the guess') }, Number.isFinite(x.razao) ? `${Math.round(x.razao * 100)}%` : '—')))))),
        f, h('p', { class: 'small' }, faixa ? L(`A faixa de 80% tem uma margem para cada distância, medida em ${mg.q} datas de corte desta série. O futuro pode errar mais.`, `The 80% band has one margin per distance, measured at ${mg.q} cut dates of this series. The future may miss by more.`) : L('Sem faixa: a série não deu 20 erros medidos em cada distância, e menos que isso é pouco para prometer uma chance.', 'No band: the series didn\'t give 20 measured errors at each distance, and fewer than that is too few to promise a chance.')),
        h('p', { class: 'acoes' }, botao(L('Baixar a previsão (CSV)', 'Download the forecast (CSV)'), 'tinta', () => { baixar('previsao-groundhog.csv', new Blob(['\ufeff', [L('data;previsto;de;ate', 'date,forecast,from,to'), ...prev.map((v, i) => [diaIso(sr, n + i), dec(v), ...(faixa?.[i].map(dec) || ['', ''])].join(L(';', ',')))].join('\r\n')], { type: 'text/csv;charset=utf-8' })); anunciar(L('Previsão baixada.', 'Forecast downloaded.')); }),
          botao(L('Levar para o Python', 'Take it to Python'), 'vazado', () => baixar('previsao.py', new Blob([codigo(D.y, m, hz)], { type: 'text/x-python;charset=utf-8' })))));
      const cx = res.querySelector('.tab-rolagem'); olho.disconnect(); olho.observe(cx);
    }
    pintar();
  }
  const codigo = (y, m, hz) => { const furo = y.some(v => v == null), q = Math.max(1, Math.min(6, Math.floor((y.length - 2 * m - 2) / hz))); return `# ${L('Previsão com statsmodels. Instale antes: pip install statsmodels', 'Forecasting with statsmodels. Install first: pip install statsmodels')}
import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

nan = np.nan
y = np.array([${y.map(v => v == null ? 'nan' : +v.toPrecision(10)).join(', ')}], dtype=float)
m, h = ${m}, ${hz}

def holt_winters(passado):
${furo ? `    # ${L('preenche os vazios só com o que já tinha acontecido', 'fill the gaps using only what had already happened')}
    passado = pd.Series(passado).interpolate().ffill().bfill().to_numpy()
` : ''}    ajuste = ExponentialSmoothing(passado, trend="add", damped_trend=True${m > 1 ? ', seasonal="add", seasonal_periods=m' : ''}).fit()
    return ajuste.forecast(h)

def palpite(passado):
${furo ? '    passado = pd.Series(passado).interpolate().ffill().bfill().to_numpy()\n' : ''}    return np.array([passado[-m + i % m] for i in range(h)])

# ${L('o mesmo teste para os dois, em datas que o método não viu', 'the same test for both, on dates the method has not seen')}
erros = {"holt_winters": [], "palpite": []}
for corte in range(len(y) - ${q} * h, len(y) - h + 1, h):
    for nome, metodo in [("holt_winters", holt_winters), ("palpite", palpite)]:
        erros[nome].append(np.nanmean(np.abs(metodo(y[:corte]) - y[corte:corte + h])))
casas = max(2, 3 - int(np.floor(np.log10(np.nanmax(np.abs(y)) or 1))))  # ${L('série miúda pede mais casas', 'a tiny series needs more decimals')}
print({nome: round(float(np.mean(e)), casas + 1) for nome, e in erros.items()})
print([round(float(v), casas) for v in holt_winters(y)])
`; };
  por('pao');
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-1' }, h('h2', { id: 'of-1' }, L('A sua série', 'Your series')),
    h('p', { id: 'of-aj' }, L('Cole um valor por linha, do mais antigo para o mais novo, ou uma tabela com data e valor. Deixe vazio o que ninguém mediu. Os métodos disputam nas mesmas datas, e nada sai do seu aparelho.', 'Paste one value per line, oldest first, or a table with date and value. Leave empty whatever nobody measured. The methods compete on the same dates, and nothing leaves your device.')),
    h('div', { class: 'seg of-ex', role: 'group', 'aria-label': L('Séries de exemplo', 'Example series') }, EXEMPLOS.map((id, i) => h('button', { type: 'button', 'aria-pressed': String(!i), onclick: e => { e.currentTarget.parentElement.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === e.currentTarget))); por(id); } }, L(...{ voos: ['Voos no Brasil', 'Flights in Brazil'], pao: ['Pães', 'Bread'], feira: ['Feira', 'Fair'], co2: ['CO₂', 'CO₂'] }[id])))),
    h('p', { class: 'of-area' }, h('label', { for: 'of-csv' }, L('Os seus números', 'Your numbers')), area), h('p', { class: 'acoes' }, botao(L('Prever', 'Forecast'), 'tinta', () => ler()), h('span', { class: 'of-arq' }, arq, h('label', { for: 'of-arq', class: 'btn vazado' }, L('Abrir um arquivo CSV', 'Open a CSV file')))), saida);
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

// Groundhog.cast: os três exercícios da linha do tempo.
//   desenhar  a pessoa desenha a previsão à mão, abre a cortina e vê o erro ao lado do palpite simples
//   cortina   o mesmo teste repetido em várias datas de corte; cada passo vira uma linha da tabela, e só então se escolhe o método
//   disco     girar o disco até os ciclos ficarem um sobre o outro e dizer de quantos em quantos períodos a série se repete
import { t, tx, L } from './i18n.js';
import { h, s, rico, limpar, anunciar } from './ui.js';
import { serie, prever, medir, cortes, forca } from './series.js';
import { linhas, fmt, dataDe, ROT } from './grafico.js';

let n0 = 0;
const err = x => fmt(x, x < 3 ? 2 : 1); // erro pequeno (em milhões) precisa de duas casas
const contas = ex => { const sr = serie(ex.serie), m = ex.m ?? sr.m; return { sr, m, os: cortes(sr.y.length - (ex.pula || 0), ex.h, ex.cortes || 4, ex.passo) }; };
export const refDe = ex => o => { const { sr, m } = contas(ex); return prever(ex.ref || 'sazonal', sr.y.slice(0, o), ex.h, { m }); };

export function desenhar(ex) {
  const { sr, os } = contas(ex), id = ++n0, palco = h('div', { class: 'dz-palco' }), regua = h('div', { class: 'dz-regua' }), fim = h('div', { class: 'dz-fim', role: 'status' });
  let vez = 0, aberta = false, vista = false, travado = false, v = [], res = null;
  const visto = sr.y.slice(0, os[os.length - 1]), topo = Math.ceil(Math.max(...visto) * 1.15 / 10) * 10, base = Math.max(0, Math.floor(Math.min(...visto) * .8 / 10) * 10);
  function pintar() {
    const o = os[vez], g = { s: sr, o, hist: sr.y.slice(Math.max(0, o - (ex.hist || 21)), o), h: ex.h, mao: v, ...(aberta ? { real: sr.y.slice(o, o + ex.h), ref: refDe(ex)(o) } : {}) };
    const f = linhas({ ...g, real: g.real || [], ref: g.ref || [], abrindo: aberta && !vista, desenhando: !aberta }, { semTabela: !aberta });
    vista = aberta; limpar(palco).append(f);
    if (!aberta && !travado) arrastar(f);
  }
  // com o mouse ou o dedo, a linha vai aonde se toca; por teclado, cada período tem a sua régua
  function arrastar(f) {
    const svg = f.querySelector('svg'); svg.classList.add('dz-pega');
    const por = ev => { const e = f.escala, b = svg.getBoundingClientRect(), x = (ev.clientX - b.left) / b.width * e.W, y = (ev.clientY - b.top) / b.height * e.H, k = Math.floor((x - e.x0) / (e.x1 - e.x0) * (e.nh + ex.h)) - e.nh; if (k < 0 || k >= ex.h) return; mudar(k, Math.round(Math.min(topo, Math.max(base, e.inv(y))))); };
    svg.addEventListener('pointerdown', ev => { const e = f.escala, b = svg.getBoundingClientRect(); if ((ev.clientX - b.left) / b.width * e.W < e.x0 + (e.x1 - e.x0) * e.nh / (e.nh + ex.h)) return; ev.preventDefault(); por(ev); });
  }
  const mudar = (k, x) => { v[k] = x; const i = regua.querySelectorAll('input')[k]; i.value = x; i.nextElementSibling.textContent = fmt(x); pintar(); };
  function montar() {
    const o = os[vez]; aberta = false; res = null; v = Array.from({ length: ex.h }, () => Math.round(sr.y.slice(o - 2 * (ex.m ?? sr.m), o).reduce((a, b) => a + b, 0) / (2 * (ex.m ?? sr.m)))); fim.replaceChildren();
    limpar(regua).append(v.map((x, k) => { const q = `dz${id}-${k}`; return h('div', { class: 'dz-item' }, h('label', { for: q }, dataDe(sr, o + k)), h('input', { type: 'range', id: q, min: base, max: topo, step: 1, value: x, oninput: e => { v[k] = Number(e.target.value); e.target.nextElementSibling.textContent = fmt(v[k]); pintar(); } }), h('output', { for: q }, fmt(x))); }));
    bt.textContent = L('Abrir a cortina', 'Open the curtain'); pintar();
  }
  function abrir() {
    if (aberta) { vez = (vez + 1) % os.length; montar(); return; }
    const o = os[vez], real = sr.y.slice(o, o + ex.h); aberta = true; res = { eu: medir(real, v).mae, ref: medir(real, refDe(ex)(o)).mae };
    regua.querySelectorAll('input').forEach(i => { i.disabled = true; }); pintar(); bt.textContent = L('Tentar em outra data', 'Try another date');
    limpar(fim).append(h('p', { class: 'dz-placar' }, h('span', {}, ROT.mao(), ' ', h('b', {}, err(res.eu))), h('span', {}, ROT.ref(), ' ', h('b', {}, err(res.ref)))), h('p', { class: 'small' }, L(`Erro médio, em ${tx(sr.un)}. Quanto menor, melhor.`, `Average error, in ${tx(sr.un)}. Lower is better.`)));
    ex.aoAbrir?.(res);
    anunciar(L(`Cortina aberta. Seu erro médio: ${err(res.eu)}. Palpite simples: ${err(res.ref)}.`, `Curtain open. Your average error: ${err(res.eu)}. Simple guess: ${err(res.ref)}.`));
  }
  const bt = h('button', { type: 'button', class: 'btn tinta dz-abrir', onclick: () => { if (!travado) abrir(); } });
  montar();
  return {
    el: h('div', { class: 'dz' }, palco, h('p', { class: 'instrucao' }, L('Toque na parte do futuro para puxar a linha, ou use as réguas.', 'Tap the future side to pull the line, or use the sliders.')), regua, bt, fim), focar: () => regua.querySelector('input'),
    conferir() {
      if (!aberta) return { vazio: L('Desenhe a sua previsão e abra a cortina antes de verificar.', 'Draw your forecast and open the curtain before checking.') };
      const ok = res.eu <= ex.max; return { ok, quase: res.eu <= ex.max * 1.5, detalhe: `erro ${res.eu.toFixed(1)}`, msg: ok ? null : L(`Seu erro médio foi ${err(res.eu)}; o pedido é até ${fmt(ex.max)}. Toque em “Tentar em outra data”: esta você já viu.`, `Your average error was ${err(res.eu)}; the goal is ${fmt(ex.max)} or less. Tap “Try another date”: you've already seen this one.`) };
    },
    travar() { travado = true; bt.disabled = true; },
  };
}

export const placar = ex => { const { sr, m, os } = contas(ex); return os.map(o => { const real = sr.y.slice(o, o + ex.h); return { o, real, es: ex.metodos.map(k => { const prev = prever(k.metodo, sr.y.slice(0, o), ex.h, { m, ...k }); return { prev, mae: medir(real, prev).mae }; }) }; }); };
export function cortina(ex) {
  const { sr } = contas(ex), P = placar(ex), id = ++n0, palco = h('div', { class: 'dz-palco' }), cad = h('div'), escolha = h('fieldset', { class: 'ms-campo um', hidden: true }, h('legend', {}, L('Depois de todas as datas, qual método você levaria?', 'After all the dates, which method would you take?')));
  let vez = -1, aberta = true, abriu = false, travado = false, sel = null;
  ex.metodos.forEach((k, i) => { const q = `ct${id}-${i}`; escolha.append(h('div', { class: 'ms-op' }, h('input', { type: 'radio', name: `ct${id}`, id: q, value: String(i), onchange: () => { sel = i; } }), h('label', { for: q }, tx(k.nome)))); });
  const nomes = { prev: tx(ex.metodos[0].nome), ref: tx(ex.metodos[1].nome) };
  function pintar() {
    const l = P[Math.max(0, vez)], g = { s: sr, o: l.o, hist: sr.y.slice(Math.max(0, l.o - (ex.hist || 28)), l.o), h: ex.h, prev: l.es[0].prev, ref: l.es[1].prev, real: aberta && vez >= 0 ? l.real : [], fechada: !aberta || vez < 0, abrindo: abriu }; abriu = false;
    limpar(palco).append(linhas(g, { nomes }));
    const ate = aberta ? vez : vez - 1, vis = P.slice(0, ate + 1);
    limpar(cad).append(vis.length ? h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Erro em cada data', 'Error at each date') }, h('table', { class: 'tab-papel ct-tab' }, h('caption', {}, L('Erro médio em cada data de corte', 'Average error at each cut date')), h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, L('Cortina em', 'Curtain at')), ex.metodos.map(k => h('th', { scope: 'col', class: 'num' }, tx(k.nome))))),
      h('tbody', {}, vis.map(x => { const mn = Math.min(...x.es.map(e => e.mae)); return h('tr', {}, h('th', { scope: 'row' }, dataDe(sr, x.o)), x.es.map(e => h('td', { class: `num${e.mae === mn ? ' menor' : ''}` }, err(e.mae), e.mae === mn ? h('span', { class: 'visualmente-oculto' }, L(' (menor)', ' (lowest)')) : null))); }),
        vis.length === P.length ? h('tr', { class: 'ultima' }, h('th', { scope: 'row' }, L('Média', 'Average')), ex.metodos.map((_, i) => h('td', { class: 'num' }, err(media(i))))) : null))) : null);
    bt.textContent = vez < 0 || !aberta ? L('Abrir a cortina', 'Open the curtain') : vez < P.length - 1 ? L('Ir para a próxima data', 'Go to the next date') : L('Todas as datas abertas', 'All dates opened');
    bt.disabled = travado || vez === P.length - 1 && aberta; if (bt.disabled) escolha.hidden = false;
  }
  const media = i => P.reduce((a, l) => a + l.es[i].mae, 0) / P.length;
  const bt = h('button', { type: 'button', class: 'btn tinta ct-abrir', onclick: () => {
    if (travado) return; if (vez < 0) { vez = 0; aberta = true; } else if (aberta) { vez++; aberta = false; } else aberta = true;
    abriu = aberta; pintar(); if (aberta) anunciar(`${dataDe(sr, P[vez].o)}. ${ex.metodos.map((k, i) => `${tx(k.nome)}: ${err(P[vez].es[i].mae)}`).join('; ')}`);
  } });
  pintar();
  return {
    el: h('div', { class: 'dz' }, palco, bt, cad, escolha), focar: () => bt,
    conferir() {
      if (vez < P.length - 1 || !aberta) return { vazio: L(`Abra a cortina nas ${P.length} datas antes de escolher.`, `Open the curtain at all ${P.length} dates before choosing.`) };
      if (sel == null) return { vazio: t('escolhaUma') };
      const ok = sel === ex.certa; return { ok, detalhe: `metodo ${sel}`, porque: ok ? null : ex.porque || L('Olhe a linha da média: uma data boa não paga várias ruins.', 'Look at the average row: one good date doesn\'t pay for several bad ones.') };
    },
    travar() { travado = true; bt.disabled = true; escolha.querySelectorAll('input').forEach(i => { i.disabled = true; }); },
  };
}

export const ajuste = (ex, m) => forca(serie(ex.serie).y, m);
// os setores do disco, pintados um sim e um não, com o número na borda
const setores = m => Array.from({ length: m }, (_, i) => { const a = k => (i + k - .5) / m * 2 * Math.PI - Math.PI / 2, P = (k, r) => `${(110 + r * Math.cos(a(k))).toFixed(1)} ${(110 + r * Math.sin(a(k))).toFixed(1)}`, [x, y] = P(.5, 95).split(' ').map(Number); return s('g', {}, s('path', { d: `M110 110L${P(0, 102)}A102 102 0 ${m < 2 ? 1 : 0} 1 ${P(1, 102)}Z`, class: `ds-setor s${m % 2 && i === m - 1 ? 2 : i % 2}` }), s('text', { x, y: y + 3.4, 'text-anchor': 'middle', class: 'ds-num' }, String(i + 1))); });
export function disco(ex) {
  const sr = serie(ex.serie), y = sr.y.slice(-(ex.pontos || 84)), id = `ds${++n0}`; let m = ex.ini, mexeu = false;
  const roda = h('div', { class: 'ds-roda' }), saida = h('output', { for: id, class: 'ds-n' }), entrada = h('input', { type: 'range', id, 'aria-labelledby': `${id}-r`, min: ex.min, max: ex.max, step: 1, value: m, oninput: () => { m = Number(entrada.value); mexeu = true; pintar(); } });
  function pintar() {
    const lo = Math.min(...y), hi = Math.max(...y), voltas = Math.ceil(y.length / m), P = (i, v) => { const a = (i % m) / m * 2 * Math.PI - Math.PI / 2, r = 26 + (v - lo) / (hi - lo || 1) * 58; return [110 + r * Math.cos(a), 110 + r * Math.sin(a)]; }, f = Math.round(ajuste(ex, m) * 100);
    limpar(roda).append(s('svg', { viewBox: '0 0 220 220', role: 'img', 'aria-label': L(`Disco com ${m} partes. Encaixe de ${f}%.`, `Disc with ${m} parts. ${f}% fit.`) }, s('path', { d: 'M110 0A110 110 0 0 1 148 6.800L151 1.500Q166 -2 176 9L171 18A110 110 0 1 1 110 0Z', class: 'ds-cartao' }), s('circle', { cx: 110, cy: 110, r: 106.500, class: 'ds-onda' }), s('circle', { cx: 110, cy: 110, r: 102, class: 'ds-papel' }), setores(m),
      Array.from({ length: voltas }, (_, k) => s('path', { d: y.slice(k * m, (k + 1) * m + 1).map((v, i) => `${i ? 'L' : 'M'}${P(i, v).map(c => c.toFixed(1)).join(' ')}`).join(''), class: 'ds-volta' })), s('circle', { cx: 110, cy: 110, r: 11, class: 'ds-ilhos' }), s('circle', { cx: 110, cy: 110, r: 7.500, class: 'ds-ilhos-b' }), s('path', { d: 'M105.500 107.500Q110 103 114.500 107.500', class: 'ds-brilho' })));
    saida.textContent = String(m); medidor.textContent = L(`Encaixe dos ciclos: ${f}%`, `Cycle fit: ${f}%`); barra.setAttribute('width', String(Math.max(1, f)));
  }
  const medidor = h('p', { class: 'ds-med', role: 'status' }), barra = s('rect', { x: 0, y: 0, width: 1, height: 8, class: 'ds-barra' });
  const passo = d => h('button', { type: 'button', class: 'btn vazado mini', 'aria-label': d < 0 ? L('Um a menos', 'One less') : L('Um a mais', 'One more'), onclick: () => { entrada.value = m + d; m = Number(entrada.value); mexeu = true; pintar(); anunciar(`${m}. ${medidor.textContent}`); } }, d < 0 ? '−' : '+');
  pintar();
  return {
    el: h('div', { class: 'dz ds' }, roda, h('div', { class: 'ds-lado' }, rico(ex.rotulo || L('Partes do disco', 'Disc parts'), 'p', { class: 'ds-rot', id: `${id}-r` }), h('div', { class: 'ds-cont' }, passo(-1), entrada, passo(1), saida), medidor, s('svg', { viewBox: '0 0 100 8', class: 'ds-medsvg', preserveAspectRatio: 'none', 'aria-hidden': 'true' }, s('rect', { x: 0, y: 0, width: 100, height: 8, class: 'ds-fundo' }), barra), h('p', { class: 'small' }, L('Cada volta do disco é um ciclo. Quando o tamanho está certo, as linhas caem umas sobre as outras.', 'Each turn of the disc is one cycle. When the size is right, the lines fall on top of each other.')))),
    focar: () => entrada,
    conferir() { if (!mexeu) return { vazio: L('Gire o disco antes de verificar.', 'Turn the disc before checking.') }; const ok = m === ex.certo; return { ok, quase: Math.abs(m - ex.certo) === 1, detalhe: `disco ${m}`, porque: ok ? null : m % ex.certo === 0 ? L(`Encaixa porque ${m} é ${m / ex.certo} ciclos juntos. Procure o menor tamanho que encaixa.`, `It fits because ${m} is ${m / ex.certo} cycles together. Look for the smallest size that fits.`) : L('As linhas ainda se cruzam. Procure o encaixe mais alto.', 'The lines still cross. Look for the highest fit.') }; },
    travar() { entrada.disabled = true; },
  };
}

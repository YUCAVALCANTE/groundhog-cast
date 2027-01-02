// Groundhog.cast: projeto final, "O almanaque de Seis Semanas". Treze passos sem dica: Python, revisão de código, cortina, bancadas e decisões, com os voos reais do Brasil.
// Cada passo registrado fica salvo (rascunho); dá para voltar um passo. No fim abre a última cortina, com os seis meses que ninguém usou, e a página do almanaque sai com os números da pessoa.
// Aprovado, entra em missoes['projeto-final'] = { concluida, nota } (o banco confere no certificado).
import { t, tx, L } from './i18n.js';
import { h, rico, ricoBlocos, fala, anunciar, limpar, rodape, cena, bicho } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { contexto, montarExercicio } from './exercicios.js';
import { guia } from './mascote.js';
import { som } from './sons.js';
import { ev } from './metricas.js';
import { totalFeitas, proximaMissao } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';
import { serie, tabelado, medir } from './series.js';
import { linhas, dataDe, fmt } from './grafico.js';

const DIM = () => ({ serie: L('Série', 'Series'), validacao: L('Validação', 'Validation'), modelo: L('Modelo', 'Model'), decisao: L('Decisão', 'Decision') });
const BANCADA = () => L('na mesa', 'hands-on');
const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
const maximo = d => d.pontos || Math.max(...d.opcoes.map(o => o.pontos)), pontos = (d, e) => (d.lab ? (e?.ok ? d.pontos : 0) : d.opcoes[e]?.pontos || 0);
// o rascunho pode ter vindo de outro aparelho ou de uma versão antiga: só vale até o primeiro passo que não faz sentido
function retomar(P, r) { const e = Array.isArray(r?.e) ? r.e.slice(0, P.decisoes.length) : [], k = P.decisoes.findIndex((d, i) => !(d.lab ? e[i] && typeof e[i] === 'object' : Number.isInteger(e[i]) && d.opcoes[e[i]])); return k < 0 ? e : e.slice(0, k); }

export function telaProjeto(C, raiz) {
  const P = C.projeto, N = P.decisoes.length;
  if (totalFeitas(C) < C.ordem.length) { fechado(C, raiz); return; }
  const F = abrirFoco(raiz, { rotuloFechar: L('Fechar o projeto', 'Close the project') });
  const G = guia(limpar, rico), dizer = G.dizer; F.lado.append(G.el);
  const antes = idsGanhas(C, E.estado()); let escolhas = retomar(P, E.estado().missoes[P.id]?.rascunho), i = -1;
  const foco = () => { F.corpo.querySelector('h1').focus({ preventScroll: true }); scrollTo({ top: 0 }); };
  const guardar = () => E.salvarRascunho(P.id, escolhas.length ? { e: escolhas } : null, escolhas.length);
  function abertura() {
    const k = escolhas.length, meio = k > 0 && k < N;
    F.progresso(k / N, { atual: k, total: N }); F.pedirConfirmacao(false);
    limpar(F.corpo).append(h('div', { class: 'cena-topo' }, cena(12, 'pronto')), h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)), fala('groundhog', rico(P.cenario)),
      meio ? h('p', { class: 'retorno aviso' }, L(`Você parou no passo ${k + 1} de ${N}. O que registrou está salvo.`, `You stopped at step ${k + 1} of ${N}. What you recorded is saved.`)) : null,
      h('section', { class: 'ideia' }, h('h2', {}, L('Como funciona', 'How it works')), ricoBlocos(P.como), h('ol', { class: 'pf-passos' }, P.decisoes.map(d => h('li', {}, tx(d.tema), d.lab ? h('small', {}, BANCADA()) : null)))));
    dizer(L('Hoje a caneta é sua. Eu fico na toca, olhando.', 'Today the pen is yours. I\'ll be in the burrow, watching.')); G.reagir('feliz');
    limpar(F.botoes).append(k ? botao(L('Começar de novo', 'Start over'), 'vazado', () => { escolhas = []; guardar(); i = 0; passo(); }) : null,
      botao(meio ? L(`Continuar do passo ${k + 1}`, `Resume at step ${k + 1}`) : k ? L('Ver o parecer', 'See the verdict') : L('Começar o projeto', 'Start the project'), 'tinta', () => { i = k; i < N ? passo() : parecer(); })); foco();
  }
  function passo(so = false) { // so: refaz um passo só e volta para o parecer
    F.progresso(i / N, { atual: i + 1, total: N }); F.pedirConfirmacao(true); G.reagir(null);
    const d = P.decisoes[i], aqui = i, ex = d.lab || { tipo: 'escolha', enunciado: d.enunciado, opcoes: d.opcoes }, x = montarExercicio(ex), ja = escolhas[i];
    const aviso = h('p', { class: 'retorno aviso', hidden: true, role: 'status' }), avisar = m => { aviso.hidden = false; aviso.textContent = m; anunciar(m); aviso.scrollIntoView({ block: 'nearest' }); };
    for (const e of ['change', 'click', 'input']) x.el.addEventListener(e, () => { aviso.hidden = true; }); // mexeu no exercício: o recado antigo já não vale
    limpar(F.corpo).append(h('p', { class: 'kicker' }, `${t('projeto')}\u00a0· ${tx(d.tema)}`), rico(d.enunciado, 'h1', { tabindex: '-1' }), (d.contexto || []).map(contexto), x.el, aviso);
    if (!d.lab && ja != null) F.corpo.querySelectorAll('input[type=radio]')[ja].checked = true;
    dizer(d.lab ? L('Aqui não tem dica. Registre quando achar que está pronto.', 'No hints here. Record it when you think it\'s ready.') : L('Pense em quem vai montar a equipe com este número.', 'Think about who will plan a crew with this number.'));
    const segue = () => { i = so ? N : aqui + 1; i < N ? passo() : parecer(); };
    limpar(F.botoes).append(i && !so ? botao(L('Passo anterior', 'Previous step'), 'vazado', () => { i = aqui - 1; passo(); }) : null, d.lab ? x.recomecar : null,
      d.lab && ja ? botao(L('Manter o que registrei', 'Keep what I recorded'), 'vazado', segue) : null,
      botao(so ? L('Registrar e ver o parecer', 'Record and see the verdict') : L('Registrar', 'Record'), 'tinta', async e => {
        if (d.lab?.tipo === 'codigo' && x.valores().trim() === tx(d.lab.inicial).trim()) { avisar(L('Este ainda é o código do começo. Escreva a sua versão antes de registrar.', 'This is still the starting code. Write your version before recording.')); return; }
        const bt = e.currentTarget; bt.disabled = true; const r = await x.conferir(); bt.disabled = false; if (!x.el.isConnected || i !== aqui) return;
        if (r.semPython) { avisar(L('O Python não abriu, e este passo precisa dele. Os passos anteriores estão salvos: confira a internet e registre de novo, agora ou outro dia.', 'Python didn\'t open, and this step needs it. Your earlier steps are saved: check your connection and record again, now or another day.')); return; }
        if (r.vazio) { avisar(r.vazio); return; }
        escolhas[aqui] = d.lab ? { ok: !!r.ok, ...(r.v ? { v: r.v } : {}) } : [...F.corpo.querySelectorAll('input[type=radio]')].findIndex(y => y.checked);
        guardar(); segue();
      })); foco();
  }
  function parecer() {
    F.progresso(1, { atual: N, total: N, fim: true, concluido: L('Página pronta', 'Page finished') }); F.pedirConfirmacao(false);
    const nota = P.decisoes.reduce((s, d, k) => s + pontos(d, escolhas[k]), 0), essenciais = P.decisoes.every((d, k) => !d.essencial || pontos(d, escolhas[k]) === maximo(d)), ok = nota >= P.minimo && essenciais;
    ev('resposta', { licao: 'projeto-final', acertou: ok, detalhe: `nota ${nota}` });
    if (ok) { const m = E.missao('projeto-final'); m.nota = Math.max(m.nota || 0, nota); E.concluirMissao('projeto-final'); E.registrarAtividade(); E.salvar(); som.fim(); }
    guardar();
    G.reagir(ok ? 'feliz' : 'preocupa');
    const novas = novasDesde(C, E.estado(), antes), D = DIM();
    limpar(F.corpo).append(ok ? h('figure', { class: 'fim-cena', 'aria-hidden': 'true' }, cena(12, 'pronto'), bicho('alce', 'fim-bicho'), h('span', { class: 'flocos' }, Array.from({ length: 14 }, () => h('i')))) : null,
      h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, ok ? L('O almanaque está de pé!', 'The almanac is standing!') : L('Quase: a página volta para a mesa', 'Almost: the page goes back to the table')),
      h('p', { class: 'fim-xp' }, L(`Nota: ${nota} de 100 (mínimo ${P.minimo})`, `Score: ${nota} out of 100 (minimum ${P.minimo})`)),
      essenciais ? null : h('p', { class: 'retorno aviso' }, L('Um dos passos essenciais ficou com problema. Eles não se compensam com outros acertos: uma previsão que espiou o futuro engana todo mundo até o dia em que falha.', 'One of the essential steps has a problem. Other right answers don\'t offset it: a forecast that peeked at the future fools everyone until the day it fails.')), avisoNovas(novas),
      h('ul', { class: 'rubrica' }, Object.keys(D).map(dim => { const ds = P.decisoes.map((d, k) => [d, k]).filter(([d]) => d.dimensao === dim); return h('li', {}, h('span', {}, D[dim]), h('b', {}, `${ds.reduce((s, [d, k]) => s + pontos(d, escolhas[k]), 0)}/${ds.reduce((s, [d]) => s + maximo(d), 0)}`)); })),
      ok ? almanaque(P, escolhas, dizer) : null,
      h('h2', {}, L('O parecer, passo a passo', 'The verdict, step by step')),
      h('ol', { class: 'parecer' }, P.decisoes.map((d, k) => { const p = pontos(d, escolhas[k]), m = maximo(d); return h('li', { class: p === m ? 'cheio' : 'parcial' }, h('p', { class: 'par-tit' }, h('b', {}, tx(d.tema), d.essencial ? h('small', {}, L(' essencial', ' essential')) : null), h('span', {}, `${p === m ? '✓ ' : ''}${p}/${m}`)), rico(d.lab ? (p === m ? d.porque_ok : d.porque_nao) : d.opcoes[escolhas[k]].porque), p === m ? null : botao(L('Refazer só este passo', 'Redo just this step'), 'vazado mini', () => { i = k; passo(true); })); })),
      h('p', { class: 'acoes' }, botao(L('Refazer tudo', 'Redo everything'), 'vazado mini', () => { escolhas = []; guardar(); abertura(); })));
    dizer(ok ? L('Falta uma cortina. Estes seis meses ninguém usou, nem eu.', 'One curtain left. Nobody used these six months, not even me.') : L('Leia o parecer de cada passo e refaça só o que faltou. Vale a melhor nota.', 'Read the verdict on each step and redo only what\'s missing. Your best score counts.'));
    limpar(F.botoes).append(ok ? h('a', { class: 'btn vazado', href: '#/oficina' }, L('Fazer com a minha série', 'Do it with my own series')) : null, ok ? h('a', { class: 'btn tinta', href: '#/certificado' }, t('certificado')) : h('a', { class: 'btn tinta', href: '#/' }, t('voltarEstante')));
    foco(); anunciar(F.corpo.querySelector('h1').textContent);
  }
  abertura();
}

// a última cortina e a página de papel, com o método, a faixa e a equipe que a pessoa escolheu
function almanaque(P, escolhas, dizer) {
  const sr = serie('voos'), n = sr.y.length, hz = 6, o = n - hz, kc = P.decisoes.findIndex(d => d.lab?.fixos?.tab === 'voosrec'), T = tabelado('voosrec').linhas, vk = escolhas[kc]?.v || {}, [met, crise] = T[`${vk.metodo}|${vk.crise}`] ? [vk.metodo, vk.crise] : T[`${vk.metodo}|marcada`] ? [vk.metodo, 'marcada'] : ['sarima', 'marcada'], chave = `${met}|${crise}`;
  const fim = tabelado('voosfim')[chave], campo = P.decisoes[kc].lab.campos[0], nomeMet = tx(campo.ops.find(x => x.v === met).t), nomeRef = tx(campo.ops.find(x => x.v === 'ref').t), N2 = x => fmt(x, 2), lin = T[chave];
  const faixa = (v, k) => [Math.max(0, v - fim.margem[k]), v + fim.margem[k]], real = sr.y.slice(o), g = { s: sr, o, hist: sr.y.slice(o - 24, o), prev: fim.guardado, faixa: fim.guardado.map(faixa) };
  const palco = h('div', { class: 'dz-palco' }), volta = h('div', { role: 'status' });
  const pintar = aberta => limpar(palco).append(linhas(aberta ? { ...g, real } : g, { titulo: L(`Seis meses guardados, com “${nomeMet}”`, `Six months kept aside, with “${nomeMet}”`), semTabela: !aberta }));
  const abrir = botao(L('Abrir a última cortina', 'Open the last curtain'), 'tinta', () => {
    const dentro = real.filter((v, k) => { const f = faixa(fim.guardado[k], k); return v >= f[0] && v <= f[1]; }).length, e = medir(real, fim.guardado).mae, r = medir(real, tabelado('voosfim')['ref|crua'].guardado).mae;
    pintar(true); abrir.remove();
    limpar(volta).append(h('p', { class: 'dz-placar' }, h('span', {}, L('Seu método ', 'Your method '), h('b', {}, N2(e))), h('span', {}, `${L('Palpite simples', 'Simple guess')} `, h('b', {}, N2(r))), h('span', {}, L('Dentro da faixa ', 'Inside the range '), h('b', {}, `${dentro}/${hz}`))),
      h('p', {}, (met === 'ref' ? L('O método é o próprio palpite simples. ', 'The method is the simple guess itself. ') : e < r ? L('O método ganhou também nos meses que ninguém usou. ', 'The method also won on the months nobody used. ') : L('Nestes seis meses, o palpite simples ganhou. Acontece: são poucos meses, e por isso a escolha foi feita em 24 datas. ', 'On these six months, the simple guess won. It happens: six months are few, which is why the choice was made on 24 dates. ')), L('Anote o erro do jeito que ele veio e assine a página.', 'Write the error down as it came and sign the page.')));
    dizer(L('Olhe para trás, olhe adiante, assuma o erro. Agora assine.', 'Look back, look ahead, own the error. Now sign it.'));
  });
  pintar(false);
  const longo = i => { const [a, m] = sr.ini.split('-').map(Number); return new Date(Date.UTC(a, m - 1 + i, 1)).toLocaleDateString(L('pt-BR', 'en-US'), { month: 'long', year: 'numeric', timeZone: 'UTC' }); };
  const ganho = Math.round(Math.abs(lin[2]) * 100), secoes = [
    [L('Para qual decisão', 'For which decision'), L('Montar as equipes do aeroporto pelos próximos seis meses. Faltar equipe custa quatro vezes a folga, então a coluna “Equipe para” cobre oito em cada dez casos.', 'Planning the airport\'s crews for the next six months. Being short costs four times the slack, so the “Crew for” column covers eight cases out of ten.')],
    [L('Dados', 'Data'), L(`ANAC, passageiros pagos em voos domésticos, desde janeiro de 2010. Último mês conhecido: ${longo(n - 1)}.`, `ANAC, paid passengers on domestic flights, since January 2010. Last known month: ${longo(n - 1)}.`)],
    [L('Como foi escolhido', 'How it was chosen'), met === 'ref' ? L(`“${nomeRef}”, com erro médio de ${N2(lin[0])} milhão em 24 datas de corte.`, `“${nomeRef}”, with an average error of ${N2(lin[0])} million over 24 cut dates.`) : L(`“${nomeMet}” errou ${N2(lin[0])} milhão por mês em 24 datas de corte, ${ganho}% ${lin[2] >= 0 ? 'menos' : 'mais'} que “${nomeRef}”.`, `“${nomeMet}” was off by ${N2(lin[0])} million a month over 24 cut dates, ${ganho}% ${lin[2] >= 0 ? 'less' : 'more'} than “${nomeRef}”.`)],
    [L('O que a previsão não sabe', 'What the forecast doesn\'t know'), L('Crise, greve, falência de empresa aérea e mudança de regra. ', 'Crises, strikes, airline failures and rule changes. ') + (met === 'ref' ? '' : crise === 'marcada' ? L('De março de 2020 a dezembro de 2021 o período está marcado e fica fora do aprendizado, para a pandemia não virar estação.', 'March 2020 to December 2021 is marked and kept out of the learning, so the pandemic doesn\'t become a season.') : L('Atenção: a pandemia entrou crua na conta, e o método pode ter aprendido com ela.', 'Careful: the pandemic went in raw, and the method may have learned from it.'))],
    [L('Revisão', 'Review'), L('Todo mês, quando a ANAC publica. Dois meses seguidos fora da faixa: suspender, avisar e refazer.', 'Every month, when ANAC publishes. Two months in a row out of range: suspend, tell people and rebuild.')]];
  const nome = h('input', { type: 'text', id: 'alma-nome', maxlength: 60, autocomplete: 'name' }), titulo = L('Passageiros de voos domésticos no Brasil', 'Passengers on domestic flights in Brazil'), sub = L('Próximos seis meses, em milhões por mês', 'Next six months, in millions per month');
  const meses = fim.adiante.map((v, k) => [longo(n + k), N2(v), faixa(v, k).map(N2).join(L(' a ', ' to ')), N2(v + fim.equipe[k])]), cab = [L('Mês', 'Month'), L('Previsão', 'Forecast'), L('Faixa de\u00a080%', '80%\u00a0range'), L('Equipe para', 'Crew for')];
  const texto = () => [titulo.toUpperCase(), sub, '', ...[cab, ...meses].map(l => l.join(' | ')), '', ...secoes.flatMap(([a, b]) => [a.toUpperCase(), b, '']), `${L('Quem responde', 'Who answers for it')}: ${nome.value.trim() || '________________'}`].join('\r\n');
  const baixar = () => { const a = h('a', { href: URL.createObjectURL(new Blob(['\ufeff', texto()], { type: 'text/plain;charset=utf-8' })), download: L('pagina-do-almanaque.txt', 'almanac-page.txt') }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); anunciar(L('Página baixada.', 'Page downloaded.')); };
  return h('section', { class: 'alma' }, h('h2', {}, L('A última cortina', 'The last curtain')), h('p', {}, L(`De ${longo(o)} a ${longo(n - 1)} ficou de fora de tudo: de nenhum teste, de nenhuma escolha. Veja como o seu método se sai.`, `From ${longo(o)} to ${longo(n - 1)} was kept out of everything: no test, no choice. See how your method does.`)), palco, abrir, volta,
    h('article', { class: 'alma-folha', 'aria-labelledby': 'alma-t' }, h('p', { class: 'alma-topo' }, L('Almanaque de Seis\u00a0Semanas', 'The Six\u00a0Weeks Almanac')), h('h2', { id: 'alma-t' }, titulo), h('p', { class: 'alma-sub' }, sub),
      h('table', { class: 'tab-papel alma-tab' }, h('thead', {}, h('tr', {}, cab.map((c, k) => h('th', { scope: 'col', class: k ? 'num' : null }, c)))), h('tbody', {}, meses.map((l, k) => h('tr', {}, h('th', { scope: 'row' }, h('span', { class: 'mes-longo' }, l[0]), h('span', { class: 'mes-curto' }, dataDe(sr, n + k))), h('td', { class: 'num', 'data-rot': cab[1] }, l[1]), l.slice(2).map((x, j) => h('td', { class: 'num', 'data-rot': cab[j + 2] }, x)))))),
      h('dl', {}, secoes.map(([a, b]) => h('div', {}, h('dt', {}, a), h('dd', {}, b)))), h('p', { class: 'alma-assina' }, h('label', { for: 'alma-nome' }, L('Quem responde por esta página', 'Who answers for this page')), nome), h('img', { class: 'alma-selo', src: 'img/retrato-groundhog-feliz.webp', alt: '', width: 200, height: 200 })),
    h('p', { class: 'acoes' }, botao(L('Baixar a página', 'Download the page'), 'vazado', baixar), botao(L('Imprimir', 'Print'), 'vazado', () => { document.body.classList.add('so-almanaque'); window.print(); document.body.classList.remove('so-almanaque'); })));
}

function fechado(C, raiz) {
  const P = C.projeto, falta = C.ordem.length - totalFeitas(C), prox = proximaMissao(C);
  limpar(raiz).append(h('div', { class: 'pagina' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('section', { class: 'papel' }, h('div', { class: 'cena-topo' }, cena(12, 'aberto')), h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)),
    h('p', { class: 'lead' }, L(`Abre quando as ${C.ordem.length} missões estiverem prontas. ${falta === 1 ? 'Falta 1' : `Faltam ${falta}`}.`, `Opens when all ${C.ordem.length} missions are done. ${falta} to go.`)), fala('groundhog', rico(P.cenario)),
    h('ol', { class: 'pf-passos' }, P.decisoes.map(d => h('li', {}, tx(d.tema), d.lab ? h('small', {}, BANCADA()) : null))),
    prox ? h('p', { class: 'acoes' }, h('a', { class: 'btn tinta', href: `#/missao/${prox}` }, L('Ir para a próxima missão', 'Go to the next mission'))) : null), rodape()));
  raiz.querySelector('h1').focus();
}

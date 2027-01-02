// Groundhog.cast: uma missão inteira em tela focada.
// Abertura (o caso e a ideia) → etapas → situação nova (transferência) → regra para o caderno → resultado e próxima missão.
import { quadroCodigo } from './quadros.js';
import { aindaFechada } from './cuidados.js';
import { t, tx, L, nomeMundo } from './i18n.js';
import { h, rico, ricoBlocos, fala, anunciar, limpar, cena, bicho } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { montarExercicio, contexto } from './exercicios.js';
import { guia } from './mascote.js';
import { som, vozDoBicho } from './sons.js';
import { ev } from './metricas.js';
import { dominio, liberada } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

const XP_ETAPA = 10, XP_TRANSF = 20, XP_MISSAO = 25;
// falas sorteadas, sem repetir as últimas: [acertou sozinho], [acertou depois de abrir o raciocínio], [errou]
const FALAS = {
  ok: () => [
    L('Isso. E você sabe dizer por quê, que é a parte que conta.', 'That\'s it. And you can say why, which is the part that counts.'),
    L('Boa! Essa página ficou de pé.', 'Nice! That page is standing.'),
    L('Guarde o raciocínio: ele serve para outras séries.', 'Keep the reasoning: it works on other series too.'),
    L('Acertou mais que eu em fevereiro.', 'You did better than I do in February.'),
    L('Vou sublinhar essa no caderno.', 'I\'m underlining that one in the notebook.'),
    L('Viu? Nem precisou olhar a própria sombra.', 'See? You didn\'t even need to look at your shadow.'),
    L('O Seu Alce balançou a galhada. Para ele, isso é aplauso.', 'Mr. Moose shook his antlers. Coming from him, that\'s applause.'),
    L('A Prefeita perguntou se você faz discurso também.', 'The Mayor asked if you do speeches too.'),
    L('A Sombra saiu resmungando. Bom sinal.', 'The Shadow left grumbling. Good sign.'),
    L('Essa eu levei três invernos para aprender.', 'That one took me three winters to learn.'),
    L('Certo, e sem espiar atrás da cortina.', 'Right, and without peeking behind the curtain.'),
    L('Dobra bem feita. Pode virar a página.', 'A well-made fold. Turn the page.'),
  ],
  demo: () => [
    L('Agora você já viu o caminho. Na próxima, tente antes de abrir.', 'Now you\'ve seen the way. Next time, try before opening it.'),
    L('Ler a solução também ensina. Refaça a missão quando quiser, sem abrir.', 'Reading the solution teaches too. Replay the mission whenever you like, without opening it.'),
    L('Anotado, com ajuda. Eu também copiei muita coisa antes de entender.', 'Noted, with help. I copied a lot of things before I understood them too.'),
  ],
  nao: () => [
    L('Erro anotado é erro que ensina. Leia o motivo e tente outra vez.', 'A mistake written down is one that teaches. Read the reason and try again.'),
    L('Ainda não. Eu erro em público todo ano, e continuo aqui.', 'Not yet. I get it wrong in public every year, and I\'m still here.'),
    L('Quase todo mundo escorrega nessa neve. Leia o motivo.', 'Nearly everyone slips on this snow. Read the reason.'),
    L('A Sombra gostou da resposta. Isso costuma ser mau sinal.', 'The Shadow liked that answer. That\'s usually a bad sign.'),
    L('Volte uma dobra e olhe de novo, sem pressa.', 'Go back one fold and look again, no rush.'),
    L('O Seu Alce fez cara de “hum”. Vale reler o enunciado.', 'Mr. Moose made a “hmm” face. It\'s worth rereading the question.'),
  ],
};
const ditas = {};
function sortear(tipo) {
  const f = FALAS[tipo](), d = ditas[tipo] ||= [], livres = f.map((_, i) => i).filter(i => !d.includes(i)), i = livres[Math.floor(Math.random() * livres.length)];
  d.push(i); while (d.length > f.length / 2) d.shift(); return f[i];
}

// Nas perguntas de resposta pronta, chutar até acertar não dá a marca máxima. Onde se monta, roda ou escreve, tentar faz parte e não conta.
const RESPOSTA = ['escolha', 'multipla', 'classificar', 'ordenar', 'numero'];

export function telaMissao(C, raiz, id) {
  const mi = Object.hasOwn(C.missoes, id || '') ? C.missoes[id] : null;
  if (!mi || !liberada(C, id)) { if (mi) aindaFechada(); location.replace('#/'); return; }
  const mundo = C.mundos[mi.mundo - 1], nn = String(mundo.numero).padStart(2, '0');
  const reg = E.missao(id);
  const passos = ['abertura', ...mi.etapas.map((_, i) => i), 'transf', 'regra'], total = passos.length;
  let passo = Math.min(reg.passo || 0, total - 1), xpGanho = 0;
  const retomou = passo > 0, ganhasAntes = idsGanhas(C, E.estado());
  const F = abrirFoco(raiz, { fechar: `#/mundo/${mundo.numero}` });
  const G = guia(limpar, rico), dizer = G.dizer, reagir = G.reagir;
  const palavras = mi.termos?.length ? h('details', { class: 'palavras' }, h('summary', {}, t('termos')), h('dl', {}, mi.termos.map(x => h('div', {}, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))) : null;
  F.lado.append(G.el, palavras || '');
  const largo = () => matchMedia('(min-width: 1021px)').matches;
  ev('licao_inicio', { licao: id });

  const kicker = extra => h('p', { class: 'kicker' }, `${t('mundo', { n: nn })}\u00a0· ${nomeMundo(mundo.numero)}\u00a0· ${extra || tx(mi.titulo)}${mi.desafio ? `\u00a0· ${t('desafioAto')}` : ''}`);
  const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
  const focarTitulo = () => { F.corpo.querySelector('h1')?.focus({ preventScroll: true }); scrollTo({ top: 0 }); };
  const mostrar = el => el.scrollIntoView({ block: 'nearest', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' });

  function ir(n) {
    passo = n; E.salvarPasso(id, Math.min(passo, total - 1));
    F.progresso(passo / total, { atual: passo + 1, total }); som.pagina();
    const p = passos[passo];
    F.pedirConfirmacao(p !== 'abertura');
    if (palavras) palavras.open = p === 'abertura' || largo();
    if (p === 'abertura') abertura(); else if (p === 'transf') exercicio(mi.transf, true); else if (p === 'regra') regra(); else exercicio(mi.etapas[p], false, p);
  }

  function abertura() {
    limpar(F.corpo).append(h('div', { class: 'cena-topo' }, cena(mundo.numero, 'pronto')), kicker(L(`missão ${mundo.missoes.indexOf(id) + 1}`, `mission ${mundo.missoes.indexOf(id) + 1}`)), h('h1', { tabindex: '-1' }, tx(mi.titulo)),
      fala(mi.quem, rico(mi.abertura)), mi.aparte ? fala(mi.aparte.quem, rico(mi.aparte.texto)) : null,
      h('section', { class: 'ideia' }, h('h2', {}, t('ideia')), ricoBlocos(mi.ideia)));
    dizer(retomou ? t('retomando') : L('Leia o caso com calma. Quando quiser, comece.', 'Read the case at your own pace. Start when you like.'));
    limpar(F.botoes).append(botao(t('comecarMissao'), 'tinta', () => ir(1)));
    focarTitulo();
  }

  function exercicio(ex, transf, indice) {
    const fica = c => c.tipo === 'caderno' || c.depois; // o caderno do Colab e a tabela completa só entram depois do acerto
    const x = montarExercicio(ex), lab = ['bancada', 'desenhar', 'cortina', 'disco', 'codigo'].includes(ex.tipo);
    const retorno = h('div', { class: 'retorno', hidden: true });
    let chutes = 0, pista = 0, demo = false, resolvido = false, certeza = null;
    const n = ex.pistas.length;
    const certezaEl = lab ? null : h('fieldset', { class: 'certeza', hidden: true }, h('legend', {}, t('certeza')),
      [1, 2, 3].map(k => { const i = `cz-${k}`; return h('label', { for: i, class: 'cz' }, h('input', { type: 'radio', name: 'certeza', id: i, value: String(k), class: 'visualmente-oculto', onchange: () => { certeza = k; } }), h('span', {}, t(`certeza${k}`))); }));
    limpar(F.corpo).append(kicker(transf ? t('casoNovo') : null), rico(ex.enunciado, 'h1', { tabindex: '-1' }), transf ? h('p', { class: 'sub' }, t('casoNovoTx')) : null,
      ex.apoio ? rico(ex.apoio, 'p', { class: 'apoio' }) : null, (ex.contexto || []).filter(c => !fica(c)).map(contexto), x.el,
      certezaEl, retorno);
    // a pergunta de certeza só aparece depois que a pessoa mexe na resposta (uma coisa de cada vez)
    if (certezaEl) ['change', 'input', 'click'].forEach(e => x.el.addEventListener(e, () => { if (!resolvido) certezaEl.hidden = false; }));
    reagir(null);
    dizer(transf ? L('Situação nova, mesma ideia. Você consegue.', 'New situation, same idea. You can do it.') : ex.tipo === 'codigo' ? L('O Python aqui é de verdade. Rode quantas vezes quiser.', 'The Python here is real. Run it as many times as you like.') : ex.tipo === 'bancada' ? L('Preveja, rode e leia o caderno. Pode rodar quantas vezes quiser.', 'Predict, run and read the notebook. Run it as many times as you like.')
      : ex.tipo === 'desenhar' ? L('Desenhe o que você acha que vem. Depois a gente abre a cortina, sem trapaça.', 'Draw what you think comes next. Then we open the curtain, no cheating.')
      : ex.tipo === 'cortina' ? L('Uma data pode ser sorte. Abra todas antes de escolher.', 'One date may be luck. Open them all before choosing.')
      : ex.tipo === 'disco' ? L('Gire devagar e olhe quando as linhas se juntam.', 'Turn it slowly and watch for when the lines meet.')
      : ex.tipo === 'numero' ? L('Pode fazer a conta no canto do caderno.', 'Feel free to do the sum in a corner of the notebook.') : L('Sem pressa. Dá para tentar de novo.', 'No rush. You can try again.'));

    // o raciocínio pronto; onde se escreve código, com a solução inteira, para ninguém ficar preso
    const pronto = () => [ricoBlocos(ex.explica), ex.tipo === 'codigo' ? [quadroCodigo({ arquivo: ex.arquivo, codigo: ex.solucao }), h('p', {}, L('É a solução inteira. Leia linha por linha, leve para o editor e rode.', 'This is the whole solution. Read it line by line, take it to the editor and run it.'))] : null];
    const copiar = () => (ex.tipo === 'codigo' ? h('p', {}, botao(L('Copiar para o editor', 'Copy to the editor'), 'tinta mini', () => { x.escrever(tx(ex.solucao)); anunciar(L('A solução está no editor.', 'The solution is in the editor.')); x.focar().focus(); })) : null);
    const rotDica = () => (pista < n ? `${t('pedirDica')} ${pista + 1}/${n + 1}` : t('exemplo'));
    const dica = k => h('div', { class: 'retorno-dica' }, h('b', {}, L(`Dica ${k + 1}: `, `Hint ${k + 1}: `)), rico(ex.pistas[k], 'span'));
    const caixaDicas = h('div', { class: 'dicas', role: 'status' }); retorno.before(caixaDicas);
    const bDica = botao(rotDica(), 'vazado', () => {
      if (pista < n) { caixaDicas.append(dica(pista)); pista++; bDica.textContent = rotDica(); }
      else { demo = true; caixaDicas.append(h('div', { class: 'raciocinio' }, h('p', { class: 'rac-tit' }, t('exemplo')), pronto(), copiar())); bDica.disabled = true; }
      mostrar(caixaDicas.lastElementChild);
    });
    const bVer = botao(t('verificar'), 'tinta', conferir);
    limpar(F.botoes).append(bDica, lab ? x.recomecar : null, bVer);
    focarTitulo();

    // sem internet o exercício de Python não prende ninguém: dá para ler o raciocínio e seguir, como quem viu o exemplo
    const semPython = () => h('p', {}, botao(L('Seguir sem rodar', 'Go on without running it'), 'vazado mini', () => { demo = true; E.registrarEtapa(id, indice, { pista, demo, transf }); x.travar(); resolvido = true;
      retorno.className = 'retorno aviso'; limpar(retorno).append(h('p', { class: 'retorno-tit' }, t('exemplo')), pronto()); limpar(F.botoes).append(botao(t('seguir'), 'tinta', () => ir(passo + 1))); mostrar(retorno); }));
    let conferindo = false;
    async function conferir() {
      if (resolvido || conferindo) return;
      conferindo = true; bVer.disabled = true;
      const r = await x.conferir(); conferindo = false; bVer.disabled = false;
      if (!retorno.isConnected) return; // a pessoa saiu enquanto o Python rodava
      retorno.hidden = false;
      if (r.vazio) { limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.vazio)); retorno.className = 'retorno aviso'; if (r.semPython) retorno.append(semPython()); anunciar(r.vazio); mostrar(retorno); return; }
      ev('resposta', { licao: id, exercicio: `${id}.${transf ? 'T' : indice + 1}`, acertou: !!r.ok, detalhe: r.detalhe });
      if (certeza) E.registrarPrevisao(id, transf ? 'transf' : indice, { certeza, acertou: !!r.ok });
      if (r.ok) {
        resolvido = true; x.travar();
        if (certezaEl) { if (certeza) certezaEl.querySelectorAll('input').forEach(i => { i.disabled = true; }); else certezaEl.hidden = true; }
        const primeira = transf ? !reg.transf : !reg.etapas[indice];
        E.registrarEtapa(id, indice, { pista, demo, transf, erro: chutes });
        if (primeira) { const g = (transf ? XP_TRANSF : XP_ETAPA) / (demo ? 2 : 1); xpGanho += g; E.ganharXp(g); }
        retorno.className = 'retorno ok';
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, t('certo')), certeza === 3 ? h('p', { class: 'calibra' }, t('calibrou')) : null, r.porque ? rico(r.porque) : null, demo ? null : ricoBlocos(ex.explica), (ex.contexto || []).filter(fica).map(contexto));
        dizer(sortear(demo ? 'demo' : 'ok')); reagir('feliz'); som.certo();
        limpar(F.botoes).append(botao(t('seguir'), 'tinta', () => ir(passo + 1)));
        F.botoes.querySelector('button').focus({ preventScroll: true });
      } else {
        if (RESPOSTA.includes(ex.tipo)) chutes++;
        E.registrarErro(id, r.detalhe || '');
        retorno.className = 'retorno nao';
        const dar = pista === 0;
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.quase ? t('quase') : t('ainda')), certeza === 3 ? h('p', { class: 'calibra' }, t('surpresa')) : null,
          r.porque ? rico(r.porque) : null, r.msg ? h('p', {}, r.msg) : null, r.motivos?.length ? h('ul', { class: 'motivos' }, r.motivos.map(([a, b]) => h('li', {}, rico(a, 'b'), rico(b, 'span')))) : null, dar ? dica(0) : null);
        if (dar) { pista = 1; bDica.textContent = rotDica(); }
        dizer(sortear('nao')); reagir('preocupa'); som.erro();
      }
      mostrar(retorno); anunciar(retorno.textContent);
    }
  }

  function regra() {
    limpar(F.corpo).append(kicker(), h('h1', { tabindex: '-1' }, t('regraDiario')), h('div', { class: 'regra-cartao' }, h('p', { class: 'rc-tit' }, tx(mi.titulo)), rico(mi.regra, 'p', { class: 'rc-regra' })),
      mi.fundo ? h('section', { class: 'fundo' }, h('h2', {}, h('small', {}, L('Para ir mais fundo', 'Going deeper')), ' ', tx(mi.fundo.titulo)), ricoBlocos(mi.fundo.texto), mi.fundo.codigo ? contexto(mi.fundo.codigo) : null) : null);
    dizer(L('Esta vai para o caderno. Serve para a sua série também.', 'This one goes in the notebook. It works for your own series too.')); reagir('feliz');
    limpar(F.botoes).append(botao(L('Anotar e concluir', 'Write it down and finish'), 'tinta', concluir));
    focarTitulo();
  }

  function concluir() {
    const primeira = !E.estado().missoes[id]?.concluida;
    E.concluirMissao(id); F.pedirConfirmacao(false);
    if (primeira) { xpGanho += XP_MISSAO; E.ganharXp(XP_MISSAO); }
    ev('licao_fim', { licao: id });
    F.progresso(1, { atual: total, total, fim: true }); som.fim();
    setTimeout(() => { if (F.corpo.isConnected && F.corpo.querySelector('.fim')) vozDoBicho(); }, 2100); // depois da música, o bicho comemora
    const d = dominio(C, id), novas = novasDesde(C, E.estado(), ganhasAntes);
    const prox = C.ordem[C.ordem.indexOf(id) + 1], feitas = mundo.missoes.filter(m => E.estado().missoes[m]?.concluida).length;
    const pronto = feitas === mundo.missoes.length, falta = mundo.missoes.length - feitas;
    const quem = mi.quem === 'groundhog' ? ['alce', 'raposa'][mundo.numero % 2] : mi.quem;
    limpar(F.corpo).append(h('div', { class: 'fim' },
      h('figure', { class: 'fim-cena', 'aria-hidden': 'true' }, cena(mundo.numero, pronto ? 'pronto' : 'aberto'), bicho(quem, 'fim-bicho'), h('span', { class: 'flocos' }, Array.from({ length: 14 }, () => h('i')))),
      kicker(), h('h1', { tabindex: '-1' }, pronto ? L(`${nomeMundo(mundo.numero)} está de pé!`, `${nomeMundo(mundo.numero)} is standing!`) : t('fimTitulo')),
      h('p', { class: 'fim-xp' }, xpGanho ? t('fimXp', { n: xpGanho }) : L('Sem XP novo: esta você já tinha feito.', 'No new XP: you had done this one before.')), avisoNovas(novas),
      h('p', {}, pronto ? L('As três missões estão feitas e esta cena ficou de pé no livro.', 'All three missions are done and this scene now stands in the book.') : L(`${falta === 1 ? 'Falta uma missão' : `Faltam ${falta} missões`} para levantar esta cena.`, `${falta} more mission${falta > 1 ? 's' : ''} until this scene stands up.`)),
      h('div', { class: `marca-missao d${d}` }, h('b', {}, t('fimNivel', { n: t(`nivel${d}`) })), h('p', {}, t(`nivelExp${d}`)))));
    if (palavras) palavras.open = false;
    dizer(prox ? L(`A próxima: “${tx(C.missoes[prox].titulo)}”`, `Up next: “${tx(C.missoes[prox].titulo)}”`) : L('O livro inteiro está de pé. Falta o projeto final!', 'The whole book is standing. Only the final project is left!')); reagir('feliz');
    limpar(F.botoes).append(botao(t('paraEstante'), 'vazado', () => { location.hash = '#/'; }),
      prox ? botao(t('proxima'), 'tinta', () => { location.hash = `#/missao/${prox}`; }) : C.projeto ? botao(t('projeto'), 'tinta', () => { location.hash = '#/projeto'; }) : null);
    focarTitulo(); anunciar(`${t('fimTitulo')}. ${xpGanho ? t('fimXp', { n: xpGanho }) : ''}`);
  }
  ir(passo);
}

// Groundhog.cast: textos fixos da interface em PT e EN. tx() lê os textos {pt, en} do conteúdo.
const CHAVE_IDIOMA = 'code-fauna-idioma';
let lang = 'pt';
export const getLang = () => lang;
export function setLang(l, guardar = false) {
  lang = l === 'en' ? 'en' : 'pt';
  document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
  if (guardar) { try { localStorage.setItem(CHAVE_IDIOMA, lang); } catch { /* sem armazenamento */ } }
}
// Idioma: ?lang= na URL, depois o escolhido em qualquer jogo da Code Fauna, depois o do navegador.
export function idiomaInicial() {
  const q = new URLSearchParams(location.search).get('lang');
  if (q === 'en' || q === 'pt') return q;
  try { const g = localStorage.getItem(CHAVE_IDIOMA); if (g === 'en' || g === 'pt') return g; } catch { /* nada */ }
  return /^pt/i.test(navigator.language || 'pt') ? 'pt' : 'en';
}
export const tx = o => (o == null ? '' : typeof o === 'string' ? o : (o[lang] ?? o.pt ?? '')).replaceAll('R$ ', 'R$\u00a0'); // o valor nunca se separa do cifrão
export const L = (pt, en) => lang === 'en' ? en : pt;
// Dicas e metas dos laboratórios no celular/tablet (pointer: coarse): "toque" no lugar de "clique" e sem o caminho
// pelo teclado (Enter, Tab, setas), que lá não existe. Os textos que ensinam mouse e teclado (lições) não passam por aqui.
const TROCAS_TOQUE = [
  [/\s*Se preferir o teclado:[^.]*\./g, ''], [/\s*If you prefer the keyboard:[^.]*\./g, ''],
  [/\s*\((?:ou )?Tab até [^)]*\)/g, ''], [/\s*\(Tab to [^)]*\)/g, ''],
  [/\s*\(ou (?:escolher e apertar )?Enter\)/g, ''], [/\s*\(or (?:choose it and press )?Enter\)/g, ''],
  [/e aperte Enter/g, 'e toque em ✓'], [/and press Enter/g, 'and tap ✓'],
  [/clique com o botão direito/g, 'toque e segure'], [/Clique com o botão direito/g, 'Toque e segure'],
  [/[Rr]ight-click(?:ing)?/g, m => (m[0] === 'R' ? 'Long-press' : 'long-press') + (m.endsWith('ing') ? 'ing' : '')],
  [/duplo clique/g, 'toque duplo'], [/Duplo clique/g, 'Toque duplo'], [/double-click/g, 'double-tap'], [/Double-click/g, 'Double-tap'],
  [/\bClique\b/g, 'Toque'], [/\bclique\b/g, 'toque'], [/\bclicar\b/g, 'tocar'], [/\bClicar\b/g, 'Tocar'],
  [/\bClick\b/g, 'Tap'], [/\bclick\b/g, 'tap'], [/\bclicking\b/g, 'tapping'],
];
export const ehToque = () => typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;
export const praToque = o => { if (!ehToque() || o == null) return o; let s = tx(o); for (const [a, b] of TROCAS_TOQUE) s = s.replace(a, b); return s; };

const T = {
  pt: {
    tentarDeNovo: 'Tentar de novo',
    titulo: 'Previsão de séries temporais, jogando · Groundhog.cast',
    voltarCf: 'Voltar para a Code Fauna', ajustes: 'Ajustes', fechar: 'Fechar', idioma: 'Idioma', inicio: 'Início',
    lead: 'Todo ano a marmota adivinha o fim do inverno, e erra mais do que acerta. Com ela você aprende a prever vendas, estoque e movimento com Holt-Winters, ARIMA e Prophet, e a dizer a chance de estar errado.', entrada: 'O jogo usa Python simples, média e leitura de gráfico. Se ainda não lê código, comece pelo',
    comecar: 'Começar a jornada', continuar: 'Continuar', continuarMissao: 'Continuar: {m}', proximaMissao: 'Próxima missão:', primeiraVez: 'A primeira missão leva uns cinco minutos.',
    xp: 'XP', nivel: 'Nível', sequencia: 'Dias seguidos', meta: 'Meta da semana', metaDias: '{a} de {b} dias', semMeta: 'Definir meta',
    slogan: 'Olhe para trás. Olhe adiante. Assuma o erro.', estante: 'O livro do ano', estanteTx: 'Cada cena é um mundo com três missões. Dobrada, ainda vem; meio erguida, está aberta; de pé, você já fez.',
    ato: 'Parte {n}', mundo: 'Mundo {n}', missoesDe: '{a} de {b} missões', travado: 'Conclua o mundo {n} para abrir', aberto: 'Aberto', completo: 'Completo',
    gavetas: 'Na mesa de trabalho', revisao: 'Revisão', revisaoTx: '{n} perguntas para hoje', revisaoNada: 'Nada para hoje', diario: 'Caderno de erros e regras', diarioTx: '{n} regras anotadas',
    conquistas: 'Selos', conquistasTx: '{a} de {b} selos', certificado: 'Certificado', certificadoTx: '{a}/{b} missões + projeto final', jaSei: 'Já sei um pouco', jaSeiTx: 'Teste rápido por parte',
    projeto: 'Projeto final', projetoTx: 'O almanaque de Seis Semanas',
    sumario: 'Sumário', vaiSaber: 'Ao fim deste mundo você sabe', desafioAto: 'Desafio', nova: 'Nova', emAndamento: 'Em andamento', concluida: 'Concluída', pulada: 'Liberada pelo teste',
    jogar: 'Jogar', jogarDeNovo: 'Jogar de novo', retomar: 'Retomar', voltarEstante: 'Voltar ao mapa',
    passo: 'Passo {a} de {b}', verificar: 'Verificar', seguir: 'Seguir', pedirDica: 'Dica', dicaN: 'Dica {a} de {b}', exemplo: 'Ver o raciocínio', comecarMissao: 'Começar a missão',
    certo: 'Isso!', quase: 'Quase', ainda: 'Ainda não', escolhaUma: 'Escolha uma opção antes de verificar.', escolhaAlgo: 'Marque pelo menos uma opção.', classifiqueTodos: 'Escolha um grupo para cada item.', preenchaTudo: 'Preencha todas as células.', digiteNumero: 'Escreva um número, como 12 ou 12,5.', treineAntes: 'Mexa na bancada antes de verificar.',
    certeza: 'Antes de verificar: quanta certeza você tem?', certeza1: 'Chute', certeza2: 'Acho que sim', certeza3: 'Tenho certeza',
    calibrou: 'Você tinha certeza e acertou: confiança bem calibrada.', surpresa: 'Você tinha certeza e não era isso. Ótimo: é a surpresa que mais ensina.',
    casoNovo: 'Situação nova', casoNovoTx: 'Agora sem a explicação: use o que a missão mostrou.', regraDiario: 'Para o caderno', ideia: 'A ideia', termos: 'Palavras novas',
    fimTitulo: 'Missão concluída', fimXp: '+{n} XP', fimNivel: 'Marca da missão: {n}', nivel1: 'Feita com o exemplo', nivel2: 'Feita sem ajuda', nivel3: 'Sem ajuda, até no caso novo',
    nivelExp1: 'Você chegou até o fim, e com o exemplo isso também vale. Quando quiser, refaça sem ele e a marca sobe.', nivelExp2: 'Você resolveu as etapas sem ajuda. Para a marca máxima, acerte também o caso novo sem dica.', nivelExp3: 'Marca máxima: resolveu tudo sem ajuda, até o caso novo.',
    proxima: 'Próxima missão', paraEstante: 'Voltar ao mapa', retomando: 'Você parou aqui da última vez.',
    ordemCima: 'Subir', ordemBaixo: 'Descer', posicao: 'posição {a} de {b}',
    textoMaior: 'Texto maior', contraste: 'Mais contraste', animacoes: 'Animações', sons: 'Sons', metricas: 'Métricas anônimas', metricasTx: 'Ajudam a descobrir onde as pessoas travam. Nada que você digita sai do aparelho.',
    apagar: 'Apagar meu progresso neste aparelho', apagarQ: 'Tem certeza? Clique de novo para apagar.', apagado: 'Progresso apagado.', sim: 'Ligado', nao: 'Desligado', auto: 'Seguir o sistema',
    rodape: 'Groundhog.cast faz parte da Code Fauna. Gratuito e de código aberto. A cidade é inventada; as contas, os erros e os dados marcados como reais são de verdade.', privacidade: 'Privacidade', termosUso: 'Termos de uso', ementa: 'Ementa', codigo: 'Código no GitHub',
    erroCarregar: 'O jogo não terminou de baixar. Pode ter sido a internet.', semArmazenamento: 'Este navegador não deixa guardar o progresso. Dá para jogar, mas ele some ao fechar.',
    oficina: 'Oficina livre', oficinaTx: 'Preveja a sua própria série', fontes: 'Fontes e limites', marmota: 'A marmota de verdade', quemGroundhog: 'Groundhog', quemRaposa: 'Prefeita Raposa', quemAlce: 'Seu Alce',
    nivelNome1: 'Pata na neve', nivelNome2: 'Primeira dobra', nivelNome3: 'Olho na estação', nivelNome4: 'Guarda da cortina', nivelNome5: 'Dono da balança', nivelNome6: 'Bola de neve', nivelNome7: 'Leitor de pegadas', nivelNome8: 'Hóspede do chalé', nivelNome9: 'Leque aberto', nivelNome10: 'Autor do almanaque',
  },
  en: {
    tentarDeNovo: 'Try again',
    titulo: 'Time series forecasting, as a game · Groundhog.cast',
    voltarCf: 'Back to Code Fauna', ajustes: 'Settings', fechar: 'Close', idioma: 'Language', inicio: 'Home',
    lead: 'Every year the groundhog guesses when winter will end, and is wrong more often than right. With her you learn to forecast sales, stock and crowds with Holt-Winters, ARIMA and Prophet, and to say how likely you are to be wrong.', entrada: 'The game uses simple Python, averages and chart reading. If you can\'t read code yet, start with',
    comecar: 'Start the journey', continuar: 'Continue', continuarMissao: 'Continue: {m}', proximaMissao: 'Next mission:', primeiraVez: 'The first mission takes about five minutes.',
    xp: 'XP', nivel: 'Level', sequencia: 'Day streak', meta: 'Weekly goal', metaDias: '{a} of {b} days', semMeta: 'Set a goal',
    slogan: 'Look back. Look ahead. Own the error.', estante: 'The book of the year', estanteTx: 'Each scene is a world with three missions. Folded, it\'s still to come; half raised, it\'s open; standing, it\'s done.',
    ato: 'Part {n}', mundo: 'World {n}', missoesDe: '{a} of {b} missions', travado: 'Finish world {n} to open', aberto: 'Open', completo: 'Complete',
    gavetas: 'On the worktable', revisao: 'Review', revisaoTx: '{n} questions for today', revisaoNada: 'Nothing for today', diario: 'Notebook of rules', diarioTx: '{n} rules written down',
    conquistas: 'Badges', conquistasTx: '{a} of {b} badges', certificado: 'Certificate', certificadoTx: '{a}/{b} missions + final project', jaSei: 'I know a bit', jaSeiTx: 'Quick test per part',
    projeto: 'Final project', projetoTx: 'The Six Weeks almanac',
    sumario: 'Contents', vaiSaber: 'By the end of this world you can', desafioAto: 'Challenge', nova: 'New', emAndamento: 'In progress', concluida: 'Completed', pulada: 'Unlocked by the test',
    jogar: 'Play', jogarDeNovo: 'Play again', retomar: 'Resume', voltarEstante: 'Back to the map',
    passo: 'Step {a} of {b}', verificar: 'Check', seguir: 'Continue', pedirDica: 'Hint', dicaN: 'Hint {a} of {b}', exemplo: 'See the reasoning', comecarMissao: 'Start the mission',
    certo: 'That\'s it!', quase: 'Almost', ainda: 'Not yet', escolhaUma: 'Pick an option before checking.', escolhaAlgo: 'Mark at least one option.', classifiqueTodos: 'Pick a group for each item.', preenchaTudo: 'Fill in every cell.', digiteNumero: 'Type a number, such as 12 or 12.5.', 
    certeza: 'Before checking: how sure are you?', certeza1: 'Guess', certeza2: 'I think so', certeza3: 'I\'m sure',
    calibrou: 'You were sure and you were right: well-calibrated confidence.', surpresa: 'You were sure and it wasn\'t that. Great: this is the surprise that teaches most.',
    casoNovo: 'New situation', casoNovoTx: 'Now without the explanation: use what the mission showed.', regraDiario: 'For the notebook', ideia: 'The idea', termos: 'New words',
    fimTitulo: 'Mission complete', fimXp: '+{n} XP', fimNivel: 'Mission mark: {n}', nivel1: 'Done with the example', nivel2: 'Done without help', nivel3: 'No help, even in the new case',
    nivelExp1: 'You made it to the end, and with the example that counts too. Whenever you like, redo it without it and the mark goes up.', nivelExp2: 'You solved the steps without help. For the top mark, also get the new case right without a hint.', nivelExp3: 'Top mark: you solved everything without help, even the new case.',
    proxima: 'Next mission', paraEstante: 'Back to the map', retomando: 'You stopped here last time.',
    ordemCima: 'Move up', ordemBaixo: 'Move down', posicao: 'position {a} of {b}',
    textoMaior: 'Larger text', contraste: 'More contrast', animacoes: 'Animations', sons: 'Sounds', metricas: 'Anonymous metrics', metricasTx: 'They help find where people get stuck. Nothing you type leaves your device.',
    apagar: 'Delete my progress on this device', apagarQ: 'Are you sure? Click again to delete.', apagado: 'Progress deleted.', sim: 'On', nao: 'Off', auto: 'Follow the system',
    rodape: 'Groundhog.cast is part of Code Fauna. Free and open source. The town is made up; the sums, the errors and the data marked as real are real.', privacidade: 'Privacy', termosUso: 'Terms of use', ementa: 'Syllabus', codigo: 'Code on GitHub',
    erroCarregar: 'The game didn\'t finish downloading. It may have been the connection.', semArmazenamento: 'This browser won\'t let us save progress. You can play, but it is lost when you close it.',
    oficina: 'Open workshop', oficinaTx: 'Forecast your own series', fontes: 'Sources and limits', marmota: 'The real groundhog', quemGroundhog: 'Groundhog', quemRaposa: 'Mayor Fox', quemAlce: 'Mr Moose',
    nivelNome1: 'Paw in the snow', nivelNome2: 'First fold', nivelNome3: 'Eye on the seasons', nivelNome4: 'Curtain keeper', nivelNome5: 'Keeper of the scales', nivelNome6: 'Snowball', nivelNome7: 'Footprint reader', nivelNome8: 'Lodge guest', nivelNome9: 'Open fan', nivelNome10: 'Almanac author',
  },
};

export function t(chave, vars) {
  let s = T[lang][chave] ?? T.pt[chave] ?? chave;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replaceAll(`{${k}}`, v);
  return s;
}

// nomes dos mundos (os mesmos da ementa, em conteudo/site.json)
export const NOME_MUNDO = [['Primeira dobra', 'First Fold'], ['Estações', 'Seasons'], ['Cortina', 'Curtain'], ['Balança', 'Scales'], ['Bola de neve', 'Snowball'], ['Pegadas', 'Footprints'], ['Chalé ARIMA', 'ARIMA Lodge'], ['Salão Prophet', 'Prophet Hall'], ['Prateleiras', 'Many Shelves'], ['Leque', 'Fan'], ['Geada', 'Frost'], ['Almanaque', 'Almanac']];
export const nomeMundo = n => L(...NOME_MUNDO[n - 1]);

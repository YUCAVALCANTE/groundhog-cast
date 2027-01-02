// Groundhog.cast: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Papel que dobra e levanta, sino de torre e o assobio da marmota.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  return { tom, sopro, a, saida };
};
const VOLUME = { certo: .5, erro: .5, pagina: .6, fim: .36, bicho: .34 };
// a folha levanta (ruído que sobe) e a dobra estala
const dobra = ({ sopro }, t, v = 1) => { sopro(t, .16, .34 * v, 900, { ate: 3800, q: .8, ataque: .06 }); sopro(t + .15, .025, .9 * v, 2300, { q: 1.4, ataque: .001 }); sopro(t + .185, .05, .3 * v, 700, { q: .7, ataque: .002 }); };
// sino pequeno: a nota e os parciais desafinados que fazem soar metal
const sino = ({ tom }, f, t, d, v) => [[1, 1], [2.01, .42], [2.76, .25], [5.4, .09]].forEach(([k, g]) => tom(f * k, t, d / Math.sqrt(k), v * g, 'sine', { ataque: .003 }));
const SONS = {
  pagina: (m, t) => { dobra(m, t); return .3; },
  certo: (m, t) => { dobra(m, t, .7); sino(m, 784, t + .17, .7, .2); sino(m, 1047, t + .3, 1, .22); return 1.3; },
  erro: (m, t) => { m.sopro(t, .2, .34, 2600, { ate: 500, q: .8, ataque: .02 }); m.tom(294, t + .14, .3, .26, 'triangle', { ate: 262 }); m.tom(220, t + .34, .42, .26, 'triangle', { ate: 196 }); return .8; },
  fim: (m, t) => { [0, .2, .4, .6].forEach((d, i) => dobra(m, t + d, .5 + i * .14)); [523, 659, 784, 1047, 784, 1047].forEach((f, i) => sino(m, f, t + .8 + [0, .17, .34, .51, .85, 1.02][i], i > 4 ? 1.9 : .8, .2)); return 3.1; },
  // o assobio agudo de alerta, que lhe dá o apelido de whistle-pig, e os dentes batendo
  bicho: ({ tom, sopro }, t) => { tom(2500, t, .24, .42, 'sine', { meio: 3500, ate: 3100, ataque: .012 }); tom(5000, t + .01, .18, .07, 'sine', { meio: 7000, ate: 6200, ataque: .012 }); vezes(6, i => tom(2950 - i * 130, t + .32 + i * .075, .055, .26 - i * .025, 'sine', { ate: 2500 - i * 130, ataque: .006 })); vezes(7, i => { sopro(t + .92 + i * .062, .016, .75, 1900 + (i % 2) * 500, { q: 3, ataque: .001 }); tom(430, t + .92 + i * .062, .02, .12, 'square'); }); return 1.5; },
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}

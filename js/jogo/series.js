// Groundhog.cast: as contas de previsão, feitas no navegador. Nada aqui é encenado: cada método olha só o que vem antes do corte.
// ARIMA, Prophet e LightGBM foram rodados antes, com as bibliotecas de verdade (ferramentas/gerar_series.py); o jogo lê a tabela guardada.
let D = null;
export const receber = d => { D = d; };
export const temDados = () => !!D;
export const serie = id => { const s = D.series[id]; if (!s) throw new Error(`série desconhecida: ${id}`); return s; };
export const tabelado = id => D.tabelas[id];

const soma = a => a.reduce((x, y) => x + y, 0), media = a => soma(a) / a.length;
const variancia = a => { const m = media(a); return media(a.map(x => (x - m) ** 2)); };
export const quantil = (a, q) => { const o = [...a].sort((x, y) => x - y), i = (o.length - 1) * q, b = Math.floor(i); return o[b] + (i - b) * ((o[b + 1] ?? o[b]) - o[b]); };
const ate = n => Array.from({ length: n }, (_, i) => i);
function sorteio(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const normal = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());

// ---------- métodos ----------
// Holt-Winters e seus casos menores: sem gama é Holt, sem beta é a suavização simples. Devolve a previsão e os erros de um passo.
function suavizar(y, h, { alfa = .3, beta = 0, gama = 0, m = 1, amort = 1, vezes = false }) {
  const saz = m > 1 && y.length >= 2 * m, n0 = saz ? m : 1;
  let nivel = media(y.slice(0, n0)), tend = beta ? (saz ? (media(y.slice(m, 2 * m)) - nivel) / m : y[1] - y[0]) : 0;
  const s = saz ? y.slice(0, m).map(v => vezes ? v / nivel : v - nivel) : [], erros = [];
  for (let t = n0; t < y.length; t++) {
    const e = saz ? s[t % m] : vezes ? 1 : 0, base = nivel + amort * tend, prev = vezes && saz ? base * e : base + (saz ? e : 0);
    erros.push(y[t] - prev);
    const novo = alfa * (saz ? (vezes ? y[t] / e : y[t] - e) : y[t]) + (1 - alfa) * base;
    if (beta) tend = beta * (novo - nivel) + (1 - beta) * amort * tend;
    nivel = novo;
    if (saz) s[t % m] = gama * (vezes ? y[t] / nivel : y[t] - nivel) + (1 - gama) * e;
  }
  let acum = 0, f = 1;
  return { erros, prev: ate(h).map(i => { f *= amort; acum += f; const b = nivel + acum * tend; return saz ? (vezes ? b * s[(y.length + i) % m] : b + s[(y.length + i) % m]) : b; }) };
}
const GRADE = [.05, .2, .4, .7];
function melhorAjuste(y, h, p, com) {
  let melhor = null;
  for (const alfa of GRADE) for (const beta of com.beta ? [.02, .1, .3] : [0]) for (const gama of com.gama ? [.05, .2, .5] : [0]) {
    const r = suavizar(y, h, { ...p, alfa, beta, gama }), q = soma(r.erros.map(e => e * e)); if (!melhor || q < melhor.q) melhor = { q, r };
  }
  return melhor.r.prev;
}
const sazonal = (y, h, { m = 1 }) => ate(h).map(i => y[y.length - m + i % m]);
export const METODOS = {
  ultimo: (y, h) => ate(h).map(() => y[y.length - 1]),
  media: (y, h) => ate(h).map(() => media(y)),
  movel: (y, h, { k = 7 }) => ate(h).map(() => media(y.slice(-k))),
  deriva: (y, h) => ate(h).map(i => y[y.length - 1] + (i + 1) * (y[y.length - 1] - y[0]) / (y.length - 1)),
  sazonal,
  // repete o mesmo período do ciclo passado e soma quanto o último ciclo andou em relação ao anterior
  sazderiva: (y, h, { m = 1 }) => { const d = media(y.slice(-m)) - media(y.slice(-2 * m, -m)); return sazonal(y, h, { m }).map((v, i) => v + d * (1 + Math.floor(i / m))); },
  ses: (y, h, p) => suavizar(y, h, { alfa: p.alfa ?? .3 }).prev,
  holt: (y, h, p) => p.auto ? melhorAjuste(y, h, { amort: p.amort ?? 1 }, { beta: true }) : suavizar(y, h, { alfa: p.alfa ?? .3, beta: p.beta ?? .1, amort: p.amort ?? 1 }).prev,
  hw: (y, h, p) => p.auto ? melhorAjuste(y, h, { m: p.m, vezes: p.vezes, amort: p.amort ?? 1 }, { beta: true, gama: true }) : suavizar(y, h, { m: p.m, vezes: p.vezes, alfa: p.alfa ?? .3, beta: p.beta ?? .05, gama: p.gama ?? .2, amort: p.amort ?? 1 }).prev,
};
export const prever = (metodo, y, h, p = {}) => METODOS[metodo](y, h, p);

// ---------- medidas ----------
export function medir(real, prev) {
  const e = real.map((r, i) => prev[i] - r);
  return { mae: media(e.map(Math.abs)), rmse: Math.sqrt(media(e.map(x => x * x))), vies: media(e), mape: real.some(r => r === 0) ? Infinity : media(e.map((x, i) => Math.abs(x / real[i]))) };
}
// erro médio de quem só repete o ciclo anterior, dentro do passado: a unidade do MASE
export const unidade = (y, m) => media(y.slice(m).map((v, i) => Math.abs(v - y[i])));
// datas de corte, da mais antiga para a mais nova
export const cortes = (n, h, quantos, passo = h) => ate(quantos).map(i => n - h - (quantos - 1 - i) * passo);

function origemMovel(s, p) {
  const y = s.y, m = p.m ?? s.m, h = p.h, linhas = cortes(y.length - (p.pula || 0), h, p.cortes ?? 6, p.passo ?? h).map(o => {
    const passado = p.janela ? y.slice(Math.max(0, o - p.janela), o) : y.slice(0, o), real = y.slice(o, o + h);
    return { o, real, prev: prever(p.metodo, passado, h, { ...p, m }), ref: prever(p.ref || 'sazonal', passado, h, { m }), u: unidade(y.slice(0, o), m) };
  });
  return linhas;
}
function fecha(linhas) {
  const r = medir(linhas.flatMap(l => l.real), linhas.flatMap(l => l.prev)), f = medir(linhas.flatMap(l => l.real), linhas.flatMap(l => l.ref));
  return { ...r, maeref: f.mae, ganho: 1 - r.mae / f.mae, mase: media(linhas.map(l => medir(l.real, l.prev).mae / l.u)) };
}

// ---------- autocorrelação e separação ----------
export function acf(y, k) { const m = media(y), v = soma(y.map(x => (x - m) ** 2)); if (!v) return ate(k + 1).map(j => j ? 0 : 1); return ate(k + 1).map(j => soma(y.slice(j).map((x, i) => (x - m) * (y[i] - m))) / v); }
export const diferenca = (y, k = 1) => y.slice(k).map((v, i) => v - y[i]);
export function separar(y, m, vezes = false) {
  const meia = Math.floor(m / 2), t = y.map((_, i) => { if (i < meia || i >= y.length - meia) return null; if (m % 2) return media(y.slice(i - meia, i + meia + 1)); return (soma(y.slice(i - meia + 1, i + meia)) + (y[i - meia] + y[i + meia]) / 2) / m; });
  const sem = y.map((v, i) => t[i] == null ? null : vezes ? v / t[i] : v - t[i]), e = ate(m).map(j => media(sem.filter((v, i) => v != null && i % m === j)));
  const c = media(e), est = e.map(v => vezes ? v / c : v - c), resto = y.map((v, i) => t[i] == null ? null : vezes ? v / (t[i] * est[i % m]) : v - t[i] - est[i % m]);
  return { tend: t, est, resto };
}
// força da estação, de 0 a 1 (Hyndman e Athanasopoulos): quanto sobra de variação depois de tirar a estação
export function forca(y, m) {
  const { est, resto } = separar(y, m), r = resto.filter(v => v != null), sr = resto.map((v, i) => v == null ? null : v + est[i % m]).filter(v => v != null);
  const v = variancia(sr); return v ? Math.max(0, 1 - variancia(r) / v) : 0;
}

// ---------- experimentos da bancada ----------
const LAB = {
  prever(p) {
    const s = serie(p.serie), ls = origemMovel(s, p), u = ls[ls.length - 1], ult = Math.max(2 * (p.m ?? s.m), 24, p.h * 2);
    return { ...fecha(ls), meia: p.alfa ? Math.log(.5) / Math.log(1 - p.alfa) : null, graf: { s, o: u.o, hist: s.y.slice(Math.max(0, u.o - ult), u.o), real: u.real, prev: u.prev, ref: u.ref } };
  },
  // mesma pergunta, dois jeitos de separar treino e teste: dias sorteados no meio do passado ou só o que vem depois
  validacao(p) {
    const y = serie(p.serie).y, h = 14, r = sorteio(7), viz = (t, pode) => { const a = ate(y.length).filter(i => i !== t && pode(i)).sort((a, b) => Math.abs(a - t) - Math.abs(b - t)).slice(0, 2); return media(a.map(i => y[i])); };
    const fim = y.length - h, tr = ate(fim), sorteados = new Set(tr.filter(() => r() < .2)), errosS = [...sorteados].map(t => Math.abs(viz(t, i => i < fim && !sorteados.has(i)) - y[t]));
    const ct = cortes(fim, h, 6), errosT = ct.flatMap(o => ate(h).map(i => Math.abs(viz(o + i, j => j < o) - y[o + i]))), vida = media(cortes(y.length, h, 12).flatMap(o => ate(h).map(i => Math.abs(viz(o + i, j => j < o) - y[o + i]))));
    return { prometido: media(p.corte === 'sorteio' ? errosS : errosT), vida };
  },
  pegadas(p) {
    let y = serie(p.serie).y; const m = p.m ?? serie(p.serie).m; if (p.log) y = y.map(Math.log); if (p.D) y = diferenca(y, m); if (p.d) y = diferenca(y, 1);
    const k = p.k ?? 24, r = acf(y, k), lim = 1.96 / Math.sqrt(y.length);
    return { r1: r[1], rm: r[m] ?? 0, m, fora: r.slice(1).filter(x => Math.abs(x) > lim).length, dp: Math.sqrt(variancia(y)), acf: r.slice(1), lim };
  },
  // pares de passeios aleatórios sem nenhuma ligação entre si
  coincidencia(p) {
    const r = sorteio(20), q = 300, rs = ate(q).map(() => { const a = [0], b = [0]; for (let i = 1; i < p.n; i++) { a.push(a[i - 1] + normal(r)); b.push(b[i - 1] + normal(r)); } const x = p.olhar === 'mudanca' ? diferenca(a) : a, z = p.olhar === 'mudanca' ? diferenca(b) : b, mx = media(x), mz = media(z); return Math.abs(soma(x.map((v, i) => (v - mx) * (z[i] - mz))) / Math.sqrt(soma(x.map(v => (v - mx) ** 2)) * soma(z.map(v => (v - mz) ** 2)))); });
    return { enganos: rs.filter(x => x > .5).length / q, tipica: quantil(rs, .5) };
  },
  separar(p) { const s = serie(p.serie), f = separar(s.y, p.m ?? s.m, p.vezes), r = f.resto.filter(v => v != null), k = Math.floor(r.length / 3), amp = a => Math.sqrt(variancia(a)) * (p.vezes ? media(s.y) : 1); return { forca: forca(s.y, p.m ?? s.m), resto: amp(r), cresce: amp(r.slice(-k)) / amp(r.slice(k, 2 * k)) }; },
  estoque(p) {
    const s = serie(p.serie), h = 7, ls = cortes(s.y.length, h, 12).flatMap(o => { const f = METODOS.sazderiva(s.y.slice(0, o), h, { m: s.m }); return s.y.slice(o, o + h).map((v, i) => [Math.round(f[i] + p.extra), v]); });
    const falta = ls.map(([a, v]) => Math.max(0, v - a)), sobra = ls.map(([a, v]) => Math.max(0, a - v));
    return { custo: media(falta) * p.cf + media(sobra) * p.cs, faltam: media(falta), sobram: media(sobra), dias: falta.filter(Boolean).length / ls.length };
  },
  // faixas: “dentro” usa o erro de um passo dentro do treino e a curva normal; “teste” usa os erros de cortes passados, no mesmo horizonte
  faixa(p) {
    const s = serie(p.serie), y = s.y, h = p.h, m = s.m, q = p.nivel, z = { .5: .674, .8: 1.282, .95: 1.96 }[q], alvo = cortes(y.length - (p.pula || 0), h, p.alvos ?? 50, p.passo ?? 3), K = METODOS[p.metodo || 'sazderiva'], guardado = {}, f = o => guardado[o] ??= K(y.slice(0, o), h, { ...p, m });
    let dentro = 0, larg = 0, n = 0, graf; const H = h - 1;
    for (const o of alvo) {
      const pr = f(o); let margem;
      if (p.jeito === 'dentro') { const e = ate(60).map(i => o - 1 - i).filter(c => c > 2 * m).map(c => y[c] - K(y.slice(0, c), 1, { ...p, m })[0]); const sd = Math.sqrt(media(e.map(x => x * x))); margem = pr.map(() => z * sd); }
      else { const es = ate(p.calibra ?? 40).map(i => o - h - i).filter(c => c > 2 * m); const por = es.map(c => f(c).map((v, i) => Math.abs(v - y[c + i]))); margem = pr.map((_, i) => { const a = por.map(l => l[i]).sort((x, w) => x - w); return a[Math.min(a.length - 1, Math.ceil((a.length + 1) * q) - 1)]; }); }
      const v = y[o + H]; n++; if (Math.abs(v - pr[H]) <= margem[H]) dentro++; larg += 2 * margem[H];
      graf = { s, o, hist: y.slice(Math.max(0, o - Math.max(28, 3 * m)), o), real: y.slice(o, o + h), prev: pr, faixa: pr.map((v2, i) => [v2 - margem[i], v2 + margem[i]]) };
    }
    return { cobertura: dentro / n, largura: larg / n, graf };
  },
  // quanta equipe montar: a previsão mais o quantil dos erros passados, no mesmo horizonte. O custo é medido em datas que a conta não viu
  equipe(p) {
    const s = serie(p.serie), y = s.y, h = p.h, m = s.m, K = METODOS[p.metodo], guardado = {}, f = o => guardado[o] ??= K(y.slice(0, o), h, { ...p, m }), f_ = [], s_ = [];
    for (const o of cortes(y.length - (p.pula || 0), h, p.alvos, 1)) {
      const por = ate(p.calibra).map(i => o - h - i).filter(c => c > 2 * m).map(c => f(c).map((v, i) => y[c + i] - v));
      f(o).forEach((v, i) => { const pede = v + (p.nivel == null ? 0 : quantil(por.map(l => l[i]), p.nivel)); f_.push(Math.max(0, y[o + i] - pede)); s_.push(Math.max(0, pede - y[o + i])); });
    }
    return { customes: media(f_) * p.cf + media(s_) * p.cs, faltam: media(f_), sobram: media(s_), dias: f_.filter(x => x > 1e-9).length / f_.length };
  },
  alerta(p) {
    const s = serie(p.serie), muda = s.muda, sd = Math.sqrt(variancia(s.y.slice(0, 60))); let seg = 0, falsos = 0, aviso = null, solto = true;
    s.y.forEach((v, t) => { seg = Math.abs(v) > p.limiar * sd ? seg + 1 : 0; if (seg >= p.seguidos) { if (t < muda) { if (solto) falsos++; } else if (aviso == null) aviso = t - muda + 1; solto = false; } else solto = true; });
    return { falsos, demora: aviso ?? s.y.length - muda, avisou: aviso == null ? 0 : 1 };
  },
  tabela(p) { const t = tabelado(p.tab), k = t.linhas[p[t.campos[0]]] ? p[t.campos[0]] : t.campos.map(c => p[c]).join('|'), l = t.linhas[k]; if (!l) throw new Error(`sem resultado guardado: ${p.tab} ${k}`); return Object.fromEntries(t.medidas.map((m, i) => [m, l[i]])); },
};
export const experimento = (lab, p) => LAB[lab](p);

// Groundhog.cast: conversa com o Python que roda no worker (js/python/trabalhador.js).
// preparar() adianta o download; rodar(pedido) devolve { ok, casos, saida } ou { semPython } se ele não abriu.
import { trabalhando } from './espera.js';
let W = null, n = 0;
const espera = new Map();
export const TEMPO = 12000; // conta só depois de começar a rodar; o download não entra.

function desligar() { W?.terminate(); W = null; espera.forEach(p => clearTimeout(p.t)); espera.clear(); }
function trabalhador() {
  if (W) return W;
  W = new Worker(new URL('../python/trabalhador.js', import.meta.url), { type: 'module' });
  W.onmessage = e => {
    const p = espera.get(e.data.id);
    if (!p) return;
    if (e.data.fase === 'rodando') { p.aoRodar?.(); p.t = setTimeout(() => { espera.delete(e.data.id); const outros = [...espera]; desligar(); p.ok({ ok: false, erro: { tipo: 'Tempo' }, saida: '' }); outros.forEach(([id, o]) => enviar(id, o)); }, TEMPO); return; } // quem estava na fila volta para ela, num worker novo
    clearTimeout(p.t); espera.delete(e.data.id);
    // se o Python não abriu, a próxima tentativa começa com um worker novo
    if (e.data.falha) { const outros = [...espera.values()]; desligar(); outros.forEach(o => o.ok({ semPython: e.data.falha })); }
    p.ok(e.data.falha ? { semPython: e.data.falha } : e.data.r || {});
  };
  W.onerror = e => { e.preventDefault?.(); const ps = [...espera.values()]; desligar(); ps.forEach(p => p.ok({ semPython: e.message || 'worker' })); };
  return W;
}
function pedir(tipo, pedido, aoRodar) {
  return new Promise(ok => {
    enviar(++n, { ok, aoRodar, tipo, pedido });
  });
}
function enviar(id, o) {
  espera.set(id, o);
  try { trabalhador().postMessage({ id, tipo: o.tipo, pedido: o.pedido }); } catch (e) { espera.delete(id); o.ok({ semPython: String(e) }); }
}
// a pessoa mandou parar: encerra o worker e responde a quem esperava
export function parar() { const ps = [...espera.values()]; desligar(); ps.forEach(p => p.ok({ ok: false, erro: { tipo: 'Parado' }, saida: '' })); }
// a pessoa saiu da tela: um código que ainda roda não segura o próximo exercício (um download em curso continua)
export function largar() { if ([...espera.values()].some(p => p.tipo === 'rodar')) parar(); }
export const preparar = pacotes => pedir('preparar', { pacotes });
export const rodar = (pedido, aoRodar) => trabalhando(pedir('rodar', pedido, aoRodar));

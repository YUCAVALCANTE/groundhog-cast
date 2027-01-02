"""Gera conteudo/series.json: as séries do jogo e os resultados que dependem de bibliotecas pesadas.
- Séries de Seis Semanas: inventadas, com semente fixa. O jogo avisa que são fictícias.
- Séries reais: CO2 em Mauna Loa, vazão do Nilo e manchas solares (statsmodels, domínio público) e passageiros domésticos pagos por mês
  (ANAC, dados abertos; somados por ferramentas/dados/voos.csv).
- Tabelas: SARIMAX (statsmodels), Prophet e LightGBM rodados de verdade, sempre com origem móvel e a mesma referência.
Uso: python3 ferramentas/gerar_series.py (pede numpy, pandas, statsmodels, prophet e lightgbm; leva alguns minutos)"""
import json, logging, warnings, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore"); logging.getLogger("cmdstanpy").disabled = True; logging.getLogger("prophet").disabled = True
R = Path(__file__).resolve().parent.parent
SEM = 51
L = lambda pt, en: {"pt": pt, "en": en}
S = {}
def guarda(id, y, m, freq, ini, nome, un, casas=0, real=False, **x):
    S[id] = {"y": [round(float(v), casas) if casas else int(round(float(v))) for v in y], "m": m, "freq": freq, "ini": ini, "nome": nome, "un": un, **({"real": True} if real else {}), **x}
    return np.array(S[id]["y"], float)
g = lambda k: np.random.default_rng([SEM, k])

# ---------- Seis Semanas ----------
r = g(1); n = 182
pao = guarda("pao", np.array([92, 88, 95, 101, 128, 164, 140])[np.arange(n) % 7] + .06 * np.arange(n) + r.normal(0, 5, n), 7, "D", "2026-01-05", L("Pães vendidos por dia", "Loaves sold per day"), L("pães", "loaves"))
r = g(2); n = 72; mes = np.array([.82, .84, .95, .93, .98, .95, .97, .96, .99, 1.02, 1.08, 1.85]); mes /= mes.mean()
guarda("feira", 420 * (1 + .012 * np.arange(n) / 12) * mes[np.arange(n) % 12] * np.exp(r.normal(0, .03, n)), 12, "M", "2020-01", L("Visitantes da feira por mês", "Fair visitors per month"), L("pessoas", "people"))
r = g(3); n = 96; mes = np.array([1.28, 1.2, 1.02, .9, .84, .8, .82, .86, .92, 1.0, 1.1, 1.26])
guarda("armazem", (180 + 2.4 * np.arange(n)) * mes[np.arange(n) % 12] * np.exp(r.normal(0, .03, n)), 12, "M", "2018-01", L("Caixas de lenha por mês", "Crates of firewood per month"), L("caixas", "crates"))
r = g(4); n = 168; niv = 60 + np.cumsum(r.normal(0, 1.6, n)); niv[90:] += 14
guarda("cafe", niv + r.normal(0, 3.5, n), 7, "D", "2026-01-05", L("Cafés vendidos por dia", "Coffees sold per day"), L("cafés", "coffees"))
r = g(5); n = 420; niv = 300 + np.cumsum(r.normal(0, 4, n))
guarda("usina", niv + np.array([10, 14, 12, 8, 4, -22, -26])[np.arange(n) % 7] + r.normal(0, 4, n), 7, "D", "2025-01-06", L("Energia da usina por dia", "Power plant output per day"), L("MWh", "MWh"))
r = g(6); n = 150; e = r.standard_t(6, n) * .8; e[100:] += np.linspace(.4, 4.2, 50)
guarda("erros", e * 5, 1, "D", "2026-02-01", L("Erro da previsão por dia", "Forecast error per day"), L("pães", "loaves"), 1, muda=100)
r = g(7); n = 30
S["passeio"] = None; guarda("passeio", 100 + np.cumsum(g(8).normal(0, 2, 200)), 7, "D", "2026-01-05", L("Um passeio aleatório", "A random walk"), L("pontos", "points"), 1)

# ---------- séries reais ----------
import statsmodels, statsmodels.api as sm
co2 = sm.datasets.co2.load_pandas().data["co2"].resample("MS").mean().interpolate()["1990-01":"2001-12"]
guarda("co2", co2, 12, "M", "1990-01", L("CO₂ no ar em Mauna Loa", "CO₂ in the air at Mauna Loa"), L("ppm", "ppm"), 1, real=True)
nilo = sm.datasets.nile.load_pandas().data["volume"]
guarda("nilo", nilo, 1, "A", "1871", L("Vazão anual do Nilo", "Annual flow of the Nile"), L("x 10⁸ m³", "x 10⁸ m³"), real=True)
sol = sm.datasets.sunspots.load_pandas().data; sol = sol[sol.YEAR >= 1900]
guarda("manchas", sol.SUNACTIVITY, 11, "A", "1900", L("Manchas solares por ano", "Sunspots per year"), L("manchas", "spots"), real=True)
voos = pd.read_csv(R / "ferramentas/dados/voos.csv"); guarda("voos", voos.PASSAGEIROS_PAGOS / 1e6, 12, "M", "2010-01", L("Passageiros domésticos pagos por mês no Brasil", "Paid domestic passengers per month in Brazil"), L("milhões", "million"), 2, real=True)

# ---------- pista de esqui: neve informada ----------
r = g(9); n = 150; neve = np.zeros(n); x = 10.
for t in range(n): x = .8 * x + r.gamma(1.1, 2.2); neve[t] = x
neve = np.round(neve); prevista = np.maximum(0, np.round(neve + r.normal(0, 2.2, n)))
ru = np.zeros(n)
for t in range(1, n): ru[t] = .65 * ru[t - 1] + r.normal(0, 14)
fds = np.array([0, 0, 0, 0, 30, 95, 80])[np.arange(n) % 7]
pista = guarda("pista", np.maximum(0, 130 + 9 * neve + fds + ru), 7, "D", "2025-12-01", L("Visitantes da pista por dia", "Ski slope visitors per day"), L("pessoas", "people"), neve=[int(v) for v in neve], informada=[int(v) for v in prevista])

# ---------- mercado: Carnaval, Páscoa e promoções ----------
def pascoa(a):
    b, c, d = a % 19, a // 100, a % 100; e, f = c // 4, c % 4; gg = (c + 8) // 25; h = (19 * b + c - e - (c - gg + 1) // 3 + 15) % 30
    i, k = d // 4, d % 4; l = (32 + 2 * f + 2 * i - h - k) % 7; m = (b + 11 * h + 22 * l) // 451
    return pd.Timestamp(a, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)
dias = pd.date_range("2022-01-01", "2025-12-31"); r = g(10); n = len(dias); ano = dias.dayofyear.values / 365.25
carnaval = {pascoa(a) - pd.Timedelta(days=47) for a in range(2022, 2027)}; pasc = {pascoa(a) for a in range(2022, 2027)}
promo = {pd.Timestamp(a, m, d) for a, m, d in [(2022, 5, 14), (2022, 9, 10), (2022, 11, 25), (2023, 4, 22), (2023, 8, 12), (2023, 11, 24), (2024, 6, 8), (2024, 9, 21), (2024, 11, 29), (2025, 5, 31), (2025, 8, 23), (2025, 11, 28)]}
tend = 500 + .18 * np.arange(n) - .26 * np.maximum(0, np.arange(n) - 820); ef = np.zeros(n)
for i, d in enumerate(dias):
    for k, v in [(-3, 120), (-2, 200), (-1, 170), (0, 90), (1, -140)]:
        if d - pd.Timedelta(days=k) in carnaval: ef[i] += v
    for k, v in [(-3, 130), (-2, 190), (-1, 320), (0, -180)]:
        if d - pd.Timedelta(days=k) in pasc: ef[i] += v
    if d in promo: ef[i] += 260
merc = guarda("mercado", tend + 45 * np.cos(2 * np.pi * (ano - .97)) + np.array([-30, -35, -20, 0, 55, 110, -60])[dias.dayofweek] + ef + r.normal(0, 18, n), 7, "D", "2022-01-01", L("Vendas do mercado por dia", "Market sales per day"), L("vendas", "sales"))
FER = pd.DataFrame([{"holiday": "carnaval", "ds": d, "lower_window": -3, "upper_window": 1} for d in sorted(carnaval)] + [{"holiday": "pascoa", "ds": d, "lower_window": -3, "upper_window": 0} for d in sorted(pasc)] + [{"holiday": "promocao", "ds": d, "lower_window": 0, "upper_window": 0} for d in sorted(promo)])

T = {}
mae = lambda a, b: float(np.mean(np.abs(np.asarray(a) - np.asarray(b))))
def origens(n, h, q, passo): return [n - h - (q - 1 - i) * passo for i in range(q)]

def um_arima(a):
    (p, d, q), saz, x = a; from statsmodels.tsa.statespace.sarimax import SARIMAX; from statsmodels.stats.diagnostic import acorr_ljungbox
    X = {"nao": None, "informada": "i", "medida": "m"}[x]; er, h = [], 7; O = origens(150, h, 8, 7); so = (1, 0, 1, 7) if saz else (0, 0, 0, 0)
    for o in O:
        ex = None if X is None else neve[:o, None]; fu = None if X is None else (prevista if X == "i" else neve)[o:o + h, None]
        f = SARIMAX(pista[:o], exog=ex, order=(p, d, q), seasonal_order=so, trend="c" if d == 0 else None, enforce_stationarity=False, enforce_invertibility=False).fit(disp=False, maxiter=200)
        er.append(mae(f.forecast(h, exog=fu), pista[o:o + h]))
    o = O[-1]; ex = None if X is None else neve[:o, None]
    f = SARIMAX(pista[:o], exog=ex, order=(p, d, q), seasonal_order=so, trend="c" if d == 0 else None, enforce_stationarity=False, enforce_invertibility=False).fit(disp=False, maxiter=200)
    lb = float(acorr_ljungbox(f.resid[14:], lags=[14], model_df=p + q + (2 if saz else 0)).lb_pvalue.iloc[0])
    return f"{p}{d}{q}|{'sim' if saz else 'nao'}|{x}", [round(float(np.mean(er)), 1), round(lb, 3), round(float(f.aic), 0)]

def um_prophet(a):
    fer, cps, modo = a; from prophet import Prophet; er, es = [], []; H = 30; df = pd.DataFrame({"ds": dias, "y": merc})
    esp = np.array([any(abs((d - k).days) <= 3 for k in carnaval | pasc) or d in promo for d in dias])
    for o in origens(n_m, H, 12, 30):
        m = Prophet(holidays=FER if fer == "sim" else None, changepoint_prior_scale=cps, seasonality_mode=modo, weekly_seasonality=True, yearly_seasonality=True, daily_seasonality=False)
        m.fit(df[:o]); p = m.predict(df[["ds"]][o:o + H]).yhat.values; e = np.abs(p - merc[o:o + H]); er.append(e); es.append(e[esp[o:o + H]])
    return f"{fer}|{cps}|{modo}", [round(float(np.concatenate(er).mean()), 1), round(float(np.concatenate(es).mean()), 1)]
n_m = len(merc)

def farmacia():
    import lightgbm as lgb
    r = g(11); sem = 156; H = 4; it = []
    for i in range(300):
        gr = "sempre" if i < 120 else "estacao" if i < 220 else "raros"; t = np.arange(sem)
        if gr == "sempre": y = r.poisson(np.maximum(1, r.uniform(20, 90) * (1 + r.uniform(-.15, .35) * t / sem)))
        elif gr == "estacao": y = r.poisson(np.maximum(.5, r.uniform(15, 60) * (1 + .75 * np.cos(2 * np.pi * (t / 52 - r.choice([.05, .5, .55])))) * np.exp(np.cumsum(r.normal(0, .02, sem)))))
        else: y = r.binomial(1, r.uniform(.06, .2), sem) * (1 + r.poisson(r.uniform(1, 4), sem))
        it.append((gr, y.astype(float)))
    Y = np.array([y for _, y in it]); G = np.array([x for x, _ in it]); LAGS = [1, 2, 3, 4, 8, 13, 52]
    def tab(t, alvo):  # só o que se sabe na semana t; prevê t+H-1
        b = Y[:, :t]; X = np.column_stack([b[:, -k] for k in LAGS] + [b[:, -k:].mean(1) for k in (4, 13, 26)] + [np.full(300, (t + H) % 52), b[:, -52 + H - 1], (b[:, -26:] == 0).mean(1)]); return X, (Y[:, t + H - 1] if alvo else None)
    def croston(y, a=.1):
        z = x = None; q = 1
        for v in y:
            if v > 0: z = v if z is None else z + a * (v - z); x = q if x is None else x + a * (q - x); q = 1
            else: q += 1
        return 0 if z is None else (1 - a / 2) * z / x
    res = {}; O = [sem - H - 4 * k for k in range(8)][::-1]; real = np.array([Y[:, t + H - 1] for t in O])
    F = {"repetir": np.array([Y[:, t - 1] for t in O]), "anopassado": np.array([Y[:, t - 52 + H - 1] for t in O]), "media": np.array([Y[:, t - 13:t].mean(1) for t in O]), "croston": np.array([[croston(y[:t]) for y in Y] for t in O]), "lgbm": []}
    for t in O:
        Tr = [tab(k, True) for k in range(56, t - H + 1)]
        m = lgb.train({"objective": "l2", "learning_rate": .04, "num_leaves": 15, "min_data_in_leaf": 60, "verbose": -1, "seed": 1, "num_threads": 2}, lgb.Dataset(np.vstack([a for a, _ in Tr]), np.concatenate([b for _, b in Tr])), 250)
        F["lgbm"].append(np.maximum(0, m.predict(tab(t, False)[0])))
    u = np.maximum(.05, np.array([np.abs(np.diff(y[:O[0]])).mean() for y in Y])); uq = np.sqrt(np.maximum(.01, np.array([(np.diff(y[:O[0]]) ** 2).mean() for y in Y])))
    for k, f in F.items():
        e = np.asarray(f) - real
        for gr in ("todos", "sempre", "estacao", "raros"):
            s = np.ones(300, bool) if gr == "todos" else G == gr; res[f"{k}|{gr}"] = [round(float((np.abs(e[:, s]).mean(0) / u[s]).mean()), 2), round(float((np.sqrt((e[:, s] ** 2).mean(0)) / uq[s]).mean()), 2), round(float(e[:, s].mean() / real[:, s].mean()), 3)]
    return res, [int(v) for v in Y[225][:104]]

# ---------- voos: a corrida do projeto final, com três famílias e a média delas ----------
VOOS, HV, CRISE = np.array(S["voos"]["y"]), 6, (122, 144)  # o período marcado vai de mar/2020 a dez/2021, antes de qualquer corte recente
def um_voo(a):
    k, o, marca = a; from statsmodels.tsa.holtwinters import ExponentialSmoothing as HW; from statsmodels.tsa.statespace.sarimax import SARIMAX; from statsmodels.stats.diagnostic import acorr_ljungbox
    p = VOOS[:o].copy()
    if k == "ref": return p[-12:][:HV], None
    if marca == "marcada" and k == "sarima": p[slice(*CRISE)] = np.nan
    if marca == "marcada" and k == "hw":  # o Holt-Winters não aceita vazio: cada mês do buraco recebe o do ano anterior
        for i in range(*CRISE): p[i] = p[i - 12]
    f = HW(p, trend="add", damped_trend=True, seasonal="mul", seasonal_periods=12).fit() if k == "hw" else SARIMAX(p, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit(disp=False)
    if o > CRISE[0]: return np.asarray(f.forecast(HV)), None  # com o buraco no meio, o teste do resíduo não vale
    return np.asarray(f.forecast(HV)), float(acorr_ljungbox(f.resid[14:], lags=[24], model_df=2 if k == "sarima" else 0).lb_pvalue.iloc[0])
def voos(ex):
    """voospre: 24 cortes que terminam em dez/2019. voosrec: 24 cortes que terminam seis meses antes do fim. voosfim: os seis meses guardados e os seis seguintes."""
    n = len(VOOS); ks = ["ref", "hw", "sarima"]; fins = {"voospre": 120, "voosrec": n - HV}; O = {t: [f - HV - i for i in range(24)][::-1] for t, f in fins.items()}
    J = [(k, o, "crua") for k in ks for o in sorted({*O["voospre"], *O["voosrec"], 120, n - HV, n})] + [(k, o, "marcada") for k in ks for o in sorted({*O["voosrec"], n - HV, n})]; R = dict(zip(J, ex.map(um_voo, J)))
    def corrida(t, mc):
        prev = lambda k, o: np.mean([R[q, o, mc][0] for q in ks], axis=0) if k == "media" else R[k, o, mc][0]
        real = np.array([VOOS[o:o + HV] for o in O[t]]); er = {k: np.array([prev(k, o) for o in O[t]]) - real for k in [*ks, "media"]}; m = {k: np.abs(e).mean(1) for k, e in er.items()}; rf = m["ref"].mean(); r2 = lambda v: [round(float(x), 2) for x in v]
        lin = {k: [round(float(m[k].mean()), 3), round(float(rf), 3), round(float(1 - m[k].mean() / rf), 3), round(float(e.mean()), 3), int((m[k] < m["ref"]).sum()), None if k in ("ref", "media") or t == "voosrec" else round(R[k, fins[t], mc][1], 3)] for k, e in er.items()}
        q = int(np.ceil(25 * .8)) - 1  # conformal de 80% por passo: a margem usa o tamanho do erro; a equipe, o erro com sinal
        fim = {k: {"guardado": r2(prev(k, n - HV)), "adiante": r2(prev(k, n)), "margem": r2(np.sort(np.abs(e), axis=0)[q]), "equipe": r2(np.sort(-e, axis=0)[q])} for k, e in er.items()} if t == "voosrec" else None
        return lin, fim
    base = {"medidas": ["mae", "maeref", "ganho", "vies", "ganhou", "ljung"], "feito": f"statsmodels {statsmodels.__version__}"}; cr = {mc: corrida("voosrec", mc) for mc in ("crua", "marcada")}
    T["voospre"] = {"campos": ["metodo"], **base, "linhas": corrida("voospre", "crua")[0]}
    T["voosrec"] = {"campos": ["metodo", "crise"], **base, "linhas": {f"{k}|{mc}": v for mc, (lin, _) in cr.items() for k, v in lin.items()}}
    T["voosfim"] = {f"{k}|{mc}": v for mc, (_, fim) in cr.items() for k, v in fim.items()}

ARIMAS = [(o, s, x) for o in [(1, 0, 0), (0, 1, 1), (1, 1, 1), (2, 0, 1)] for s in (False, True) for x in ("nao", "informada", "medida")]
def guarda_pista(ar):
    refp = round(float(np.mean([mae([pista[o - 7 + i] for i in range(7)], pista[o:o + 7]) for o in origens(150, 7, 8, 7)])), 1)
    T["pista"] = {"campos": ["ordem", "saz", "neve"], "medidas": ["mae", "ljung", "aic", "maeref", "ganho"], "linhas": {k: v + [refp, round(1 - v[0] / refp, 3)] for k, v in ar.items()}, "feito": f"statsmodels {statsmodels.__version__}, SARIMAX"}

if __name__ == "__main__":
    if "--arima" in sys.argv:  # só as tabelas do statsmodels: a pista e a corrida do projeto final
        with ProcessPoolExecutor() as ex: guarda_pista(dict(ex.map(um_arima, ARIMAS))); voos(ex)
        A = R / "conteudo/series.json"; d = json.loads(A.read_text(encoding="utf-8")); assert d["series"]["voos"]["y"] == S["voos"]["y"]; d["tabelas"].update(T); A.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); print(json.dumps(T, ensure_ascii=False)); sys.exit()
    import prophet, lightgbm
    with ProcessPoolExecutor() as ex:
        ff = ex.submit(farmacia)
        ar = dict(ex.map(um_arima, ARIMAS))
        pr = dict(ex.map(um_prophet, [(f, c, m) for f in ("nao", "sim") for c in (.001, .05, .5) for m in ("additive", "multiplicative")]))
        fa, raro = ff.result(); voos(ex)
    OM = origens(n_m, 30, 12, 30); esp = np.array([any(abs((d - k).days) <= 3 for k in carnaval | pasc) or d in promo for d in dias]); refs = {}
    from statsmodels.tsa.holtwinters import ExponentialSmoothing as HW
    for nome, f in {"ref": lambda o: np.array([merc[o - 7 + i % 7] for i in range(30)]), "ano": lambda o: merc[o - 364:o - 334], "hw": lambda o: HW(merc[:o], trend="add", damped_trend=True, seasonal="add", seasonal_periods=7).fit().forecast(30)}.items():
        e = [np.abs(f(o) - merc[o:o + 30]) for o in OM]; refs[nome] = [round(float(np.concatenate(e).mean()), 1), round(float(np.concatenate([a[esp[o:o + 30]] for a, o in zip(e, OM)]).mean()), 1)]
    S["raro"] = {"y": raro, "m": 52, "freq": "S", "ini": "2024-01-01", "nome": L("Um colírio raro, por semana", "A rare eye drop, per week"), "un": L("caixas", "boxes")}
    guarda_pista(ar)
    T["mercado"] = {"campos": ["modelo", "fer", "cps"], "medidas": ["mae", "maeesp", "maeref", "ganho"], "linhas": {}, "feito": f"Prophet {prophet.__version__}; Holt-Winters: statsmodels {statsmodels.__version__}"}
    lin = T["mercado"]["linhas"]; w = lambda v: v + [refs["ref"][0], round(1 - v[0] / refs["ref"][0], 3)]
    for k, v in pr.items():
        f, c, m = k.split("|"); lin[f"{'psoma' if m == 'additive' else 'pvezes'}|{f}|{c}"] = w(v)
    for k in ("ref", "ano", "hw"): lin[k] = w(refs[k])
    T["farmacia"] = {"campos": ["modelo", "grupo"], "medidas": ["mase", "rmsse", "viesp"], "linhas": fa, "feito": f"LightGBM {lightgbm.__version__}"}
    saida = {"semente": SEM, "series": S, "tabelas": T}
    (R / "conteudo/series.json").write_text(json.dumps(saida, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    FER.to_csv(R / "ferramentas/dados/feriados.csv", index=False)
    print({k: len(v["y"]) for k, v in S.items()}); print(json.dumps(T, ensure_ascii=False, indent=0))

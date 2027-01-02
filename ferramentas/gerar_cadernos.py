"""Gera os dois cadernos opcionais do Google Colab (cadernos/*.ipynb). Uso: python3 ferramentas/gerar_cadernos.py [--conferir]"""
import json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
SITE = "https://yucavalcante.com/groundhog-cast/"
md = lambda t: {"cell_type": "markdown", "metadata": {}, "source": t.strip().splitlines(True)}
py = lambda t: {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": t.strip().splitlines(True)}
def caderno(*cs):
    for i, c in enumerate(cs): c["id"] = f"c{i:02d}"
    return json.dumps({"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}}, "cells": list(cs)}, ensure_ascii=False, indent=1) + "\n"
DADOS = f'''
import json, urllib.request
import numpy as np, pandas as pd

SITE = "{SITE}"
def abrir(caminho):
    pedido = urllib.request.Request(SITE + caminho, headers={{"User-Agent": "Mozilla/5.0"}})
    return urllib.request.urlopen(pedido, timeout=60)

series = json.load(abrir("conteudo/series.json"))["series"]
'''
PROPHET = caderno(
md('''# Prophet de verdade · The real Prophet
Complemento da missão **Uma corrida com a mesma largada**, do [Groundhog.cast](https://yucavalcante.com/groundhog-cast/).

Aqui você roda o Prophet na série do mercado de Seis Semanas (fictícia), com e sem a lista de feriados, e compara com o palpite simples nas mesmas datas. No fim, põe a sua série. Aperte ▶ em cada bloco, de cima para baixo.

*Extra for the mission **A race from the same starting line**. Run Prophet on the (fictional) Six Weeks market series, with and without the holiday list, and compare it with the simple guess on the same dates. At the end, use your own series. Press ▶ on each block, from top to bottom.*'''),
py("%pip install -q prophet==1.6.0"),
md("## 1. Os dados · The data"),
py(DADOS + '''
y = np.array(series["mercado"]["y"], dtype=float)
df = pd.DataFrame({"ds": pd.date_range(series["mercado"]["ini"], periods=len(y)), "y": y})
# feriados passados e futuros, com a janela de dias em volta
# past and future holidays, with the window of days around them
feriados = pd.read_csv(abrir("ferramentas/dados/feriados.csv"), parse_dates=["ds"])
df.plot(x="ds", y="y", figsize=(11, 3), legend=False, title="Vendas por dia · Sales per day")
feriados.head()'''),
md('''## 2. Um ajuste só, para olhar · One fit, to look at
`changepoint_prior_scale` diz o quanto a tendência pode dobrar: pequeno é duro, grande é mole.

*`changepoint_prior_scale` sets how much the trend may bend: small is stiff, large is loose.*'''),
py('''
import logging
from prophet import Prophet
logging.getLogger("cmdstanpy").setLevel(logging.WARNING)

def modelo(com_feriados=True, quebra=0.05):
    return Prophet(holidays=feriados if com_feriados else None, changepoint_prior_scale=quebra,
                   weekly_seasonality=True, yearly_seasonality=True, daily_seasonality=False)

H = 30
m = modelo().fit(df[:-H])
previsto = m.predict(df[["ds"]])
m.plot_components(previsto);'''),
md('''## 3. A corrida, com a mesma largada · The race, from the same line
Doze datas de corte, 30 dias à frente. Em cada uma, cada método só vê o passado. Leva um ou dois minutos.

*Twelve cut dates, 30 days ahead. At each one, every method sees only the past. It takes a minute or two.*'''),
py('''
def semana_passada(passado, h):
    return np.array([passado[-7 + i % 7] for i in range(h)])

cortes = [len(y) - H * k for k in range(12, 0, -1)]
erros = {"palpite simples": [], "Prophet sem feriados": [], "Prophet com feriados": []}
for o in cortes:
    real = y[o:o + H]
    erros["palpite simples"].append(np.abs(semana_passada(y[:o], H) - real).mean())
    for nome, fer in [("Prophet sem feriados", False), ("Prophet com feriados", True)]:
        p = modelo(fer).fit(df[:o]).predict(df[["ds"]][o:o + H]).yhat.values
        erros[nome].append(np.abs(p - real).mean())

placar = pd.DataFrame(erros, index=[df.ds[o].date() for o in cortes])
placar.loc["média"] = placar.mean()
placar.round(1)'''),
md('''## 4. A sua série · Your own series
Troque a lista por seus valores, um por dia, e a data do primeiro. Se o Prophet não ganhar do palpite simples na média, fique com o palpite.

*Swap the list for your values, one per day, and set the first date. If Prophet doesn't beat the simple guess on average, keep the guess.*'''),
py('''
minha = y[-400:]            # troque aqui · change here: [12, 15, 9, ...]
comeco = "2024-11-27"       # data do primeiro valor · date of the first value
h, datas = 14, 6

meu = pd.DataFrame({"ds": pd.date_range(comeco, periods=len(minha)), "y": np.asarray(minha, dtype=float)})
eu, ref = [], []
for o in [len(meu) - h * k for k in range(datas, 0, -1)]:
    real = meu.y.values[o:o + h]
    p = Prophet(weekly_seasonality=True, yearly_seasonality=len(meu) >= 730, daily_seasonality=False).fit(meu[:o]).predict(meu[["ds"]][o:o + h]).yhat.values
    eu.append(np.abs(p - real).mean()); ref.append(np.abs(semana_passada(meu.y.values[:o], h) - real).mean())
print("Prophet:", round(np.mean(eu), 2), "| palpite simples · simple guess:", round(np.mean(ref), 2))'''))
CHRONOS = caderno(
md('''# Um modelo pronto: Chronos · A ready-made model: Chronos
Complemento da missão **Quando o céu esvaziou**, do [Groundhog.cast](https://yucavalcante.com/groundhog-cast/).

O Chronos é um modelo aberto da Amazon, já treinado com muitas séries. Ele prevê uma série nova sem ajuste. Este caderno usa o **Chronos-Bolt pequeno** (`chronos-bolt-small`), mais antigo e mais leve que o Chronos-2 citado na missão, para rodar sem placa de vídeo. Aqui ele corre contra o palpite simples e o AutoARIMA nos passageiros domésticos do Brasil (dados da ANAC), nas mesmas datas.

A primeira execução baixa a biblioteca e os pesos do modelo, e leva alguns minutos. Não precisa de placa de vídeo.

*Extra for the mission **When the sky emptied**. Chronos is an open model by Amazon, already trained on many series. It forecasts a new one without fitting. This notebook uses the **small Chronos-Bolt** (`chronos-bolt-small`), older and lighter than the Chronos-2 mentioned in the mission, so it runs with no graphics card. Here it races the simple guess and AutoARIMA on Brazil's domestic passengers (ANAC data), on the same dates. The first run downloads the library and the model weights and takes a few minutes. No graphics card needed.*'''),
py("%pip install -q chronos-forecasting==3.0.0 statsforecast==2.1.1"),
md("## 1. Os dados · The data"),
py(DADOS + '''
y = np.array(series["voos"]["y"], dtype=float)
datas = pd.date_range(series["voos"]["ini"], periods=len(y), freq="MS")
pd.Series(y, datas).plot(figsize=(11, 3), title="Passageiros por mês, em milhões · Passengers per month, millions");'''),
md("## 2. Os três candidatos · The three candidates"),
py('''
import torch
from chronos import BaseChronosPipeline
from statsforecast.models import AutoARIMA

chronos = BaseChronosPipeline.from_pretrained("amazon/chronos-bolt-small", device_map="cpu")

def usar_chronos(passado, h):
    faixas, media = chronos.predict_quantiles(torch.tensor(passado, dtype=torch.float32), prediction_length=h, quantile_levels=[0.1, 0.5, 0.9])
    return faixas[0, :, 1].numpy()

def usar_arima(passado, h):
    return AutoARIMA(season_length=12).forecast(y=passado, h=h)["mean"]

def ano_passado(passado, h):
    return np.array([passado[-12 + i % 12] for i in range(h)])

metodos = {"palpite simples": ano_passado, "AutoARIMA": usar_arima, "Chronos": usar_chronos}'''),
md('''## 3. A corrida · The race
Primeiro em tempos normais, depois com a queda de 2020 no meio. Ninguém adivinha abril de 2020.

*First in normal times, then with the 2020 fall in the middle. Nobody foresees April 2020.*'''),
py('''
def correr(cortes, h=6):
    return pd.DataFrame({n: [np.abs(f(y[:o], h) - y[o:o + h]).mean() for o in cortes] for n, f in metodos.items()}, index=[datas[o].strftime("%Y-%m") for o in cortes])

mes = lambda a, m: (a - 2010) * 12 + m - 1
normal = correr([mes(a, m) for a in (2017, 2018) for m in (1, 7)] + [mes(a, m) for a in (2024, 2025) for m in (1, 7)])
quebra = correr([mes(2019, 11), mes(2020, 4), mes(2020, 10), mes(2021, 4)])
for nome, t in [("Tempos normais · Normal times", normal), ("A quebra · The break", quebra)]:
    print(nome); t.loc["média"] = t.mean(); print(t.round(2), "\\n")'''),
md('''## 4. Para pensar · To think about
- O Chronos pode ter visto séries parecidas no treino. O teste justo é na **sua** série.
- Se ele empatar com o palpite simples, o palpite é mais barato e mais fácil de explicar.
- Troque `y` pela sua série mensal e rode de novo a corrida, com os cortes dela.

*Chronos may have seen similar series in training: the fair test is on **your** series. If it ties with the simple guess, the guess is cheaper and easier to explain. Swap `y` for your monthly series and run the race again, with its own cuts.*'''))
ruim = []
for nome, txt in (("prophet", PROPHET), ("chronos", CHRONOS)):
    f = RAIZ / f"cadernos/{nome}.ipynb"
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: ruim.append(nome)
    else: f.parent.mkdir(exist_ok=True); f.write_text(txt, encoding="utf-8")
if ruim: sys.exit("fora de dia (rode python3 ferramentas/gerar_cadernos.py): " + ", ".join(ruim))
print("cadernos em dia")

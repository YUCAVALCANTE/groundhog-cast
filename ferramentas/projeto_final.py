"""Projeto final do Groundhog.cast: "O almanaque de Seis Semanas". Dez passos, 100 pontos, sem dica."""
from conteudo import *

def dec(tema, dim, lab, pontos, ok, nao, essencial=False, contexto=None):
    e = {k: v for k, v in lab.items() if k != "enunciado"}
    d = {"tema": tema, "dimensao": dim, "enunciado": lab["enunciado"], "lab": e, "pontos": pontos, "porque_ok": ok, "porque_nao": nao}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
def esc(tema, dim, enunciado, opcoes, essencial=False, contexto=None):
    d = {"tema": tema, "dimensao": dim, "enunciado": enunciado, "opcoes": [{"texto": t, "pontos": p, "porque": q} for t, p, q in opcoes]}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
V = L("—", "—"); PV = [V, V]

PEDIDO = nota(L("Raposa, a Prefeita: “Um aeroporto quer saber quantos passageiros o país terá nos próximos **seis meses**, para montar as equipes. Avisem com faixa, com data e com o nome de quem responde. Desta vez eu li o capítulo inteiro.”", "Fox, the Mayor: “An airport wants to know how many passengers the country will have over the next **six months**, to plan its crews. Give us a range, a date and the name of whoever answers for it. This time I read the whole chapter.”"), L("O pedido", "The request"))

PROJETO = {
 "id": "projeto-final", "minimo": 75,
 "titulo": L("O almanaque de Seis Semanas", "The Six Weeks almanac"),
 "cenario": L("Hoje quem escreve a página do almanaque é você. A série é de verdade: os passageiros dos voos domésticos do Brasil, mês a mês, publicados pela ANAC. Da limpeza até a regra de revisão. E no meio do caminho tem um abril de 2020.",
   "Today you write the almanac's page. The series is real: passengers on Brazil's domestic flights, month by month, published by ANAC, the aviation agency. From cleaning to the review rule. And halfway through there's an April 2020."),
 "como": L("São dez passos, sem dica. Vale 100 pontos e passa com **75**.\n- Quatro passos são **essenciais**: arrumar a série, achar o vazamento, comparar de forma justa e a mudança brusca. Neles, só o acerto completo vale.\n- Dá para refazer quantas vezes quiser. Vale a melhor nota.\n- No fim, você leva o parecer por dimensão e a página do almanaque.",
   "There are ten steps, with no hints. It's worth 100 points and the pass mark is **75**.\n- Four steps are **essential**: tidying the series, finding the leak, comparing fairly and the sudden change. On those, only a fully right answer counts.\n- You can redo it as often as you like. Your best score counts.\n- At the end you take away the verdict by dimension and the almanac page."),
 "entrega": L("""TÍTULO
Passageiros de voos domésticos no Brasil, próximos seis meses

PARA QUAL DECISÃO
Montar as equipes do aeroporto. Vale por seis meses.

DADOS
ANAC, passageiros pagos por mês, desde janeiro de 2010.
Anote aqui a data de corte: o último mês que a previsão conhecia.

COMO FOI ESCOLHIDO
Referência: repetir o mesmo mês do ano anterior.
Holt-Winters venceu a referência por mais de 20% em seis datas de corte, antes de 2020.
Depois da quebra, a escolha foi refeita. Nos anos recentes, com 12 meses de horizonte, a referência é que venceu.

FAIXA
80%, feita com os erros a seis meses em datas não vistas. Confira a cobertura todo mês.

O QUE A PREVISÃO NÃO SABE
Crise, greve, falência de empresa aérea e mudança de regra.
Março de 2020 em diante está marcado: aqueles meses não servem de estação.

REVISÃO
Todo mês, quando a ANAC publica. Dois meses seguidos fora da faixa: suspender, avisar e refazer.
Quem responde: escreva seu nome.

REGISTRO
Cada versão fica guardada como foi entregue.""", """TITLE
Passengers on domestic flights in Brazil, next six months

FOR WHICH DECISION
Planning the airport's crews. Valid for six months.

DATA
ANAC, paid passengers per month, since January 2010.
Write the cut date here: the last month the forecast knew about.

HOW IT WAS CHOSEN
Baseline: repeat the same month of the previous year.
Holt-Winters beat the baseline by more than 20% over six cut dates, before 2020.
After the break, the choice was made again. In recent years, at a 12-month horizon, it's the baseline that won.

RANGE
80%, built from six-month errors on unseen dates. Check coverage every month.

WHAT THE FORECAST DOESN'T KNOW
Crises, strikes, airline bankruptcies and changes in the rules.
March 2020 onwards is marked: those months don't count as season.

REVIEW
Every month, when ANAC publishes. Two months in a row outside the range: suspend, tell people and rebuild.
Who answers for it: write your name.

LOG
Every version is kept as delivered."""),
 "decisoes": [
  esc(L("Ler a série", "Reading the series"), "serie", L("Antes de qualquer conta, o que o gráfico de 2010 a 2019 mostra?", "Before any sums, what does the 2010 to 2019 chart show?"),
    [(L("Um crescimento constante, que segue no mesmo ritmo até o fim", "Steady growth that keeps the same pace right to the end"), 0, L("De 2015 em diante o crescimento para.", "From 2015 on, growth stops.")),
     (L("Uma estação de 12 meses e uma subida que perdeu força perto de 2015", "A 12-month season and a rise that lost strength around 2015"), 5, L("Picos em janeiro e julho, todo ano, sobre uma linha que se acalma.", "Peaks in January and July every year, over a line that calms down.")),
     (L("Um passeio sem padrão, em que só o último mês ajuda a prever", "A walk with no pattern, where only the last month helps forecasting"), 0, L("Janeiro é alto todo ano. Isso é padrão.", "January is high every year. That's a pattern."))],
    contexto=[PEDIDO, grafico("voos", L("Passageiros por mês, 2010 a 2019 (ANAC)", "Passengers per month, 2010 to 2019 (ANAC)"), ate=120)]),
  dec(L("Arrumar a série", "Tidying the series"), "serie", python(L("O arquivo chegou com meses repetidos e meses faltando. Devolva a lista de `inicio` até `fim`, com `None` onde não há dado. Se um mês repete, vale o **último** registro", "The file arrived with duplicate months and missing months. Return the list from `start` to `end`, with `None` where there's no data. If a month repeats, the **last** record counts"), "arrumar.py", """
def arrumar(registros, inicio, fim):
    «# registros: lista de (mes, valor), fora de ordem; mes é um inteiro|# records: list of (month, value), out of order; month is an integer»
    return [valor for mes, valor in registros]
""", [caso(L("Mês faltando vira None, e não zero", "A missing month becomes None, not zero"), "def test_falta():\n    assert arrumar([(1, 5.9), (3, 5.5)], 1, 3) == [5.9, None, 5.5]"),
      caso(L("No repetido vale o último", "For a duplicate the last one counts"), "def test_repetido():\n    assert arrumar([(2, 9), (1, 4), (2, 5)], 1, 2) == [4, 5]"),
      caso(L("Um zero de verdade continua zero", "A true zero stays zero"), "def test_zero():\n    assert arrumar([(1, 0), (2, 3)], 1, 3) == [0, 3, None]")], """
def arrumar(registros, inicio, fim):
    valores = dict(registros)
    return [valores.get(mes) for mes in range(inicio, fim + 1)]
""", V, PV), 10, L("Buraco fica visível, repetido não conta duas vezes, e zero continua sendo zero.", "Gaps stay visible, duplicates don't count twice, and zero is still zero."), L("Um dos testes não passou. Confira o mês que falta, o repetido e o zero verdadeiro.", "One of the tests failed. Check the missing month, the duplicate and the true zero."), True),
  esc(L("A referência", "The baseline"), "validacao", L("Qual palpite simples todo modelo vai ter de vencer, para **seis meses** à frente?", "Which simple guess will every model have to beat, **six months** ahead?"),
    [(L("A média de todos os meses desde 2010", "The average of every month since 2010"), 0, L("Ela ignora a subida e a estação. Fácil demais de vencer.", "It ignores the rise and the season. Far too easy to beat.")),
     (L("Repetir o último mês conhecido seis vezes", "Repeat the last known month six times"), 3, L("Serve para série sem estação. Aqui levaria janeiro até junho.", "Fine for a series with no season. Here it would carry January all the way to June.")),
     (L("Repetir o mesmo mês do ano anterior", "Repeat the same month of the previous year"), 10, L("Com estação de 12 meses, é o adversário honesto.", "With a 12-month season, it's the honest opponent."))]),
  dec(L("Achar o vazamento", "Finding the leak"), "validacao", cacar(L("Um colega mandou este código, com erro quase zero. Marque as **duas** linhas que deixam o futuro entrar", "A colleague sent this code, with nearly zero error. Mark the **two** lines that let the future in"), "previsao.py", """
import pandas as pd
from lightgbm import LGBMRegressor
from sklearn.model_selection import train_test_split

base = pd.read_csv("voos.csv", parse_dates=["data"])
base["mes"] = base["data"].dt.month
base["atraso_12"] = base["valor"].shift(12)
base["media_3"] = base["valor"].rolling(3, center=True).mean()
base = base.dropna()

colunas = ["mes", "atraso_12", "media_3"]
treino, teste = train_test_split(base, test_size=12, shuffle=True)
modelo = LGBMRegressor().fit(treino[colunas], treino["valor"])
previsto = modelo.predict(teste[colunas])
""", ["center=True", "shuffle=True"], V, PV), 10, L("A média centrada usa o mês seguinte e o próprio alvo. E sortear as linhas do teste põe meses futuros no treino. O atraso de 12 está certo: a seis meses, ele já é conhecido.", "The centred average uses the next month and the target itself. And shuffling the test rows puts future months in training. The 12-month lag is right: six months out, it's already known."), L("São a média **centrada** (linha 8) e o sorteio das linhas de teste (linha 12). O atraso de 12 meses é permitido, porque já era conhecido.", "They're the **centred** average (line 8) and the shuffled test rows (line 12). The 12-month lag is allowed, because it was already known."), True),
  dec(L("A comparação justa", "The fair comparison"), "validacao", python(L("Compare os métodos **nas mesmas datas**, cada um vendo só o passado. Devolva o erro médio absoluto de cada um, juntando todos os cortes", "Compare the methods **on the same dates**, each seeing only the past. Return each one's mean absolute error, pooling every cut"), "comparar.py", """
import numpy as np

def comparar(serie, metodos, cortes, h):
    «# metodos: {nome: funcao(passado, h) que devolve h previsões}|# methods: {name: function(past, h) returning h forecasts}»
    «# corte 24: o passado é serie[:24] e o primeiro mês previsto é serie[24]|# cut 24: the past is series[:24] and the first forecast month is series[24]»
    return {}
""", [caso(L("Dois métodos, dois cortes", "Two methods, two cuts"), "def test_dois():\n    serie = [1, 2, 3, 4, 5, 6]\n    metodos = {'ultimo': lambda p, h: [p[-1]] * h, 'zero': lambda p, h: [0] * h}\n    r = comparar(serie, metodos, [2, 4], 2)\n    assert abs(r['ultimo'] - 1.5) < 1e-9 and abs(r['zero'] - 4.5) < 1e-9".replace("'zero'", "'reta'")),
      caso(L("Nenhum método recebe o futuro", "No method receives the future"), "def test_passado():\n    vistos = []\n    def guarda(passado, h):\n        vistos.append(list(passado))\n        return [0] * h\n    comparar([5, 6, 7, 8], {'a': guarda}, [1, 3], 1)\n    assert vistos == [[5], [5, 6, 7]]".replace("vistos", "lista"))], """
import numpy as np

def comparar(serie, metodos, cortes, h):
    resultado = {}
    for nome, prever in metodos.items():
        erros = []
        for corte in cortes:
            previsto = np.array(prever(serie[:corte], h))
            erros.extend(np.abs(np.array(serie[corte:corte + h]) - previsto))
        resultado[nome] = float(np.mean(erros))
    return resultado
""", V, PV), 10, L("Mesmas datas, mesmo horizonte, só passado. Agora a comparação quer dizer alguma coisa.", "Same dates, same horizon, past only. Now the comparison means something."), L("Um dos testes não passou. Cada método recebe `serie[:corte]` e é medido em `serie[corte:corte + h]`.", "One of the tests failed. Each method receives `series[:cut]` and is measured on `series[cut:cut + h]`."), True),
  dec(L("A cortina de 2017 a 2019", "The 2017 to 2019 curtain"), "modelo", cortina(L("Dois palpites simples, seis meses por vez, antes da crise. **Repetir o ano passado** ou **repetir e somar o crescimento**?", "Two simple guesses, six months at a time, before the crisis. **Repeat last year** or **repeat and add the growth**?"), "voos", 6, [("sazonal", L("Repetir o ano passado", "Repeat last year")), ("sazderiva", L("Repetir e somar o crescimento", "Repeat and add the growth"))], 0, V, PV, cortes=6, pula=83, hist=36, porque=L("O crescimento já tinha parado, e somar o do ano anterior só atrapalhou.", "Growth had already stopped, and adding the previous year's only got in the way.")), 10,
    L("Erro médio de 0,27 milhão contra 0,31. Com o crescimento parado, somá-lo atrapalha.", "Average error of 0.27 million against 0.31. With growth stalled, adding it gets in the way."), L("Somando as seis datas, repetir o ano passado errou menos: 0,27 milhão contra 0,31.", "Over the six dates, repeating last year was off by less: 0.27 million against 0.31.")),
  dec(L("Vencer a referência", "Beating the baseline"), "modelo", bancada(L("Ajuste um Holt-Winters que vença a referência por **20% ou mais**, nas mesmas seis datas antes da crise", "Tune a Holt-Winters that beats the baseline by **20% or more**, on the same six dates before the crisis"), "prever",
    [param("alfa", L("Alfa: pressa do nível", "Alpha: how fast the level reacts"), [op(.05, "0,05", "0.05"), op(.2, "0,2", "0.2"), op(.7, "0,7", "0.7")], ini=.7, curto=L("Alfa", "Alpha")), param("gama", L("Gama: pressa da estação", "Gamma: how fast the season reacts"), [op(.05, "0,05", "0.05"), op(.3, "0,3", "0.3")], curto=L("Gama", "Gamma")), param("vezes", L("A estação", "The season"), [op(False, "soma", "adds"), op(True, "multiplica", "multiplies")], curto=L("Estação", "Season"))], ["mae", "maeref", "ganho"],
    [{"alfa": .2, "gama": .3, "vezes": True}], V, PV, metas=[meta(L("Ganho de 20% ou mais sobre a referência", "A gain of 20% or more over the baseline"), "ganho", ">=", .2)], graf="linha", fixos={"serie": "voos", "metodo": "hw", "beta": 0, "h": 6, "cortes": 6, "pula": 83}), 15,
    L("Nível paciente, estação que se atualiza. Em seis datas, e não em uma só.", "A patient level, a season that updates. Over six dates, not just one."), L("A última rodada não chegou a 20%. Um nível calmo e uma estação mais viva resolvem.", "The last run didn't reach 20%. A calm level and a livelier season do it.")),
  dec(L("O leque", "The fan"), "decisao", python(L("Monte a faixa a partir dos erros em datas não vistas: a margem é o erro na posição `⌈(n + 1) × nível⌉`. O limite de baixo nunca fica abaixo de **zero**", "Build the range from errors on unseen dates: the margin is the error at position `⌈(n + 1) × level⌉`. The lower limit never goes below **zero**"), "faixa.py", """
import math

def faixa(previsto, erros, nivel):
    «# devolva (baixo, alto)|# return (low, high)»
    return previsto, previsto
""", [caso(L("Nove erros, nível 80%", "Nine errors, 80% level"), "def test_nivel():\n    assert faixa(100, [1, -2, 3, -4, 5, -6, 7, -8, 9], 0.8) == (92, 108)"),
      caso(L("Passageiro negativo não existe", "Negative passengers don't exist"), "def test_zero():\n    assert faixa(3, [1, -2, 3, -4, 5, -6, 7, -8, 9], 0.8) == (0, 11)")], """
import math

def faixa(previsto, erros, nivel):
    tamanhos = sorted(abs(e) for e in erros)
    posicao = math.ceil((len(tamanhos) + 1) * nivel)
    margem = tamanhos[posicao - 1] if posicao <= len(tamanhos) else math.inf
    return max(0, previsto - margem), previsto + margem
""", V, PV), 10, L("Uma faixa com promessa que dá para conferir todo mês.", "A range with a promise you can check every month."), L("Um dos testes não passou. Confira a posição do erro na lista ordenada e o limite em zero.", "One of the tests failed. Check the error's position in the sorted list and the limit at zero.")),
  esc(L("Abril de 2020", "April 2020"), "serie", L("É maio de 2020. Sua previsão para abril era 7,3 milhões. Vieram 0,4. O aeroporto pergunta pelos próximos meses. O que você faz?", "It's May 2020. Your forecast for April was 7.3 million. It came to 0.4. The airport asks about the coming months. What do you do?"),
    [(L("Mantenho o modelo: um mês ruim é um susto, e a média volta", "Keep the model: one bad month is a scare, and the average returns"), 0, L("Uma queda de 95% não é susto. O mundo mudou de regime.", "A 95% fall isn't a scare. The world has changed regime.")),
     (L("Retreino hoje com abril dentro e publico o número novo", "Retrain today with April included and publish the new number"), 0, L("Com um mês do mundo novo, o modelo não aprende nada, e em 2021 vai repetir abril de 2020.", "With one month of the new world, the model learns nothing, and in 2021 it will repeat April 2020.")),
     (L("Suspendo, aviso, marco o período e uso cenários", "Suspend it, say so, mark the period, use scenarios"), 10, L("Honesto e útil. Os cenários ajudam a decidir até haver passado novo para aprender.", "Honest and useful. Scenarios help people decide until there's a new past to learn from."))], True,
    contexto=[grafico("voos", L("Passageiros por mês até abril de 2020", "Passengers per month up to April 2020"), ate=124, ultimos=60)]),
  esc(L("A regra de revisão", "The review rule"), "decisao", L("A aviação voltou, e a página do almanaque vai ao ar. Qual regra você cola nela?", "Flying is back, and the almanac page goes live. Which rule do you stick on it?"),
    [(L("“Revisamos quando a previsão parecer estranha”", "“We review it when the forecast looks odd”"), 0, L("Estranha para quem? Regra sem número vira discussão depois do problema.", "Odd to whom? A rule with no number becomes an argument after the trouble.")),
     (L("“Retreinamos toda noite, para nunca ficar velha”", "“We retrain every night, so it never gets old”"), 3, L("O dado é mensal: retreinar toda noite não muda nada, e ninguém está olhando o erro.", "The data is monthly: nightly retraining changes nothing, and nobody is watching the error.")),
     (L("“Dois meses seguidos fora da faixa: Ana suspende e refaz”", "“Two months in a row out of range: Ana rebuilds”"), 10, L("Tem número, prazo, dono e ação, escritos antes.", "It has a number, a deadline, an owner and an action, written beforehand."))]),
 ],
}

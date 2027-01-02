"""Projeto final do Groundhog.cast: "O almanaque de Seis Semanas". Treze passos, 100 pontos, sem dica."""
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

METODOS = [op("ref", "Repetir o ano passado", "Repeat last year"), op("hw", "Holt-Winters amortecido", "Damped Holt-Winters"), op("sarima", "SARIMA (0,1,1)(0,1,1)₁₂"), op("media", "Média dos três", "Average of the three")]

PROJETO = {
 "id": "projeto-final", "minimo": 75,
 "titulo": L("O almanaque de Seis Semanas", "The Six Weeks almanac"),
 "cenario": L("Hoje quem escreve a página do almanaque é você. A série é de verdade: os passageiros dos voos domésticos do Brasil, mês a mês, publicados pela ANAC. Da limpeza até a regra de revisão. E no meio do caminho tem um abril de 2020.",
   "Today you write the almanac's page. The series is real: passengers on Brazil's domestic flights, month by month, published by ANAC, the aviation agency. From cleaning to the review rule. And halfway through there's an April 2020."),
 "como": L("São treze passos, sem dica. Vale 100 pontos e passa com **75**. O que você registrou fica salvo: dá para parar e voltar.\n- Quatro passos são **essenciais**: arrumar a série, achar o vazamento, comparar de forma justa e a mudança brusca. Neles, só o acerto completo vale.\n- Dá para refazer quantas vezes quiser. Vale a melhor nota.\n- No fim, a cortina se abre uma última vez: os seis meses que ninguém usou, contra o método que você escolheu. E você leva a página do almanaque.",
   "There are thirteen steps, with no hints. It's worth 100 points and the pass mark is **75**. Whatever you record is saved, so you can stop and come back.\n- Four steps are **essential**: tidying the series, finding the leak, comparing fairly and the sudden change. On those, only a fully right answer counts.\n- You can redo it as often as you like. Your best score counts.\n- At the end, the curtain opens one last time: the six months nobody used, against the method you chose. And you take the almanac page with you."),
 "decisoes": [
  esc(L("Ler a série", "Reading the series"), "serie", L("Antes de qualquer conta, o que o gráfico de 2010 a 2019 mostra?", "Before any sums, what does the 2010 to 2019 chart show?"),
    [(L("Um crescimento constante, que segue no mesmo ritmo até o fim de 2019", "Steady growth that keeps the same pace right to the end of 2019"), 0, L("Em 2016 o total do ano caiu 8%: de 96,1 para 88,6 milhões. Em 2019 ainda não tinha voltado ao de 2015.", "In 2016 the yearly total fell 8%: from 96.1 to 88.6 million. By 2019 it still hadn't returned to the 2015 level.")),
     (L("Uma estação de 12 meses e uma subida que para em 2015 e cai em 2016", "A 12-month season and a rise that stops in 2015 and falls in 2016"), 5, L("Picos em janeiro e julho, todo ano, sobre uma linha que mudou de rumo: 96,1 milhões em 2015 e 88,6 em 2016.", "Peaks in January and July every year, over a line that changed course: 96.1 million in 2015 and 88.6 in 2016.")),
     (L("Um passeio sem padrão, em que só o último mês ajuda a prever o seguinte", "A walk with no pattern, where only the last month helps forecast the next"), 0, L("Janeiro é alto todo ano. Isso é padrão.", "January is high every year. That's a pattern."))],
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
     (L("Repetir o último mês conhecido seis vezes", "Repeat the last known month six times"), 2, L("Serve para série sem estação. Aqui levaria janeiro até junho.", "Fine for a series with no season. Here it would carry January all the way to June.")),
     (L("Repetir o mesmo mês do ano anterior", "Repeat the same month of the previous year"), 5, L("Com estação de 12 meses, é o adversário honesto.", "With a 12-month season, it's the honest opponent."))]),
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
""", V, PV), 10, L("Mesmas datas, mesmo horizonte, só passado. Agora a comparação quer dizer alguma coisa.", "Same dates, same horizon, past only. Now the comparison means something."), L("Um dos testes não passou. Cada método recebe `serie[:corte]` e é medido em `serie[corte:corte + h]`.", "One of the tests failed. Each method receives `serie[:cut]` and is measured on `serie[cut:cut + h]`."), True),
  dec(L("A cortina de 2017 a 2019", "The 2017 to 2019 curtain"), "validacao", cortina(L("Dois palpites simples, seis meses por vez, antes da crise. **Repetir o ano passado** ou **repetir e somar o crescimento**?", "Two simple guesses, six months at a time, before the crisis. **Repeat last year** or **repeat and add the growth**?"), "voos", 6, [("sazonal", L("Repetir o ano passado", "Repeat last year")), ("sazderiva", L("Repetir e somar o crescimento", "Repeat and add the growth"))], 0, V, PV, cortes=6, pula=83, hist=36, porque=L("O crescimento venceu em quatro datas, mas perdeu feio em 2017, quando carregou a queda de 2016 para a frente.", "Growth won on four dates, but lost badly in 2017, when it carried the 2016 fall forward.")), 5,
    L("Somar o crescimento ganhou em quatro das seis datas e mesmo assim perdeu na média: 0,31 milhão contra 0,27. Em 2017, ele carregou para a frente a queda de 2016. Contar vitórias não basta, olhe também o tamanho das derrotas.", "Adding the growth won on four of the six dates and still lost on average: 0.31 million against 0.27. In 2017 it carried the 2016 fall forward. Counting wins isn't enough; look at the size of the losses too."), L("Ele ganhou em mais datas, mas errou mais na média: 0,31 milhão contra 0,27. Em 2017, somou a queda de 2016 a um ano que já se recuperava.", "It won on more dates but was off by more on average: 0.31 million against 0.27. In 2017, it added the 2016 fall to a year that was already recovering.")),
  dec(L("A corrida das famílias", "The race of the families"), "modelo", bancada(L("Agora famílias diferentes, em **24 datas de corte** de 2017 a 2019, seis meses à frente. Ache um candidato que erre pelo menos **25% menos** que a referência", "Now different families, over **24 cut dates** from 2017 to 2019, six months ahead. Find a candidate that is off by at least **25% less** than the baseline"), "tabela",
    [param("metodo", L("Método", "Method"), METODOS)], ["mae", "maeref", "ganho", "ganhou"],
    [{"metodo": "hw"}, {"metodo": "sarima"}], V, PV, metas=[meta(L("Ganho de 25% ou mais sobre a referência", "A gain of 25% or more over the baseline"), "ganho", ">=", .25)], graf="barras:mae", fixos={"tab": "voospre", "serie": "voos"}), 10,
    L("O SARIMA errou 0,18 milhão, 31% a menos, e a média dos três ficou logo atrás, com 27%. Os dois têm vantagem de verdade: venceram em 19 e em 20 das 24 datas.", "SARIMA was off by 0.18 million, 31% less, and the average of the three came right behind, at 27%. Both have a real edge: they won on 19 and 20 of the 24 dates."), L("A última rodada não chegou a 25%. O Holt-Winters ficou em 16%. O SARIMA e a média dos três passam.", "The last run didn't reach 25%. Holt-Winters stopped at 16%. SARIMA and the average of the three get there.")),
  esc(L("O que sobrou no resíduo", "What's left in the residual"), "modelo", L("Antes de confiar, você abre o diagnóstico dos candidatos. O que esta tabela deixa dizer?", "Before trusting them, you open the candidates' diagnostics. What does this table let you say?"),
    [(L("O p de 0,80 prova que o SARIMA é o modelo certo para esta série", "The p of 0.80 proves SARIMA is the right model for this series"), 0, L("p alto não prova nada. Ele só diz que o teste não achou padrão no que sobrou.", "A high p proves nothing. It only says the test found no pattern in what was left.")),
     (L("A referência prevê baixo quase sempre, e o resíduo dos dois não tem padrão visível", "The baseline almost always forecasts low, and neither residual shows a visible pattern"), 5, L("Viés de −0,20 num erro de 0,26: quase todo o erro da referência é para o mesmo lado. E p acima de 0,05 quer dizer que o teste não achou pegada esquecida.", "A bias of −0.20 within an error of 0.26: almost all of the baseline's error is on the same side. And a p above 0.05 means the test found no forgotten footprint.")),
     (L("O Holt-Winters tem viés negativo e por isso precisa ser descartado agora", "Holt-Winters has a negative bias and so must be thrown out right now"), 0, L("−0,06 milhão num mês de 8 é pouco. Viés se acompanha; aqui ele não decide.", "−0.06 million in a month of 8 is small. Bias is something to watch; here it doesn't decide.")),],
    contexto=[tabela([L("Método", "Method"), L("Erro médio (milhões)", "Average error (million)"), L("Viés (previsto menos real)", "Bias (forecast minus actual)"), L("Ljung-Box, p", "Ljung-Box, p")],
      [[L("Repetir o ano passado", "Repeat last year"), L("0,26", "0.26"), L("−0,20", "−0.20"), ""], ["Holt-Winters", L("0,22", "0.22"), L("−0,06", "−0.06"), L("0,78", "0.78")], ["SARIMA (0,1,1)(0,1,1)₁₂", L("0,18", "0.18"), L("−0,02", "−0.02"), L("0,80", "0.80")]], L("Erro e viés em 24 datas de corte; Ljung-Box com 24 atrasos, no resíduo de um passo", "Error and bias over 24 cut dates; Ljung-Box with 24 lags, on the one-step residual"))]),
  dec(L("O leque conferido", "The checked fan"), "modelo", bancada(L("O aeroporto quer uma faixa que acerte **oito em cada dez vezes**, a seis meses. Ache uma que cumpra a promessa sem ficar larga demais. A conferência usa 54 datas que a faixa não viu", "The airport wants a range that's right **eight times out of ten**, six months ahead. Find one that keeps the promise without getting too wide. The check uses 54 dates the range never saw"), "faixa",
    [param("jeito", L("De onde vem a margem", "Where the margin comes from"), [op("dentro", "Erro de um passo, dentro do treino", "One-step error, inside training"), op("teste", "Erros a seis meses, em datas não vistas", "Six-month errors, on unseen dates")], curto=L("Margem", "Margin")), param("nivel", L("Chance prometida", "Promised chance"), [op(.5, "50%"), op(.8, "80%"), op(.95, "95%")], curto=L("Promessa", "Promise"))], ["cobertura", "largura"],
    [{"jeito": "dentro", "nivel": .8}, {"jeito": "teste", "nivel": .8}], V, PV, metas=[meta(L("A faixa acerta de 78% para cima", "The range is right 78% of the time or more"), "cobertura", ">=", .78), meta(L("Largura de até 1 milhão", "A width of up to 1 million"), "largura", "<=", 1)], graf="linha", fixos={"serie": "voos", "h": 6, "pula": 83, "alvos": 54, "passo": 1, "calibra": 12, "metodo": "hw", "alfa": .2, "beta": 0, "gama": .3, "vezes": True}), 10,
    L("Com os erros a seis meses, a faixa de 80% acertou 80% das vezes. A que usava o erro de um passo prometia os mesmos 80% e entregou 74%.", "Using six-month errors, the 80% range was right 80% of the time. The one built on one-step errors promised the same 80% and delivered 74%."), L("A faixa precisa dos erros medidos no **mesmo horizonte**, seis meses, em datas que o método não viu, e da promessa de 80%. A de 95% acerta mais porque é larga demais.", "The range needs errors measured at the **same horizon**, six months, on dates the method never saw, and the 80% promise. The 95% one is right more often because it's too wide.")),
  dec(L("O tamanho da equipe", "The size of the crew"), "decisao", bancada(L("Cada passageiro **sem equipe** custa R$ 4 em atraso e hora extra. Cada passageiro de **folga**, R$ 1. Que parte dos casos a equipe deve cobrir para o custo ser o menor?", "Each passenger **without crew** costs R$4 in delays and overtime. Each passenger of **slack**, R$1. What share of cases should the crew cover for the lowest cost?"), "equipe",
    [param("nivel", L("Equipe suficiente em", "Enough crew on"), [op(.2, "20% dos casos", "20% of cases"), op(.5, "50% dos casos", "50% of cases"), op(.8, "80% dos casos", "80% of cases"), op(.95, "95% dos casos", "95% of cases")], curto=L("Cobre", "Covers"))], ["customes", "faltam", "sobram"],
    [{"nivel": .5}, {"nivel": .8}], V, PV, metas=[meta(L("Custo de até R$ 0,45 milhão por mês", "A cost of up to R$0.45 million a month"), "customes", "<=", .45)], graf="barras:customes", fixos={"serie": "voos", "h": 6, "pula": 83, "alvos": 54, "calibra": 24, "metodo": "hw", "alfa": .2, "beta": 0, "gama": .3, "vezes": True, "cf": 4, "cs": 1}), 10,
    L("4 ÷ (4 + 1) = 80%. A conta do custo bateu com a medida: R$ 0,44 milhão por mês, contra 0,76 de quem cobre só metade dos casos.", "4 ÷ (4 + 1) = 80%. The cost formula matched the measurement: R$0.44 million a month, against 0.76 for covering only half the cases."), L("O nível sai do custo: 4 ÷ (4 + 1) = **80%**. Cobrir menos deixa passageiro sem equipe; cobrir 95% paga folga demais.", "The level comes from the costs: 4 ÷ (4 + 1) = **80%**. Covering less leaves passengers without crew; covering 95% pays for too much slack.")),
  esc(L("Abril de 2020", "April 2020"), "serie", L("É maio de 2020. Sua previsão para abril era 7,3 milhões. Vieram 0,4. O aeroporto pergunta pelos próximos meses. O que você faz?", "It's May 2020. Your forecast for April was 7.3 million. It came to 0.4. The airport asks about the coming months. What do you do?"),
    [(L("Mantenho o modelo: um mês ruim é um susto, e a média volta", "Keep the model: one bad month is a scare, and the average returns"), 0, L("Pode até voltar, mas ninguém sabe quando. Uma queda de 95% pede que você pare e avise, e não que finja que não viu.", "It may return, but nobody knows when. A 95% fall calls for stopping and saying so, not for pretending you didn't see it.")),
     (L("Retreino hoje com abril dentro e publico o número novo", "Retrain today with April included and publish the new number"), 0, L("Com um mês do mundo novo, o modelo não aprende nada, e em 2021 vai repetir abril de 2020.", "With one month of the new world, the model learns nothing, and in 2021 it will repeat April 2020.")),
     (L("Suspendo, aviso, marco o período e uso cenários", "Suspend it, say so, mark the period, use scenarios"), 10, L("Em maio de 2020 ainda não dá para saber se é um evento que passa ou uma mudança de regime. Cenários ajudam a decidir enquanto isso, e dizem isso com clareza.", "In May 2020 you can't yet tell whether it's a passing event or a change of regime. Scenarios help people decide meanwhile, and say so clearly."))], True,
    contexto=[grafico("voos", L("Passageiros por mês até abril de 2020", "Passengers per month up to April 2020"), ate=124, ultimos=60)]),
  dec(L("Correr de novo", "Run the race again"), "decisao", bancada(L("A aviação voltou. Refaça a corrida em **24 datas recentes**, com a pandemia **crua** e depois **marcada**. Termine no método que você vai assinar: pelo menos **42%** melhor que a referência", "Flying is back. Run the race again over **24 recent dates**, with the pandemic **raw** and then **marked**. Finish on the method you'll sign: at least **42%** better than the baseline"), "tabela",
    [param("metodo", L("Método", "Method"), METODOS), param("crise", L("Março de 2020 a dezembro de 2021", "March 2020 to December 2021"), [op("crua", "Crua: entra como veio", "Raw: goes in as it came"), op("marcada", "Marcada: fica de fora", "Marked: left out")], curto=L("Pandemia", "Pandemic"))], ["mae", "maeref", "ganho", "ganhou"],
    [{"metodo": "sarima", "crise": "crua"}, {"metodo": "sarima", "crise": "marcada"}], V, PV, metas=[meta(L("Ganho de 42% ou mais sobre a referência", "A gain of 42% or more over the baseline"), "ganho", ">=", .42)], graf="barras:mae", fixos={"tab": "voosrec", "serie": "voos"}), 5,
    L("Com a pandemia crua, o campeão de 2019 perde até para o palpite simples: o SARIMA fica 3% pior. Com o período marcado, o mesmo SARIMA erra **56% menos**, e a média dos três, 45% menos. O método não mudou, mudou o que ele aprendeu. (O Holt-Winters não aceita vazio: nele, cada mês marcado recebe o do ano anterior.)", "With the pandemic raw, the 2019 champion loses even to the simple guess: SARIMA comes out 3% worse. With the period marked, the same SARIMA is off by **56% less**, and the average of the three by 45% less. The method didn't change; what it learned did. (Holt-Winters can't take gaps: each marked month gets the one from the year before.)"),
    L("A última rodada não chegou a 42%. Com a pandemia crua ninguém chega: o SARIMA perde da referência por 3%. Com o período marcado, o Holt-Winters fica em 40%, a média dos três vai a 45% e o SARIMA, a **56%**.", "The last run didn't reach 42%. With the pandemic raw, nobody does: SARIMA loses to the baseline by 3%. With the period marked, Holt-Winters stays at 40%, the average of the three goes to 45% and SARIMA to **56%**.")),
  esc(L("A regra de revisão", "The review rule"), "decisao", L("A página do almanaque vai ao ar. Qual regra você cola nela?", "The almanac page goes live. Which rule do you stick on it?"),
    [(L("“Revisamos quando a previsão parecer estranha”", "“We review it when the forecast looks odd”"), 0, L("Estranha para quem? Regra sem número vira discussão depois do problema.", "Odd to whom? A rule with no number becomes an argument after the trouble.")),
     (L("“Retreinamos toda noite, para nunca ficar velha”", "“We retrain every night, so it never gets old”"), 1, L("O dado é mensal: retreinar toda noite não muda nada, e ninguém está olhando o erro.", "The data is monthly: nightly retraining changes nothing, and nobody is watching the error.")),
     (L("“Dois meses seguidos fora da faixa: Ana suspende e refaz”", "“Two months in a row out of range: Ana suspends it and rebuilds”"), 5, L("Tem número, prazo, dono e ação, escritos antes.", "It has a number, a deadline, an owner and an action, written beforehand."))]),
 ],
}

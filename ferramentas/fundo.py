"""Para ir mais fundo: o que vem depois da regra, em 14 missões, e uma segunda pergunta de revisão sobre cada assunto.
Cada entrada: (título, texto, código ou None, pergunta de revisão)."""
from conteudo import *

FUNDO = {}
def fundo(id, titulo, texto, pergunta, src=None, arquivo="exemplo.py"):
    FUNDO[id] = {"titulo": titulo, "texto": texto, **({"codigo": codigo(arquivo, src)} if src else {})}, pergunta

fundo("m01b", L("O zero que mente: prateleira vazia", "The zero that lies: an empty shelf"),
    L("Às quatro da tarde o pão acabou. O caderno diz 120, mas a **procura** foi maior: ninguém anota quem foi embora. E num dia sem pão nenhum, o caderno diz zero. Chama-se **ruptura de estoque**, e a venda registrada vira só um piso da procura.\nQuem treina com esses números aprende a pedir pouco, falta de novo, e o erro se alimenta sozinho. O que fazer:\n- guarde, além da venda, **se faltou** e a que horas;\n- trate o dia de ruptura como **vazio**, e não como zero;\n- se acabou no meio do dia, estime o resto pelo ritmo das horas de um dia parecido.",
      "At four in the afternoon the bread ran out. The notebook says 120, but **demand** was higher: nobody writes down who walked away. And on a day with no bread at all, the notebook says zero. It's called a **stockout**, and the recorded sale is only a floor for demand.\nWhoever trains on those numbers learns to order too little, runs out again, and the mistake feeds itself. What to do:\n- along with the sale, record **whether it ran out** and at what time;\n- treat a stockout day as **empty**, not as zero;\n- if it ran out mid-day, estimate the rest from the hourly pace of a similar day."),
    escolha(L("Uma loja vendeu 0 guarda-chuvas na terça. O registro mostra que o estoque estava zerado. Como esse dia entra na série da **procura**?", "A shop sold 0 umbrellas on Tuesday. The log shows there was no stock. How does that day enter the **demand** series?"),
        [(L("Como vazio, com a marca de que faltou", "As empty, marked as a stockout"), True, L("Ninguém sabe quantos teriam saído.", "Nobody knows how many would have sold.")), (L("Como zero, porque nada foi vendido", "As zero, because nothing was sold"), False, L("Zero de venda não é zero de procura.", "Zero sales isn't zero demand.")), (L("Fora da série: o dia deve sumir", "Out of the series: the day should vanish"), False, L("A data precisa continuar lá, para a semana não entortar.", "The date has to stay, or the week gets bent."))],
        L("Sem estoque, a venda não mede a procura.", "With no stock, sales don't measure demand."), [L("Alguém poderia ter comprado?", "Could anyone have bought one?"), L("Não. Então o zero não diz nada da procura.", "No. So the zero says nothing about demand.")]))

fundo("m02c", L("Duas estações ao mesmo tempo", "Two seasons at once"),
    L("Energia por **hora** tem um ciclo de 24 e outro de 168 (a semana). Uma STL comum só aceita um. A **MSTL** repete a STL para cada período, do menor para o maior, e devolve uma camada para cada ciclo.\nRegra para não se perder: liste os ciclos antes de rodar, e confirme que há pelo menos **duas voltas** do maior. Com um mês de dados por hora dá para ver a semana; o ano, não.",
      "**Hourly** energy has a cycle of 24 and another of 168 (the week). Plain STL takes only one. **MSTL** repeats STL for each period, from shortest to longest, and returns one layer per cycle.\nA rule to keep your bearings: list the cycles before running, and make sure there are at least **two turns** of the longest. A month of hourly data shows the week; not the year."),
    escolha(L("Você tem **10 dias** de consumo de água por hora. Quais estações dá para separar com alguma segurança?", "You have **10 days** of hourly water use. Which seasons can you separate with some confidence?"),
        [(L("A do dia e a da semana", "The day and the week"), False, L("A semana só deu uma volta e pouco.", "The week has only turned once and a bit.")), (L("Só a do dia (24 horas)", "Only the day (24 hours)"), True, L("Dez voltas do dia, e pouco mais de uma da semana.", "Ten turns of the day, and barely more than one of the week.")), (L("Nenhuma: por hora não há estação", "None: hourly data has no season"), False, L("Consumo de água tem um desenho forte ao longo do dia.", "Water use has a strong shape through the day."))],
        L("Peça duas voltas ou mais de cada ciclo.", "Ask for two or more turns of each cycle."), [L("Quantas semanas cabem em 10 dias?", "How many weeks fit in 10 days?"), L("Uma e pouco. Para conhecer um ciclo é preciso vê-lo repetir.", "One and a bit. To know a cycle you must see it repeat.")]),
    """
from statsmodels.tsa.seasonal import MSTL

ajuste = MSTL(serie, periods=(24, 24 * 7)).fit()
ajuste.seasonal  «# uma coluna por ciclo|# one column per cycle»
""", "duas_estacoes.py")

fundo("m03b", L("Treinar com tudo ou só com o recente?", "Train on everything, or only on the recent?"),
    L("A cada passo da cortina o passado cresce. Há dois jeitos de usá-lo:\n- **janela que cresce:** treina com tudo desde o começo. Boa quando o mundo é o mesmo, e quanto mais dado, melhor;\n- **janela fixa:** treina só com os últimos *k* períodos. Esquece de propósito, e ganha quando o passado antigo já não vale.\nO tamanho *k* é mais um botão. Escolha-o em datas **anteriores** às que vão julgar o modelo, senão você estará escolhendo com a resposta na mão.",
      "At each step of the curtain, the past grows. There are two ways to use it:\n- **expanding window:** train on everything since the start. Good when the world is the same, and the more data the better;\n- **fixed window:** train only on the last *k* periods. It forgets on purpose, and wins when the old past no longer holds.\nThe size *k* is one more knob. Choose it on dates **before** the ones that will judge the model, or you'll be choosing with the answer in hand."),
    escolha(L("Um aplicativo mudou de público há um ano, e tem oito anos de dados. Qual comparação faz sentido?", "An app's audience changed a year ago, and it has eight years of data. Which comparison makes sense?"),
        [(L("Só a janela que cresce: dado nunca é demais", "Only the expanding window: you can't have too much data"), False, L("Sete desses anos são de outro público.", "Seven of those years belong to another audience.")), (L("Só a janela fixa, sem testar", "Only the fixed window, untested"), False, L("É um bom palpite, mas palpite se testa.", "It's a good hunch, but hunches get tested.")), (L("As duas janelas, nas mesmas datas", "Both windows, on the same dates"), True, L("O teste diz se o passado antigo ajuda ou atrapalha.", "The test tells whether the old past helps or hurts."))],
        L("Janela é botão, e botão se escolhe com origem móvel.", "The window is a knob, and knobs are chosen with a rolling origin."), [L("Você sabe de antemão qual vence?", "Do you know beforehand which wins?"), L("Não. Então compare.", "No. So compare.")]),
    """
from sklearn.model_selection import TimeSeriesSplit

«# sem max_train_size a janela cresce; com ele, fica fixa em 104|# without max_train_size the window expands; with it, it stays fixed at 104»
cortes = TimeSeriesSplit(n_splits=6, test_size=4, max_train_size=104)
for treino, teste in cortes.split(serie):
    print(treino[0], treino[-1], teste)
""", "janelas.py")

fundo("m04b", L("Cada régua premia uma previsão diferente", "Each ruler rewards a different forecast"),
    L("Quem tenta diminuir o **MAE** acaba prevendo a **mediana**. Quem tenta diminuir o **RMSE** acaba prevendo a **média**. Parece detalhe, até chegar uma série com muitos zeros: a mediana do colírio raro é 0, e por isso o MAE adora prever zero.\nPara o todo de uma loja existe o **WAPE**: a soma dos erros dividida pela soma das vendas. Ele fala em porcentagem, não quebra num zero isolado e pesa mais quem vende mais. Isso é bom para o caixa e ruim para o item pequeno, que some na conta.",
      "Whoever tries to lower **MAE** ends up forecasting the **median**. Whoever tries to lower **RMSE** ends up forecasting the **mean**. It seems a detail until you meet a series full of zeros: the rare eye drop's median is 0, and that's why MAE loves forecasting zero.\nFor a whole shop there's **WAPE**: the sum of the errors divided by the sum of sales. It speaks in percentages, doesn't snap at a lone zero and weighs big sellers more. That's good for the till and bad for the small item, which vanishes in the sum."),
    escolha(L("Um produto vendeu 0, 0, 0, 0 e 10 em cinco semanas. Que previsão constante tem o menor **MAE** nesses dados?", "A product sold 0, 0, 0, 0 and 10 over five weeks. Which constant forecast has the lowest **MAE** on this data?"),
        [(L("2, que é a média", "2, which is the mean"), False, L("Dá MAE 3,2: erra 2 em quatro semanas e 8 na outra.", "That gives an MAE of 3.2: off by 2 in four weeks and by 8 in the other.")), (L("0, que é a mediana", "0, which is the median"), True, L("Dá MAE 2. Menor, e inútil para quem precisa do remédio.", "That gives an MAE of 2. Lower, and useless to whoever needs the medicine.")), (L("5, o meio do caminho", "5, the halfway point"), False, L("Dá MAE 5: erra 5 todas as semanas.", "That gives an MAE of 5: off by 5 every week."))],
        L("MAE puxa para a mediana; RMSE, para a média.", "MAE pulls towards the median; RMSE, towards the mean."), [L("Some os erros de cada previsão e divida por cinco.", "Add up each forecast's errors and divide by five."), L("Com 0, só uma semana erra, e por 10.", "With 0, only one week is off, by 10.")]),
    """
import numpy as np

real, previsto = np.array([0, 40, 900]), np.array([1, 50, 870])
wape = np.sum(np.abs(previsto - real)) / np.sum(real)
print(round(100 * wape, 1))  «# 4.4 (em %)|# 4.4 (in %)»
""", "wape.py")

fundo("m04c", L("Prazo de entrega e estoque de segurança", "Lead time and safety stock"),
    L("Se o fornecedor leva **L** dias, a conta deixa de ser a de amanhã: o pedido de hoje precisa cobrir **L dias** de procura, mais uma folga para o erro acumulado.\n- procura no prazo = previsão por dia × L;\n- estoque de segurança = z × σ × √L, com σ igual ao erro típico de **um** dia e z vindo do nível (1,28 para 90%; 1,65 para 95%);\n- **ponto de pedido** = as duas coisas somadas.\nExemplo: 100 por dia, L = 4, σ = 20, nível de 90%. São 400 + 1,28 × 20 × 2 ≈ **451**. A raiz supõe erros de dias diferentes sem ligação. Se eles andam juntos, a folga é maior: o jeito honesto é medir o erro da **soma dos L dias** na origem móvel.",
      "If the supplier takes **L** days, it's no longer tomorrow's sum: today's order must cover **L days** of demand, plus a margin for the accumulated error.\n- demand over the lead time = daily forecast × L;\n- safety stock = z × σ × √L, where σ is the typical error of **one** day and z comes from the level (1.28 for 90%; 1.65 for 95%);\n- **reorder point** = the two added together.\nExample: 100 a day, L = 4, σ = 20, a 90% level. That's 400 + 1.28 × 20 × 2 ≈ **451**. The root assumes errors on different days are unrelated. If they move together, the margin is larger: the honest way is to measure the error of the **L-day total** with a rolling origin."),
    escolha(L("O prazo do fornecedor subiu de 4 para **16 dias**. Com erros sem ligação entre os dias, o estoque de segurança…", "The supplier's lead time rose from 4 to **16 days**. With unrelated errors across days, safety stock…"),
        [(L("quadruplica", "quadruples"), False, L("Quem quadruplica é a procura no prazo.", "It's the demand over the lead time that quadruples.")), (L("fica igual", "stays the same"), False, L("Mais dias, mais erro acumulado.", "More days, more accumulated error.")), (L("dobra", "doubles"), True, L("√16 ÷ √4 = 2.", "√16 ÷ √4 = 2."))],
        L("A folga cresce com a raiz do prazo.", "The margin grows with the root of the lead time."), [L("A conta usa √L.", "The sum uses √L."), "√16 = 4, √4 = 2."]),
    """
from math import sqrt

previsao, prazo, sigma, z = 100, 4, 20, 1.28
pedido = previsao * prazo + z * sigma * sqrt(prazo)
print(round(pedido))  # 451
""".replace("prazo", "espera").replace("sigma", "desvio"), "ponto_de_pedido.py")

fundo("m06a", L("Dois testes com a pergunta trocada", "Two tests with the question reversed"),
    L("Para não decidir só no olho, há dois testes de estacionariedade, e eles partem de hipóteses **opostas**:\n- **ADF:** supõe que a série **vaga** como o esquilo. p baixo derruba isso: ela volta para a média;\n- **KPSS:** supõe que a série é **estacionária**. p baixo derruba isso: falta diferença.\nNo esquilo, o ADF dá p = 0,67 e o KPSS, menos de 0,01. Os dois concordam: ele vaga. Na **mudança** do esquilo, tudo se inverte.\nE no rio Nilo os dois dão p baixo: a série não vaga, mas também não é estável. É o degrau de 1899, que você vai conhecer no mundo 11. Quando os testes brigam, olhe o gráfico.",
      "So you don't decide by eye alone, there are two stationarity tests, and they start from **opposite** assumptions:\n- **ADF:** assumes the series **wanders** like the squirrel. A low p knocks that down: it returns to its mean;\n- **KPSS:** assumes the series is **stationary**. A low p knocks that down: it needs differencing.\nFor the squirrel, ADF gives p = 0.67 and KPSS under 0.01. They agree: it wanders. For the squirrel's **change**, everything flips.\nAnd for the river Nile both give a low p: the series doesn't wander, but it isn't stable either. It's the 1899 step, which you'll meet in world 11. When the tests disagree, look at the chart."),
    escolha(L("Numa série de preços, o ADF deu p = 0,60 e o KPSS deu p = 0,01. O que fazer?", "On a price series, ADF gave p = 0.60 and KPSS gave p = 0.01. What do you do?"),
        [(L("Tirar a diferença e testar de novo", "Take the difference and test again"), True, L("Os dois apontam uma série que vaga.", "Both point to a wandering series.")), (L("Nada: p de 0,60 é aprovação", "Nothing: a p of 0.60 is a pass"), False, L("No ADF, p alto quer dizer que a hipótese de vagar ficou de pé.", "In ADF, a high p means the wandering hypothesis still stands.")), (L("Jogar fora um dos testes", "Throw one of the tests away"), False, L("Eles concordam: só fazem a pergunta ao contrário.", "They agree: they just ask the question the other way round."))],
        L("ADF alto e KPSS baixo: falta diferença.", "High ADF and low KPSS: it needs differencing."), [L("O que cada teste supõe antes de olhar?", "What does each test assume before looking?"), L("ADF: ela vaga. KPSS: ela é estável.", "ADF: it wanders. KPSS: it's stable.")]),
    """
from statsmodels.tsa.stattools import adfuller, kpss

print(adfuller(serie)[1])  «# p do ADF|# ADF p-value»
print(kpss(serie, nlags="auto")[1])  «# p do KPSS|# KPSS p-value»
""", "testes.py")

fundo("m06b", L("Quantas diferenças? Uma ordem que funciona", "How many differences? An order that works"),
    L("1. Há pico no ciclo? Faça primeiro a diferença **sazonal** (D = 1).\n2. Ela ainda desce devagar na ACF, ou o KPSS ainda reclama? Só então a de **um passo** (d = 1).\n3. Pare. Passar de D + d = 2 quase nunca ajuda.\nSinal de excesso: a primeira haste da ACF fica perto de **−0,5**, e o espalhamento sobe. Uma haste negativa no atraso do **ciclo** depois da diferença sazonal é normal: ela pede uma letra **MA sazonal** (Q = 1), e não outra diferença.",
      "1. Is there a peak at the cycle? Take the **seasonal** difference first (D = 1).\n2. Does the ACF still fall slowly, or does KPSS still complain? Only then the **one-step** difference (d = 1).\n3. Stop. Going past D + d = 2 almost never helps.\nA sign of too much: the ACF's first stem sits near **−0.5**, and the spread goes up. A negative stem at the **cycle's** lag after seasonal differencing is normal: it asks for a **seasonal MA** letter (Q = 1), not another difference."),
    escolha(L("Depois da diferença de 12 meses, sobrou uma haste só, de −0,45 no atraso 12. O próximo passo é…", "After a 12-month difference, a single stem is left, −0.45 at lag 12. The next step is…"),
        [(L("outra diferença de 12 meses", "another 12-month difference"), False, L("Aumentaria o espalhamento e a haste.", "It would raise both the spread and the stem.")), (L("uma letra MA do ciclo (Q = 1)", "a cycle MA letter (Q = 1)"), True, L("É a marca que a própria diferença deixa.", "It's the mark differencing itself leaves.")), (L("voltar à série sem diferença", "going back to the undifferenced series"), False, L("A estação voltaria inteira.", "The whole season would come back."))],
        L("Haste negativa isolada no ciclo: MA sazonal.", "A lone negative stem at the cycle: seasonal MA."), [L("Negativa e isolada lembra falta ou excesso de diferença?", "Negative and isolated: does that suggest too little or too much differencing?"), L("Não falta diferença. Uma letra resolve.", "No differencing is missing. One letter handles it.")]))

fundo("m07c", L("O botão por dentro", "Inside the button"),
    L("O AutoARIMA mais usado, descrito por Hyndman e Khandakar, trabalha em ordem:\n1. decide **d** com testes de estacionariedade e **D** pela força da estação;\n2. ajusta poucos modelos de partida;\n3. anda para os vizinhos (uma letra a mais, uma a menos) enquanto a nota melhora.\nA nota é o **AICc**, o AIC com uma multa extra para séries curtas: com 30 pontos e 6 letras ela faz diferença, com 500 quase some. E como a busca anda só pelos vizinhos, ela pode perder o melhor. Se o tempo permitir, use `stepwise=False`.",
      "The most used AutoARIMA, described by Hyndman and Khandakar, works in order:\n1. it settles **d** with stationarity tests and **D** from the strength of the season;\n2. it fits a few starting models;\n3. it moves to neighbours (one letter more, one less) while the score improves.\nThe score is **AICc**, AIC with an extra penalty for short series: with 30 points and 6 letters it matters, with 500 it nearly vanishes. And since the search only visits neighbours, it may miss the best. If time allows, use `stepwise=False`."),
    escolha(L("O modelo A tem d = 1 e AICc 820. O B tem d = 0 e AICc 790. Qual é melhor?", "Model A has d = 1 and AICc 820. Model B has d = 0 and AICc 790. Which is better?"),
        [(L("B, porque tem a menor nota", "B, because it has the lower score"), False, L("A nota só compara modelos com a mesma diferença.", "The score only compares models with the same differencing.")), (L("A, porque já tirou a diferença", "A, because it took the difference"), False, L("Diferença não é vantagem por si só.", "Differencing isn't an advantage in itself.")), (L("Essa nota não responde; teste nas mesmas datas", "This score can't say; test on the same dates"), True, L("Com d diferente, os dois ajustam dados diferentes.", "With a different d, they fit different data."))],
        L("AIC e AICc só valem entre modelos com os mesmos d e D.", "AIC and AICc only work between models with the same d and D."), [L("Os dois ajustaram a mesma série de números?", "Did both fit the same numbers?"), L("Não: um ajustou valores e o outro, mudanças.", "No: one fitted values, the other, changes.")]),
    """
from statsforecast.models import AutoARIMA

modelo = AutoARIMA(season_length=7, stepwise=True)
ajuste = modelo.fit(serie)
ajuste.predict(h=14, level=[80])
""", "botao.py")

fundo("m08c", L("Em vez de escolher um, junte", "Instead of choosing one, combine"),
    L("Três modelos que erram para lados diferentes, somados e divididos por três, costumam errar menos que cada um. É o resultado mais repetido da área, e a média simples é difícil de vencer.\nAs competições de Makridakis mostram isso em escala. Na **M4** (2018, cem mil séries), 12 dos 17 métodos mais certeiros eram combinações. Na **M5** (2020, 42.840 séries do Walmart), quem ganhou juntou vários LightGBM.\nDuas condições: os modelos precisam ser **diferentes** de verdade, e nenhum pode ser péssimo. Juntar três Holt-Winters quase iguais não traz nada. Você vai testar isso no projeto final.",
      "Three models that err in different directions, added up and divided by three, usually err less than each alone. It's the field's most repeated result, and the plain average is hard to beat.\nThe Makridakis competitions show it at scale. In the **M4** (2018, a hundred thousand series), 12 of the 17 most accurate methods were combinations. In the **M5** (2020, 42,840 Walmart series), the winner pooled several LightGBMs.\nTwo conditions: the models must be truly **different**, and none can be terrible. Pooling three near-identical Holt-Winters adds nothing. You'll test this in the final project."),
    escolha(L("Num dia, A previu 10 a mais que o real e B previu 6 a menos. Quanto erra a **média** dos dois?", "One day, A forecast 10 above actual and B forecast 6 below. How far off is the **average** of the two?"),
        [("2", True, "(10 − 6) ÷ 2."), ("8", False, L("Essa é a média do tamanho dos erros. Os sinais se cancelam.", "That's the average size of the errors. The signs cancel.")), ("16", False, L("Os dois erram para lados opostos: não se somam.", "They err in opposite directions: they don't add up."))],
        L("Erros para lados diferentes se cancelam. Por isso juntar ajuda.", "Errors in different directions cancel. That's why combining helps."), [L("Leve o sinal: +10 e −6.", "Keep the sign: +10 and −6."), L("Some e divida por dois.", "Add and divide by two.")]),
    """
metodos = {"hw": hw, "arima": arima, "prophet": prophet}
previsto = sum(metodos.values()) / len(metodos)
""", "juntar.py")

fundo("m09a", L("Em cadeia ou direto?", "In a chain, or direct?"),
    L("Para prever 4 semanas com uma tabela, há dois caminhos:\n- **em cadeia (recursivo):** um modelo de um passo. Ele prevê a semana 1, usa essa previsão como se fosse dado e prevê a 2. Usa as defasagens mais recentes, mas empilha os próprios erros;\n- **direto:** um modelo para cada distância, ou um só com todas as defasagens de *h* para trás, como você acabou de montar. Não empilha erro, mas abre mão do dado mais novo nas semanas próximas.\nNenhum vence sempre. O erro clássico é testar em cadeia usando os valores **reais** das semanas do meio: isso é puxar a aba.",
      "To forecast 4 weeks with a table, there are two routes:\n- **in a chain (recursive):** a one-step model. It forecasts week 1, uses that forecast as if it were data and forecasts week 2. It uses the most recent lags, but stacks its own errors;\n- **direct:** one model per distance, or a single one with every lag from *h* back, as you just built. No stacked errors, but it gives up the newest data for the nearby weeks.\nNeither always wins. The classic mistake is testing a chain with the **actual** values of the weeks in between: that's pulling the flap."),
    escolha(L("Um modelo em cadeia prevê 7 dias. No teste, a defasagem de 1 dia do sexto dia deve ser…", "A chained model forecasts 7 days. In the test, the 1-day lag for day six must be…"),
        [(L("a venda real do quinto dia", "day five's actual sales"), False, L("No sétimo dia de verdade você não teria esse número.", "In real life you wouldn't have that number.")), (L("a previsão do quinto dia", "day five's forecast"), True, L("É o que você teria na hora.", "It's what you'd have at the time.")), (L("a média da semana anterior", "the previous week's average"), False, L("Aí já seria outra coluna.", "That would be another column."))],
        L("Em cadeia, o passado que falta é a própria previsão.", "In a chain, the missing past is the forecast itself."), [L("Na data da previsão, o quinto dia já aconteceu?", "On the forecast date, has day five happened?"), L("Não. Só existe a previsão dele.", "No. Only its forecast exists.")]))

fundo("m09c", L("Que tipo de raro é este?", "What kind of rare is this?"),
    L("Dois números dizem como a demanda se comporta: o **intervalo** médio entre vendas e a **variação** do tamanho delas (CV², o desvio dividido pela média, ao quadrado). Os cortes mais usados são 1,32 e 0,49:\n- intervalo curto, tamanho calmo: **regular**. Suavização resolve;\n- intervalo longo, tamanho calmo: **intermitente**. Croston ou SBA. O colírio da farmácia é este: 5,2 semanas e CV² de 0,21;\n- intervalo curto, tamanho solto: **errática**. Cuide da faixa;\n- os dois ruins: **irregular** (*lumpy*). Pense em estoque mínimo, e não em previsão.\nE se o item está **morrendo**? O Croston só se atualiza quando há venda, e continua prevendo para sempre. O método **TSB** atualiza a chance de vender a cada semana, e por isso desce até zero.\nAntes de tudo: zero por falta de estoque não é zero de procura.",
      "Two numbers tell how demand behaves: the average **interval** between sales and the **variation** in their size (CV², the deviation over the mean, squared). The usual cut-offs are 1.32 and 0.49:\n- short interval, steady size: **smooth**. Exponential smoothing handles it;\n- long interval, steady size: **intermittent**. Croston or SBA. The pharmacy's eye drop is this one: 5.2 weeks and a CV² of 0.21;\n- short interval, loose size: **erratic**. Mind the range;\n- both bad: **lumpy**. Think of a minimum stock, not of a forecast.\nAnd if the item is **dying**? Croston only updates when there's a sale, and keeps forecasting forever. The **TSB** method updates the chance of a sale every week, so it drifts down to zero.\nFirst of all: a zero from empty stock isn't zero demand."),
    escolha(L("Um remédio saiu de linha e não vende há 30 semanas. O que o **Croston** prevê para a próxima?", "A medicine was discontinued and hasn't sold in 30 weeks. What does **Croston** forecast for next week?"),
        [(L("Zero, porque faz 30 semanas que nada sai", "Zero, because nothing has sold for 30 weeks"), False, L("Ele nem olhou essas semanas: só muda quando há venda.", "It never looked at those weeks: it only changes when there's a sale.")), (L("O dobro, para compensar a espera", "Double, to make up for the wait"), False, L("Nenhum método faz isso.", "No method does that.")), (L("O mesmo de 30 semanas atrás", "The same as 30 weeks ago"), True, L("Por isso existe o TSB, que se atualiza toda semana.", "That's why TSB exists: it updates every week."))],
        L("Croston congela entre uma venda e outra.", "Croston freezes between one sale and the next."), [L("Quando o Croston atualiza tamanho e intervalo?", "When does Croston update size and interval?"), L("Só nas semanas com venda.", "Only in weeks with a sale.")]),
    """
from statsforecast.models import CrostonSBA, TSB

CrostonSBA().forecast(y=serie, h=4)
TSB(alpha_d=0.1, alpha_p=0.1).forecast(y=serie, h=4)
""", "raros.py")

fundo("m10b", L("Quando os erros mudam de tamanho", "When errors change size"),
    L("A margem conformal desta missão é a mesma em todo lugar. Três jeitos de ir além:\n- **margem por passo:** uma para cada distância. É o que a oficina faz com a sua série;\n- **margem proporcional:** divida cada erro pelo tamanho previsto. Assim o mês forte ganha faixa larga e o fraco, estreita;\n- **margem que se corrige:** se a faixa vem errando mais do que prometeu, aumente o nível; se vem acertando demais, diminua. É a ideia da conformal **adaptativa** (ACI), e ajuda quando o mundo muda devagar.\nOutra família treina o modelo para prever os **quantis** direto: no LightGBM, `objective=\"quantile\"`. Mesmo esses quantis precisam ser conferidos com cobertura.",
      "This mission's conformal margin is the same everywhere. Three ways to go further:\n- **a margin per step:** one for each distance. It's what the workshop does with your series;\n- **a proportional margin:** divide each error by the forecast size. A strong month gets a wide range and a weak one a narrow range;\n- **a self-correcting margin:** if the range is missing more than promised, raise the level; if it's hitting too often, lower it. That's the idea of **adaptive** conformal (ACI), and it helps when the world changes slowly.\nAnother family trains the model to forecast the **quantiles** directly: in LightGBM, `objective=\"quantile\"`. Even those quantiles need their coverage checked."),
    escolha(L("A feira recebe 300 pessoas em julho e 800 em dezembro, e o erro cresce junto. Qual faixa combina?", "The fair gets 300 people in July and 800 in December, and the error grows along. Which range fits?"),
        [(L("Mais ou menos 60 pessoas em todos os meses", "Plus or minus 60 people in every month"), False, L("Larga demais em julho, estreita em dezembro.", "Too wide in July, too narrow in December.")), (L("Mais ou menos 12% do previsto em cada mês", "Plus or minus 12% of each month's forecast"), True, L("A dúvida acompanha o tamanho.", "The doubt follows the size.")), (L("Só o número, porque julho é calmo", "Just the number, because July is calm"), False, L("Julho também erra.", "July errs too."))],
        L("Erro que cresce com o nível pede margem proporcional.", "Error that grows with the level asks for a proportional margin."), [L("O erro tem o mesmo tamanho o ano todo?", "Is the error the same size all year?"), L("Não: cresce com o movimento.", "No: it grows with attendance.")]))

fundo("m11b", L("O sino da previsão torta", "The bell for a lopsided forecast"),
    L("A regra desta missão pega erro **grande**. Há outro defeito, mais manso: errar pouco, mas sempre para o **mesmo lado**. Para ele existe o **sinal de rastreio**: a soma dos erros, com sinal, dividida pelo erro médio absoluto.\nErros que se cancelam mantêm a conta perto de zero. Passou de **±4**, a previsão está torta, mesmo que nenhum dia isolado assuste. Muita empresa usa esse limite, e vale ajustar o seu com a história da série.\nUse os dois sinos: um para o susto, outro para o desvio lento.",
      "This mission's rule catches **large** errors. There's another, quieter defect: erring a little, but always on the **same side**. For that there's the **tracking signal**: the signed sum of errors divided by the mean absolute error.\nErrors that cancel keep it near zero. Past **±4**, the forecast is lopsided, even if no single day looks alarming. Many companies use that limit, and it's worth tuning yours to the series' history.\nUse both bells: one for the scare, one for the slow drift."),
    escolha(L("Seis erros seguidos: +3, +2, +3, +4, +2 e +4. Nenhum passa do limiar de 8. O que o sinal de rastreio diz?", "Six errors in a row: +3, +2, +3, +4, +2 and +4. None passes the threshold of 8. What does the tracking signal say?"),
        [(L("Tudo certo: erros pequenos", "All fine: small errors"), False, L("Pequenos, e todos para o mesmo lado.", "Small, and all on the same side.")), (L("Falta dado: seis é pouco para dizer algo", "Not enough data: six says nothing"), False, L("Seis seguidos do mesmo lado já são raros por acaso.", "Six in a row on one side is already rare by chance.")), (L("Previsão torta: a conta dá 6", "A lopsided forecast: it comes to 6"), True, L("18 ÷ 3 = 6, acima de 4.", "18 ÷ 3 = 6, above 4."))],
        L("Soma 18, erro médio 3.", "Sum 18, mean error 3."), [L("Some com sinal e divida pelo tamanho médio.", "Add with the sign and divide by the average size."), "18 ÷ 3."]),
    """
import numpy as np

erros = np.array([3, 2, 3, 4, 2, 4])
sinal = np.sum(erros) / np.mean(np.abs(erros))
print(sinal, abs(sinal) > 4)  # 6.0 True
""".replace("sinal", "alerta"), "rastreio.py")

fundo("m12a", L("Repartir o ajuste por quem erra mais", "Share the adjustment by who errs most"),
    L("Você cortou 20% de todo mundo, inclusive da loja que nunca erra. A reconciliação **combinada** é mais justa: quem tem histórico de errar muito cede mais, quem é firme cede pouco, e o próprio total também se mexe.\nO **MinT** faz isso com a matriz dos erros passados de todos os níveis, e escolhe o ajuste que deixa a menor variância no total. Na biblioteca `hierarchicalforecast`, `MinTrace(method=\"mint_shrink\")` é o ponto de partida comum.\nVersão de bolso, para entender: reparta a diferença na proporção da **variância** do erro de cada loja, e não do tamanho dela.",
      "You cut everyone by 20%, including the shop that never errs. **Combined** reconciliation is fairer: whoever has a history of large errors gives more, whoever is steady gives little, and the total itself moves too.\n**MinT** does this with the matrix of past errors at every level, and picks the adjustment with the smallest total variance. In the `hierarchicalforecast` library, `MinTrace(method=\"mint_shrink\")` is the usual starting point.\nA pocket version, to get the idea: split the difference in proportion to each shop's error **variance**, not its size."),
    escolha(L("As lojas somam 50 a mais que a cidade. A loja A tem variância de erro 90; a B, 10. Pela versão de bolso, quanto sai de A?", "The shops add up to 50 more than the town. Shop A has an error variance of 90; B, 10. By the pocket version, how much comes off A?"),
        [("25", False, L("Meio a meio ignora quem erra mais.", "Half and half ignores who errs more.")), ("45", True, "50 × 90 ÷ 100."), ("50", False, L("B também erra um pouco.", "B errs a little too."))],
        L("Cada uma cede na proporção da sua variância.", "Each gives in proportion to its variance."), [L("A tem 90 de um total de 100.", "A has 90 out of a total of 100."), L("90% de 50.", "90% of 50.")]),
    """
def repartir(lojas, variancias, cidade):
    sobra = sum(lojas.values()) - cidade
    total = sum(variancias.values())
    return {k: lojas[k] - sobra * variancias[k] / total for k in lojas}

print(repartir({"a": 600, "b": 450}, {"a": 90, "b": 10}, 1000))  # a: 555, b: 445
""".replace("repartir", "ajustar").replace("variancias", "pesos"), "repartir.py".replace("repartir","ajustar"))

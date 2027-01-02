"""Parte 2, Primavera: Balança, Bola de neve e Pegadas."""
from conteudo import *
M = []
PAES, CAIXAS = L("pães", "loaves"), L("caixas", "crates")

# ================= 04 Balança =================
M.append(missao("m04a", L("Erro que pesa em dobro", "An error that weighs double"), "alce",
    L("Dois rapazes previram a minha lenha. Um erra um pouquinho todo mês. O outro acerta quase sempre, e um mês esquece de mim por completo. A média dos erros deu igual. Igual para quem? Eu é que fico sem lenha em julho.",
      "Two lads forecast my firewood. One is a little off every month. The other is nearly always right, and one month forgets me altogether. Their average error came out equal. Equal for whom? I'm the one left without firewood."),
    L("Três réguas leem os mesmos erros de jeitos diferentes:\n- **MAE:** a média do tamanho dos erros. Fala na unidade da série.\n- **RMSE:** eleva ao quadrado antes da média e tira a raiz no fim. Um erro grande pesa muito mais.\n- **Viés:** a média **com** sinal. Diz se a previsão vive acima ou abaixo.\nSe RMSE e MAE são parecidos, os erros têm tamanho parecido. Se o RMSE é bem maior, há tombos escondidos.",
      "Three rulers read the same errors in different ways:\n- **MAE:** the average size of the errors. It speaks in the series' own unit.\n- **RMSE:** squares before averaging and takes the root at the end. One big error weighs far more.\n- **Bias:** the average **with** the sign. It tells whether the forecast lives above or below.\nIf RMSE and MAE are close, the errors are similar in size. If RMSE is much larger, there are hidden falls."),
    [termo("MAE", L("Erro absoluto médio (mean absolute error).", "Mean absolute error.")), termo("RMSE", L("Raiz do erro quadrático médio (root mean squared error).", "Root mean squared error.")), termo(L("Viés", "Bias"), L("Tendência a errar sempre para o mesmo lado. Aqui: previsto menos real.", "A tendency to err on the same side. Here: forecast minus actual."))],
    [numero(L("Calcule o **RMSE** da previsão B", "Work out the **RMSE** of forecast B"), 20,
        L("As duas têm MAE 10. O RMSE de A é 10, e o de B é √(1600 ÷ 4) = **20**. A régua quadrada dobrou o peso do mês em que B sumiu.", "Both have an MAE of 10. A's RMSE is 10, and B's is √(1600 ÷ 4) = **20**. The squared ruler doubled the weight of the month B disappeared."),
        [L("Eleve cada erro ao quadrado, tire a média e depois a raiz.", "Square each error, take the average, then the root."), L("0 + 0 + 0 + 1600 = 1600. Dividido por 4 dá 400.", "0 + 0 + 0 + 1600 = 1600. Divided by 4 is 400.")], unidade=CAIXAS, tolerancia=0.05, rotulo="RMSE",
        contexto=tabela([L("Previsão", "Forecast"), L("Mês 1", "Month 1"), L("Mês 2", "Month 2"), L("Mês 3", "Month 3"), L("Mês 4", "Month 4")], [["A", 10, 10, 10, 10], ["B", 0, 0, 0, 40]], L("Tamanho do erro em cada mês, em caixas", "Size of the error each month, in crates"))),
     python(L("Escreva as três réguas de uma vez. Viés é previsto **menos** real", "Write all three rulers at once. Bias is forecast **minus** actual"), "reguas.py", """
import numpy as np

def medir(real, previsto):
    erro = np.array(previsto) - np.array(real)
    mae = np.mean(erro)
    rmse = np.mean(erro ** 2)
    vies = np.mean(erro)
    return mae, rmse, vies
""", [caso(L("MAE usa o tamanho do erro, sem sinal", "MAE uses the size of the error, unsigned"), "import numpy as np\ndef test_mae():\n    assert np.isclose(medir([10, 10], [12, 8])[0], 2)", porque=L("Um erro de +2 e outro de −2 se cancelaram. Tire o sinal antes da média.", "A +2 and a −2 cancelled out. Drop the sign before averaging.")),
      caso(L("RMSE volta para a unidade da série", "RMSE goes back to the series' unit"), "import numpy as np\ndef test_rmse():\n    assert np.isclose(medir([0, 0, 0, 0], [0, 0, 0, 40])[1], 20)", porque=L("Está em caixas ao quadrado. Falta a raiz.", "It's in squared crates. The root is missing.")),
      caso(L("Viés negativo quando a previsão fica abaixo", "Bias is negative when the forecast runs low"), "import numpy as np\ndef test_vies():\n    assert np.isclose(medir([112, 135, 102, 178], [108, 130, 98, 172])[2], -4.75)")],
      """
import numpy as np

def medir(real, previsto):
    erro = np.array(previsto) - np.array(real)
    mae = np.mean(np.abs(erro))
    rmse = np.sqrt(np.mean(erro ** 2))
    vies = np.mean(erro)
    return mae, rmse, vies
""", L("Na padaria do consultor, o palpite sazonal deu MAE 4,75 e viés −4,75. Números iguais, com sinal trocado: ele errou **sempre** para baixo.", "At the consultant's bakery, the seasonal guess gave an MAE of 4.75 and a bias of −4.75. Same number, opposite sign: it erred low **every time**."),
      [L("Um `np.abs` e um `np.sqrt` estão faltando.", "One `np.abs` and one `np.sqrt` are missing."), L("`np.mean(np.abs(erro))` e `np.sqrt(np.mean(erro ** 2))`.", "`np.mean(np.abs(erro))` and `np.sqrt(np.mean(erro ** 2))`.")])],
    escolha(L("Uma ambulância leva soro para a serra. Atrasar 2 minutos quase não muda nada; atrasar 40 pode matar. Que régua combina com a previsão do tempo de viagem?", "An ambulance takes saline up the mountain. Two minutes late barely matters; forty can kill. Which ruler suits the travel time forecast?"),
        [(L("MAE, porque trata todos os minutos do mesmo jeito", "MAE, because it treats every minute alike"), False, L("É justamente o que não se quer aqui: os minutos não pesam igual.", "That's exactly what you don't want here: minutes don't weigh the same.")),
         (L("RMSE, porque castiga mais os atrasos grandes", "RMSE, because it punishes large delays more"), True, L("Vinte erros de 2 minutos pesam menos que um de 40.", "Twenty 2-minute errors weigh less than one of 40.")),
         (L("Viés, porque atrasos e adiantamentos se compensam", "Bias, because delays and early arrivals cancel out"), False, L("Chegar cedo hoje não salva quem esperou ontem.", "Arriving early today doesn't save whoever waited yesterday."))],
        L("A régua é uma escolha sobre o que dói. Escolha antes de ver qual modelo ganha.", "The ruler is a choice about what hurts. Choose it before seeing which model wins."),
        [L("O dano cresce devagar ou depressa com o atraso?", "Does the harm grow slowly or quickly with the delay?"), L("Depressa. Qual régua eleva ao quadrado?", "Quickly. Which ruler squares?")]),
    L("MAE para erro que dói igual por unidade; RMSE quando o erro grande dói muito mais; viés para saber o lado.", "MAE when error hurts the same per unit; RMSE when big errors hurt far more; bias to know the side."),
    [escolha(L("MAE 12 e viés +12. O que isso conta?", "MAE 12 and bias +12. What does that say?"),
        [(L("A previsão acerta na média", "The forecast is right on average"), False, L("Na média ela passa 12.", "On average it's 12 over.")), (L("Ela erra sempre para cima", "It always errs on the high side"), True, L("Os erros têm todos o mesmo sinal.", "All the errors share the same sign.")), (L("Há um erro enorme escondido", "There's a huge hidden error"), False, L("Isso quem mostra é o RMSE bem acima do MAE.", "An RMSE well above the MAE shows that."))],
        L("Viés do tamanho do MAE: todos os erros do mesmo lado.", "Bias as large as the MAE: every error on the same side."), [L("Quando a média com sinal é igual à média sem sinal?", "When does the signed average equal the unsigned one?"), L("Quando ninguém se cancela.", "When nothing cancels.")])]))

M.append(missao("m04b", L("A régua que quebra no zero", "The ruler that snaps at zero"), "raposa",
    L("Quero o erro em **porcentagem**! Porcentagem eu entendo, cabe no cartaz. O remédio raro da farmácia deu… infinito por cento? Isso é bom?",
      "I want the error as a **percentage**! Percentages I understand, they fit on a poster. The pharmacy's rare medicine came out at… infinity per cent? Is that good?"),
    L("**MAPE** é o erro dividido pelo valor real, em %. Serve para comparar séries de tamanhos diferentes, mas:\n- se o real é **zero**, a divisão não existe;\n- se o real é pequeno, um erro de 1 caixa vira 100%;\n- passar do real pode custar 500%; ficar abaixo, no máximo 100%. Quem otimiza MAPE aprende a prever **baixo**.\n**MASE** resolve de outro jeito: divide o seu erro pelo erro do **palpite simples**, medido um ciclo à frente dentro do passado. Abaixo de 1, você erra menos do que o palpite costumava errar; acima, mais. Cuidado com o horizonte longo: lá todo mundo passa de 1. Por isso, olhe também o palpite nas **mesmas datas** do teste.",
      "**MAPE** is the error divided by the actual value, in %. It lets you compare series of different sizes, but:\n- if the actual is **zero**, the division doesn't exist;\n- if the actual is small, an error of 1 box becomes 100%;\n- going over can cost 500%; going under, at most 100%. Whoever optimises MAPE learns to forecast **low**.\n**MASE** solves it another way: it divides your error by the **simple guess's** error, measured one cycle ahead within the past. Below 1, you err less than the guess used to; above, more. Mind long horizons: there everyone goes past 1. So also check the guess on the **same test dates**."),
    [termo("MAPE", L("Erro percentual absoluto médio (mean absolute percentage error).", "Mean absolute percentage error.")), termo("MASE", L("Erro absoluto médio em escala do palpite simples (mean absolute scaled error).", "Mean absolute scaled error: your error in units of the simple guess."))],
    [multipla(L("Em quais destas séries o **MAPE** vai enganar ou quebrar?", "In which of these series will **MAPE** mislead or break?"),
        [(L("Colírio raro: quase toda semana vende zero", "Rare eye drops: almost every week sells zero"), True), (L("Visitantes da feira: entre 330 e 830 por mês", "Fair visitors: between 330 and 830 a month"), False, L("Nunca chega perto de zero, e a porcentagem se comporta bem.", "It never gets near zero, so the percentage behaves.")), (L("Temperatura em graus Celsius, que cruza o zero", "Temperature in degrees Celsius, crossing zero"), True), (L("Energia da usina: perto de 240 MWh por dia", "Power plant: around 240 MWh a day"), False, L("Valores altos e parecidos: aqui o MAPE funciona.", "Large, similar values: MAPE works here.")), (L("Guarda-chuvas: 1 por dia, e 60 quando chove", "Umbrellas: 1 a day, and 60 when it rains"), True)],
        L("O problema mora perto do zero. Na temperatura há outro: 2 °C não é “o dobro” de 1 °C, então a porcentagem nem tem sentido.", "The trouble lives near zero. Temperature has another: 2 °C isn't “twice” 1 °C, so a percentage doesn't even make sense."),
        [L("Procure valores reais iguais a zero ou muito pequenos.", "Look for actual values at or very near zero."), L("Uma delas nem tem zero de verdade: errar 1 °C num dia de 1 °C dá quanto por cento? E num dia de 20 °C?", "One of them has no true zero: being 1 °C off on a 1 °C day is what percentage? And on a 20 °C day?")],
        contexto=grafico("raro", L("Colírio raro: caixas por semana", "Rare eye drop: boxes per week"))),
     python(L("Escreva o `mase`. A unidade é o erro médio de quem repete o ciclo anterior, medido **só no passado**", "Write `mase`. The unit is the average error of repeating the previous cycle, measured **only on the past**"), "mase.py", """
import numpy as np

def mase(passado, real, previsto, m):
    «# passado: série até o corte   m: tamanho do ciclo|# past: series up to the cut   m: cycle size»
    passado, real, previsto = np.array(passado), np.array(real), np.array(previsto)
    unidade = 1
    return np.mean(np.abs(previsto - real)) / unidade
""", [caso(L("Erro igual ao do palpite dá 1", "An error equal to the guess's gives 1"), "import numpy as np\ndef test_um():\n    assert np.isclose(mase([1, 3, 5, 7], [9, 11], [7, 9], 1), 1)", porque=L("Dentro do passado, repetir o valor anterior erra 2. Essa é a unidade.", "Within the past, repeating the previous value is off by 2. That's the unit.")),
      caso(L("Com ciclo de 2, compara com dois passos atrás", "With a cycle of 2, it compares two steps back"), "import numpy as np\ndef test_ciclo():\n    assert np.isclose(mase([10, 50, 14, 54, 18, 58], [22, 62], [20, 60], 2), 0.5)"),
      caso(L("Funciona com zeros, onde o MAPE quebra", "Works with zeros, where MAPE breaks"), "import numpy as np\ndef test_zeros():\n    assert np.isclose(mase([0, 4, 0, 0], [0, 0], [1, 1], 1), 0.375)")],
      """
import numpy as np

def mase(passado, real, previsto, m):
    passado, real, previsto = np.array(passado), np.array(real), np.array(previsto)
    unidade = np.mean(np.abs(passado[m:] - passado[:-m]))
    return np.mean(np.abs(previsto - real)) / unidade
""", L("`passado[m:] - passado[:-m]` é cada valor menos o de um ciclo antes. Como a unidade vem do passado, não há vazamento. E como ela é da própria série, dá para tirar a média do MASE de trezentos remédios.", "`passado[m:] - passado[:-m]` is each value minus the one a cycle earlier. Since the unit comes from the past, there's no leakage. And since it belongs to the series itself, you can average MASE over three hundred medicines."),
      [L("Como escrever “cada valor menos o de m passos antes” com fatias?", "How do you write “each value minus the one m steps earlier” with slices?"), L("`passado[m:] - passado[:-m]`. Depois, valor absoluto e média.", "`passado[m:] - passado[:-m]`. Then absolute value and mean.")])],
    escolha(L("Um modelo de escala de garçons tem MAPE de 18% e **MASE de 1,30**. Você levaria?", "A model for waiter shifts has a MAPE of 18% and a **MASE of 1.30**. Would you take it?"),
        [(L("Sim: 18% é um erro baixo para qualquer restaurante", "Yes: 18% is a low error for any restaurant"), False, L("Baixo comparado a quê? O MASE já respondeu.", "Low compared with what? MASE already answered.")),
         (L("Sim: MASE acima de 1 quer dizer que ele supera a média", "Yes: a MASE above 1 means it beats the average"), False, L("É o contrário: acima de 1 é pior que o palpite.", "It's the other way round: above 1 is worse than the guess.")),
         (L("Não: ele erra 30% mais que o erro típico do palpite simples", "No: it's off by 30% more than the simple guess's typical error"), True, L("18% parece pouco, mas a conta simples costuma errar ainda menos.", "18% looks small, but the simple sum is usually off by even less."))],
        L("A unidade do MASE vem do passado, então confira também o palpite nas mesmas datas do teste. Se ele vence lá também, fique com ele.", "MASE's unit comes from the past, so also check the guess on the same test dates. If it wins there too, keep the guess."),
        [L("O que significa MASE igual a 1?", "What does a MASE of 1 mean?"), L("Empate com o erro típico do palpite. 1,30 é pior.", "A tie with the guess's typical error. 1.30 is worse.")]),
    L("MAPE só longe do zero. Para séries de tamanhos diferentes ou com zeros, MASE: abaixo de 1, erra menos que o palpite costumava errar.", "MAPE only far from zero. For series of different sizes or with zeros, MASE: below 1, it errs less than the guess used to."),
    [escolha(L("O real foi 2 e a previsão, 6. O MAPE deste ponto é…", "The actual was 2 and the forecast, 6. This point's MAPE is…"),
        [("67%", False, L("Dividiu pelo previsto. O certo é dividir pelo real.", "You divided by the forecast. Divide by the actual.")), ("200%", True, L("Erro 4 ÷ real 2.", "Error 4 ÷ actual 2.")), ("4%", False, L("4 é o erro em unidades.", "4 is the error in units."))],
        L("Quatro caixas de erro viram 200%, porque o real é pequeno.", "Four boxes of error become 200%, because the actual is small."), [L("Erro dividido pelo real.", "Error divided by actual."), "4 ÷ 2."])]))

M.append(missao("m04c", L("Faltar custa mais que sobrar", "Running out costs more than leftovers"), "alce",
    L("Pão que sobra eu vendo como torrada: perco **R$ 2**. Pão que falta é cliente na concorrência: perco **R$ 6**. Agora me diga: por que eu faria a quantidade do meio?",
      "Leftover bread I sell as toast: I lose **R$2**. Missing bread is a customer at my competitor's: I lose **R$6**. So tell me: why would I bake the middle amount?"),
    L("Previsão é uma coisa, **decisão** é outra. A previsão diz o que deve acontecer; a decisão pesa o custo de errar para cada lado.\nSe faltar custa mais, peça **acima** da previsão. Quanto acima? Há uma conta clássica, a do jornaleiro:\n- **nível = custo de faltar ÷ (custo de faltar + custo de sobrar)**\n- aqui: 6 ÷ (6 + 2) = **75%**.\nPeça a quantidade que dá conta da demanda em 75% dos dias.",
      "A forecast is one thing, a **decision** is another. The forecast says what should happen; the decision weighs the cost of erring on each side.\nIf running out costs more, order **above** the forecast. How far above? There's a classic sum, the newsvendor's:\n- **level = cost of running out ÷ (cost of running out + cost of leftovers)**\n- here: 6 ÷ (6 + 2) = **75%**.\nOrder the amount that covers demand on 75% of days."),
    [termo(L("Quantil", "Quantile"), L("O valor que deixa uma parte dos casos abaixo dele. O quantil 75% cobre três de cada quatro dias.", "The value that leaves a given share of cases below it. The 75% quantile covers three days out of four.")), termo(L("Estoque de segurança", "Safety stock"), L("O tanto a mais que se guarda para o erro da previsão.", "The extra you keep to absorb forecast error."))],
    [bancada(L("Quantos pães fazer **além** da previsão? Ache a folga de menor custo", "How many loaves to bake **on top of** the forecast? Find the margin with the lowest cost"), "estoque",
        [param("extra", L("Folga por dia", "Extra per day"), [op(-5, "−5"), op(0, "0"), op(5, "+5"), op(10, "+10"), op(15, "+15"), op(20, "+20")], curto=L("Folga", "Extra"))], ["custo", "faltam", "sobram", "dias"],
        [{"extra": 0}, {"extra": 10}, {"extra": 5}],
        L("Com 5 pães a mais, o custo cai de R$ 31 para R$ 26 por dia, e sobram 7. Sobrar um pouco é o certo aqui. Zerar as sobras sai caro, e zerar as faltas também.", "With 5 extra loaves, the cost falls from R$31 to R$26 a day, with 7 left over. Some leftovers are right here. Eliminating leftovers is expensive, and so is never running out."),
        [L("Faltar custa o triplo. A folga boa é positiva ou negativa?", "Running out costs three times as much. Is the right margin positive or negative?"), L("Compare 0, +5 e +10.", "Compare 0, +5 and +10.")],
        metas=[meta(L("Custo de no máximo R$ 26 por dia", "Cost of at most R$26 a day"), "custo", "<=", 26)], graf="barras:custo", fixos={"serie": "pao", "cf": 6, "cs": 2},
        prever=prever(L("qual folga sai mais barata?", "which margin is cheapest?"), [L("Zero: quem prevê bem não precisa de folga", "Zero: a good forecaster needs no margin"), L("Um pouco acima da previsão", "A little above the forecast"), L("A maior, para nunca faltar", "The largest, so it never runs out")], 1, L("O melhor ponto fica onde um pão a mais custa em sobra o que economiza em falta.", "The best point is where one more loaf costs in leftovers what it saves in shortages."))),
     python(L("Escreva `pedido`: a previsão mais o **quantil** certo dos erros passados (real menos previsto)", "Write `order`: the forecast plus the right **quantile** of past errors (actual minus forecast)"), "pedido.py", """
import numpy as np

def pedido(previsto, erros, faltar, sobrar):
    «# erros: real - previsto, em datas passadas|# errors: actual - forecast, on past dates»
    nivel = 0.5
    return previsto + np.quantile(erros, nivel)
""", [caso(L("Custos iguais: fica no meio dos erros", "Equal costs: sits in the middle of the errors"), "import numpy as np\ndef test_igual():\n    assert np.isclose(pedido(100, [-4, -2, 0, 2, 4], 3, 3), 100)"),
      caso(L("Faltar custa 3 vezes mais: sobe para o quantil 75%", "Running out costs 3 times more: moves up to the 75% quantile"), "import numpy as np\ndef test_falta():\n    assert np.isclose(pedido(100, [-4, -2, 0, 2, 4], 6, 2), 102)", porque=L("O nível é custo de faltar dividido pela soma dos dois custos.", "The level is the cost of running out divided by the sum of both costs.")),
      caso(L("Sobrar custa mais: pede menos que a previsão", "Leftovers cost more: order less than the forecast"), "import numpy as np\ndef test_sobra():\n    assert np.isclose(pedido(100, [-4, -2, 0, 2, 4], 2, 6), 98)")],
      """
import numpy as np

def pedido(previsto, erros, faltar, sobrar):
    nivel = faltar / (faltar + sobrar)
    return previsto + np.quantile(erros, nivel)
""", L("Três linhas ligam o erro ao dinheiro. Repare: a mesma previsão gera pedidos diferentes para quem tem custos diferentes.", "Three lines connect error to money. Notice: the same forecast produces different orders for people with different costs."),
      [L("Quando os custos são iguais, o nível é 0,5. E quando faltar custa 6 e sobrar 2?", "When the costs are equal, the level is 0.5. And when running out costs 6 and leftovers 2?"), "`faltar / (faltar + sobrar)`."])],
    escolha(L("Um bolo de casamento com validade de um dia: sobrar custa **R$ 90**; faltar, **R$ 30** de lucro perdido. Quantos bolos fazer?", "A wedding cake that lasts one day: a leftover costs **R$90**; running out, **R$30** in lost profit. How many cakes to bake?"),
        [(L("Exatamente o que a previsão diz, sem mexer", "Exactly what the forecast says, untouched"), False, L("Só se os dois custos fossem iguais.", "Only if both costs were equal.")),
         (L("Mais que a previsão, porque faltar é sempre pior", "More than the forecast, because running out is always worse"), False, L("Aqui sobrar custa o triplo.", "Here a leftover costs three times as much.")),
         (L("Menos que a previsão: o nível é 25%", "Fewer than the forecast: the level is 25%"), True, L("30 ÷ (30 + 90) = 25%. Na maioria dos dias vai faltar, e tudo bem.", "30 ÷ (30 + 90) = 25%. On most days you'll run out, and that's fine."))],
        L("A mesma conta manda fazer mais pão e menos bolo de casamento.", "The same sum says bake more bread and fewer wedding cakes."),
        [L("Qual erro dói mais aqui?", "Which error hurts more here?"), "30 ÷ 120."]),
    L("A previsão diz o provável; o pedido pesa os custos. Nível = custo de faltar ÷ (faltar + sobrar).", "The forecast says what's likely; the order weighs the costs. Level = cost of running out ÷ (running out + leftovers)."),
    [escolha(L("Faltar custa R$ 9 e sobrar custa R$ 1. O pedido deve cobrir a demanda em…", "Running out costs R$9 and leftovers R$1. The order should cover demand on…"),
        [(L("50% dos dias", "50% of days"), False, L("Isso vale para custos iguais.", "That's for equal costs.")), (L("90% dos dias", "90% of days"), True, "9 ÷ (9 + 1)."), (L("100% dos dias", "100% of days"), False, L("Cobrir tudo sai caro em sobra.", "Covering everything is costly in leftovers."))],
        "9 ÷ 10 = 90%.", [L("Use a conta do nível.", "Use the level sum."), "9 ÷ (9 + 1)."])]))

# ================= 05 Bola de neve =================
M.append(missao("m05a", L("Quanto lembrar de ontem", "How much of yesterday to remember"), "groundhog",
    L("Uma bola de neve rolando guarda um pouco de tudo por onde passou. Mas a camada de fora é sempre a mais nova. É assim que eu queria ter lembrado dos meus invernos: os recentes pesando mais, os antigos desaparecendo aos poucos.",
      "A rolling snowball keeps a bit of everywhere it's been. But the outer layer is always the newest. That's how I wish I'd remembered my winters: recent ones weighing more, old ones fading slowly."),
    L("A **suavização exponencial simples** guarda um só número, o **nível**, e o corrige a cada dia:\n- **nível novo = α × valor de hoje + (1 − α) × nível de ontem**\nO α (alfa) vai de 0 a 1:\n- perto de **1**: memória curta, corre atrás de cada susto;\n- perto de **0**: memória longa, demora a perceber que o mundo mudou.\nA previsão para todos os dias seguintes é o último nível: uma linha reta. Por isso ela serve a séries **sem** tendência e **sem** estação.",
      "**Simple exponential smoothing** keeps a single number, the **level**, and corrects it every day:\n- **new level = α × today's value + (1 − α) × yesterday's level**\nα (alpha) goes from 0 to 1:\n- near **1**: short memory, chases every scare;\n- near **0**: long memory, slow to notice that the world has changed.\nThe forecast for every following day is the last level: a flat line. That's why it suits series with **no** trend and **no** season."),
    [termo(L("Nível", "Level"), L("A altura atual da série, já sem os sustos do dia.", "The series' current height, minus the day's jolts.")), termo(L("Alfa (α)", "Alpha (α)"), L("Quanto do valor de hoje entra no nível. Vai de 0 a 1.", "How much of today's value goes into the level. From 0 to 1."))],
    [python(L("Escreva a suavização simples. O nível começa no primeiro valor", "Write simple smoothing. The level starts at the first value"), "suavizar.py", """
def suavizar(serie, alfa):
    nivel = serie[0]
    for valor in serie[1:]:
        nivel = valor
    return nivel
""", [caso(L("Com alfa 1, só o último valor conta", "With alpha 1, only the last value counts"), "def test_um():\n    assert suavizar([10, 20, 30], 1) == 30"),
      caso(L("Com alfa 0,5, mistura meio a meio", "With alpha 0.5, it mixes half and half"), "def test_meio():\n    assert suavizar([10, 20, 30], 0.5) == 22.5", porque=L("O nível novo leva só uma parte do valor de hoje. O resto vem do nível de ontem.", "The new level takes only part of today's value. The rest comes from yesterday's level.")),
      caso(L("Com alfa 0, nunca aprende nada", "With alpha 0, it never learns anything"), "def test_zero():\n    assert suavizar([10, 20, 30], 0) == 10")],
      """
def suavizar(serie, alfa):
    nivel = serie[0]
    for valor in serie[1:]:
        nivel = alfa * valor + (1 - alfa) * nivel
    return nivel
""", L("De 10 a 15, de 15 a 22,5. Abrindo a conta, o peso de cada dia cai para a metade do peso do dia seguinte: 1/2, 1/4, 1/8… Por isso “exponencial”.", "From 10 to 15, from 15 to 22.5. Unrolled, each day weighs half as much as the day after it: 1/2, 1/4, 1/8… Hence “exponential”."),
      [L("A fórmula está na ideia da missão.", "The formula is in the mission's idea."), "`nivel = alfa * valor + (1 - alfa) * nivel`."]),
     bancada(L("Cafés vendidos por dia: sem semana marcada, mas o nível muda. Qual α erra menos?", "Coffees sold per day: no weekly pattern, but the level shifts. Which α errs least?"), "prever",
        [param("alfa", "α", [op(.05, "0,05", "0.05"), op(.2, "0,2", "0.2"), op(.5, "0,5", "0.5"), op(.9, "0,9", "0.9")], curto="α")], ["mae", "maeref", "meia"],
        [{"alfa": .05}, {"alfa": .9}, {"alfa": .5}],
        L("Com 0,05 o modelo lembra de duas semanas e perde para o palpite simples. Com 0,9 ele persegue cada tropeço. O 0,5 esquece metade por dia e erra 4,0, contra 5,5 do palpite. Em outra série o melhor será outro: por isso se testa.", "At 0.05 the model remembers two weeks and loses to the simple guess. At 0.9 it chases every stumble. 0.5 forgets half per day and is off by 4.0, against 5.5 for the guess. In another series the best will differ: that's why you test."),
        [L("Rode os dois extremos primeiro e veja a meia-vida.", "Run both extremes first and look at the half-life."), L("O melhor está entre 0,2 e 0,9.", "The best lies between 0.2 and 0.9.")],
        metas=[meta(L("Erro médio de até 4,1 cafés", "Average error of up to 4.1 coffees"), "mae", "<=", 4.1)], graf="linha", fixos={"serie": "cafe", "metodo": "ses", "h": 7, "cortes": 10},
        prever=prever(L("o que acontece com um α bem pequeno quando o nível da série **sobe de repente**?", "what happens with a tiny α when the series' level **jumps suddenly**?"), [L("A previsão sobe junto, no mesmo dia", "The forecast jumps with it, the same day"), L("A previsão demora a perceber e fica para trás", "The forecast is slow to notice and lags behind"), L("A previsão passa do ponto e cai depois", "The forecast overshoots and then falls")], 1, L("Memória longa é lenta. Meia-vida de 13 dias quer dizer: só metade do peso está nas últimas duas semanas.", "Long memory is slow. A 13-day half-life means only half of the weight sits in the last two weeks.")))],
    escolha(L("O número de chamados de um suporte oscila muito de um dia para o outro, sem tendência, em torno de 200. Que α você tentaria primeiro?", "A support desk's ticket count swings a lot from day to day, with no trend, around 200. Which α would you try first?"),
        [(L("Alto, perto de 0,9, para reagir a cada oscilação", "High, near 0.9, to react to every swing"), False, L("Você estaria prevendo o barulho de ontem.", "You'd be forecasting yesterday's noise.")),
         (L("Baixo, perto de 0,1, porque o nível quase não muda", "Low, near 0.1: the level barely changes"), True, L("Com nível parado, o melhor é tirar a média de muitos dias.", "With a steady level, averaging many days works best.")),
         (L("Zero, porque a série não tem tendência nenhuma", "Zero, because the series has no trend at all"), False, L("Com zero ele ignora tudo depois do primeiro dia.", "At zero it ignores everything after the first day."))],
        L("α pequeno para nível firme com barulho; α grande para nível que anda.", "Small α for a steady, noisy level; large α for a level that wanders."),
        [L("O nível muda ou só o barulho é grande?", "Does the level change, or is it just loud noise?"), L("Só barulho. Então vale lembrar de muitos dias.", "Just noise. So it pays to remember many days.")]),
    L("α alto esquece rápido e reage; α baixo lembra muito e demora. Teste em várias datas.", "A high α forgets fast and reacts; a low α remembers a lot and lags. Test at several dates."),
    [escolha(L("Nível de ontem 100, valor de hoje 140, α = 0,25. Novo nível?", "Yesterday's level 100, today's value 140, α = 0.25. New level?"),
        [("110", True, "0,25 × 140 + 0,75 × 100 = 35 + 75."), ("130", False, L("Trocou os pesos: 0,75 foi para o valor de hoje.", "Weights swapped: 0.75 went to today's value.")), ("120", False, L("Isso é α = 0,5.", "That's α = 0.5."))],
        L("O nível anda um quarto do caminho: 100 + 0,25 × 40.", "The level moves a quarter of the way: 100 + 0.25 × 40."), [L("Quanto falta de 100 até 140?", "How far is it from 100 to 140?"), L("40. Ande um quarto.", "40. Move a quarter.")])]))

M.append(missao("m05b", L("Uma subida que cansa", "A climb that gets tired"), "raposa",
    L("A venda de lenha sobe todo ano! Logo, em trinta anos venderemos lenha para o planeta inteiro. Já encomendei a estátua. Por que vocês estão se olhando assim?",
      "Firewood sales go up every year! Therefore, in thirty years we'll sell firewood to the whole planet. I've already ordered the statue. Why are you looking at each other like that?"),
    L("O método de **Holt** guarda dois números: o **nível** e a **inclinação**, quanto a série anda por período. O β (beta) diz quanto a inclinação muda com as novidades.\nA previsão vira uma rampa: nível + 1, 2, 3… inclinações. O problema é que a rampa não acaba nunca.\nA **tendência amortecida** multiplica cada passo por φ (fi), um pouco menor que 1. A subida vai cansando e estaciona. Em horizontes longos ela costuma errar menos que a rampa.",
      "**Holt's** method keeps two numbers: the **level** and the **slope**, how far the series moves per period. β (beta) says how much the slope changes with news.\nThe forecast becomes a ramp: level + 1, 2, 3… slopes. The trouble is the ramp never ends.\nA **damped trend** multiplies each step by φ (phi), a little below 1. The climb gets tired and levels off. Over long horizons it usually errs less than the ramp."),
    [termo(L("Inclinação", "Slope"), L("Quanto a série sobe ou desce por período, sem a estação.", "How much the series rises or falls per period, season aside.")), termo(L("Amortecida (φ)", "Damped (φ)"), L("Cada passo à frente vale uma fração do anterior: φ, φ², φ³…", "Each step ahead is worth a fraction of the one before: φ, φ², φ³…"))],
    [numero(L("Nível **200**, inclinação **+10** por mês, φ = **0,9**. Quanto a tendência amortecida prevê para daqui a **3 meses**?", "Level **200**, slope **+10** a month, φ = **0.9**. What does the damped trend forecast for **3 months** from now?"), 224.4,
        L("9 + 8,1 + 7,29 = 24,39, e o previsto é **224,4**. Sem amortecer seria 230. Em três anos a diferença fica séria: a rampa chega a 560, e a amortecida não passa de 290.", "9 + 8.1 + 7.29 = 24.39, so the forecast is **224.4**. Undamped it would be 230. Three years out the gap gets serious: the ramp reaches 560, and the damped one never passes 290."),
        [L("O primeiro passo já vale 10 × 0,9.", "The first step is already worth 10 × 0.9."), L("10 × 0,9 = 9; 10 × 0,81 = 8,1; 10 × 0,729 = 7,29. Some ao nível.", "10 × 0.9 = 9; 10 × 0.81 = 8.1; 10 × 0.729 = 7.29. Add them to the level.")], unidade=CAIXAS, tolerancia=0.15, rotulo=L("Previsão", "Forecast")),
     python(L("Complete o método de Holt com amortecimento. Falta corrigir a **inclinação** e somar os passos da previsão", "Complete Holt's method with damping. What's missing is correcting the **slope** and adding up the forecast steps"), "holt.py", """
def holt(serie, h, alfa, beta, phi):
    nivel, inclinacao = serie[0], serie[1] - serie[0]
    for valor in serie[1:]:
        anterior = nivel
        nivel = alfa * valor + (1 - alfa) * (anterior + phi * inclinacao)
        «# corrija a inclinação: beta * (o que o nível andou) + (1 - beta) * phi * inclinação de antes|# correct the slope: beta * (how far the level moved) + (1 - beta) * phi * the previous slope»
    previsoes = []
    for passo in range(1, h + 1):
        previsoes.append(nivel)
    return previsoes
""", [caso(L("Série reta, sem amortecer: continua a reta", "Straight series, undamped: keeps going straight"), "def test_reta():\n    assert [round(v, 6) for v in holt([10, 12, 14, 16], 3, 0.5, 0.5, 1)] == [18, 20, 22]", porque=L("Cada passo à frente soma mais uma inclinação ao nível.", "Each step ahead adds one more slope to the level.")),
      caso(L("Amortecida, os passos encolhem", "Damped, the steps shrink"), "def test_phi():\n    a, b, c = holt([10, 12, 14, 16], 3, 1, 0, 0.5)\n    assert [round(v, 6) for v in (a, b, c)] == [16.125, 16.1875, 16.21875]"),
      caso(L("A inclinação aprende com a mudança", "The slope learns from change"), "def test_aprende():\n    assert [round(v, 6) for v in holt([0, 0, 0, 10], 2, 1, 0.5, 1)] == [15, 20]", porque=L("O nível saltou de 0 para 10. Com beta 0,5, a inclinação devia ir para 5.", "The level jumped from 0 to 10. With beta 0.5, the slope should go to 5."))],
      """
def holt(serie, h, alfa, beta, phi):
    nivel, inclinacao = serie[0], serie[1] - serie[0]
    for valor in serie[1:]:
        anterior = nivel
        nivel = alfa * valor + (1 - alfa) * (anterior + phi * inclinacao)
        inclinacao = beta * (nivel - anterior) + (1 - beta) * phi * inclinacao
    previsoes = []
    soma = 0
    for passo in range(1, h + 1):
        soma += phi ** passo * inclinacao
        previsoes.append(nivel + soma)
    return previsoes
""", L("Dois números na memória e uma soma que encolhe. Com `phi = 1` você tem Holt puro; com `beta = 0` e inclinação zero, volta à suavização simples.", "Two numbers in memory and a shrinking sum. With `phi = 1` you have plain Holt; with `beta = 0` and a zero slope, you're back to simple smoothing."),
      [L("O nível andou `nivel - anterior`. Misture isso com a inclinação de antes.", "The level moved `nivel - anterior`. Mix that with the previous slope."), L("`inclinacao = beta * (nivel - anterior) + (1 - beta) * phi * inclinacao`. Na previsão, acumule `phi ** passo * inclinacao` numa soma.", "`inclinacao = beta * (nivel - anterior) + (1 - beta) * phi * inclinacao`. In the forecast, accumulate `phi ** passo * inclinacao` in a sum.")])],
    escolha(L("Um aplicativo ganhou 1.000 usuários por dia no último mês, depois de sair na TV. Para prever os próximos **seis meses**, qual escolha é a mais prudente?", "An app gained 1,000 users a day last month, after being on TV. To forecast the next **six months**, which choice is the most prudent?"),
        [(L("Holt sem amortecer: o crescimento já foi medido", "Undamped Holt: the growth has been measured"), False, L("Foi medido num mês especial. A rampa promete 180 mil pessoas a mais.", "It was measured in a special month. The ramp promises 180 thousand more people.")),
         (L("Suavização simples: tendência nunca se deve usar", "Simple smoothing: trend should never be used"), False, L("Ignorar a subida também erra, e logo na primeira semana.", "Ignoring the climb is wrong too, from the very first week.")),
         (L("Tendência amortecida, conferida a cada semana", "Damped trend, checked every week"), True, L("Aceita a subida de agora e não a estica para sempre.", "It accepts today's climb without stretching it forever."))],
        L("Quanto mais longe o horizonte, mais caro fica acreditar que a subida não cansa.", "The further the horizon, the more it costs to believe the climb never tires."),
        [L("O motivo da subida vai durar seis meses?", "Will the reason for the climb last six months?"), L("Procure a opção que sobe, mas perde força.", "Look for the option that climbs but loses strength.")]),
    L("Holt guarda nível e inclinação. Para longe, amorteça: rampa nenhuma dura para sempre.", "Holt keeps level and slope. For far horizons, damp it: no ramp lasts forever."),
    [escolha(L("Com φ = 0, a tendência amortecida vira…", "With φ = 0, the damped trend becomes…"),
        [(L("uma rampa que nunca para", "a ramp that never stops"), False, L("Isso é φ = 1.", "That's φ = 1.")), (L("uma linha reta no último nível", "a flat line at the last level"), True, L("Todos os passos valem zero.", "Every step is worth zero.")), (L("uma curva que desce sempre", "a curve that always falls"), False, L("Zero não tem sinal.", "Zero has no sign."))],
        L("É a suavização simples de novo.", "It's simple smoothing again."), [L("Quanto vale cada passo?", "What is each step worth?"), L("0 × inclinação.", "0 × slope.")])]))

M.append(missao("m05c", L("Nível, subida e estação", "Level, climb and season"), "alce",
    L("Chegou a hora da minha lenha. Ela sobe com os anos, dispara no frio e some no calor. Quero um método que carregue as três coisas numa mochila só, e quero saber o que cada botão faz **antes** de girar.",
      "Time for my firewood. It climbs over the years, shoots up in the cold and vanishes in the heat. I want a method that carries all three in one backpack, and I want to know what each knob does **before** turning it."),
    L("**Holt-Winters** é Holt com mais uma memória: um fator para cada mês do ano. Três botões:\n- **α:** quão rápido o nível muda;\n- **β:** quão rápido a inclinação muda;\n- **γ (gama):** quão rápido o **desenho da estação** muda.\nA estação pode **somar** ou **multiplicar**, como no mundo das Estações.\n**ETS** é o sobrenome da família: erro, tendência (*trend*) e estação (*seasonality*). `ETS(M,Ad,M)` quer dizer erro multiplicativo, tendência amortecida (*damped*) e estação multiplicativa.",
      "**Holt-Winters** is Holt with one more memory: a factor for each month of the year. Three knobs:\n- **α:** how fast the level changes;\n- **β:** how fast the slope changes;\n- **γ (gamma):** how fast the **shape of the season** changes.\nThe season can **add** or **multiply**, as in the world of Seasons.\n**ETS** is the family name: error, trend and seasonality. `ETS(M,Ad,M)` means multiplicative error, damped trend and multiplicative season."),
    [termo("Holt-Winters", L("Suavização exponencial com nível, tendência e estação.", "Exponential smoothing with level, trend and season.")), termo("ETS", L("Família de modelos que descreve cada suavização por três letras: erro, tendência e estação.", "A family of models that names each smoothing by three letters: error, trend, season."))],
    [bancada(L("Ajuste o Holt-Winters da lenha até errar no máximo **14 caixas** por mês", "Tune Holt-Winters on firewood until it's off by at most **14 crates** a month"), "prever",
        [param("vezes", L("A estação", "The season"), [op(False, "Soma", "Adds"), op(True, "Multiplica", "Multiplies")]), param("beta", L("β, mudança da subida", "β, change in the climb"), [op(0, "Sem tendência", "No trend"), op(.05, "0,05", "0.05"), op(.3, "0,3", "0.3")], curto="β"), param("gama", L("γ, mudança da estação", "γ, change in the season"), [op(.05, "0,05", "0.05"), op(.3, "0,3", "0.3")], curto="γ")], ["mae", "maeref", "vies"],
        [{"vezes": False, "beta": .05, "gama": .05}, {"vezes": True, "beta": 0, "gama": .3}, {"vezes": True, "beta": .05, "gama": .3}],
        L("Sem tendência, o viés fica perto de −25: a previsão vive abaixo. Com β alto, a inclinação se assusta. Multiplicando, com β pequeno e γ 0,3, o erro cai para 13 caixas, contra 29 de quem repete o ano anterior. Nas bibliotecas, β = 0 não desliga a tendência: ela só fica presa na inclinação do começo.", "With no trend, the bias sits near −25: the forecast lives below. With a high β, the slope panics. Multiplying, with a small β and γ at 0.3, the error drops to 13 crates, against 29 for repeating last year. In libraries, β = 0 doesn't switch the trend off: it just freezes at its starting slope."),
        [L("Leia o viés: bem negativo quer dizer que falta subida.", "Read the bias: strongly negative means the climb is missing."), L("Você já descobriu que a estação da lenha multiplica. Agora experimente β 0,05.", "You already found that the firewood season multiplies. Now try β 0.05.")],
        metas=[meta(L("Erro médio de até 14 caixas", "Average error of up to 14 crates"), "mae", "<=", 14)], graf="linha", fixos={"serie": "armazem", "metodo": "hw", "alfa": .2, "h": 12, "cortes": 4},
        prever=prever(L("**sem tendência**, para que lado a previsão da lenha vai errar?", "with **no trend**, which way will the firewood forecast err?"), [L("Para baixo, porque ela não sabe que a venda cresce", "Low, because it doesn't know sales are growing"), L("Para cima, porque a estação multiplica", "High, because the season multiplies"), L("Para os dois lados igualmente", "Both ways equally")], 0, L("Sem inclinação, a previsão repete o nível de hoje num futuro que é maior.", "With no slope, the forecast repeats today's level in a future that's larger."))),
     python(L("Agora com a biblioteca de verdade: ajuste o **Holt-Winters do statsmodels** e preveja 12 meses", "Now with the real library: fit **statsmodels' Holt-Winters** and forecast 12 months"), "lenha.py", """
from statsmodels.tsa.holtwinters import ExponentialSmoothing

def prever(serie):
    «# trend e seasonal aceitam None, "add" (soma) ou "mul" (multiplica)|# trend and seasonal accept None, "add" or "mul"»
    modelo = ExponentialSmoothing(serie, trend=None, seasonal=None)
    ajuste = modelo.fit()
    return ajuste.forecast(12)
""", [caso(L("Devolve 12 meses", "Returns 12 months"), "def test_doze():\n    assert len(prever(serie[:84])) == 12", antes="HIST"),
      caso(L("Vence quem repete o ano anterior", "Beats repeating last year"), "import numpy as np\ndef test_vence():\n    real = serie[84:]\n    previsto = np.array(prever(serie[:84]))\n    assert np.mean(np.abs(previsto - real)) < np.mean(np.abs(serie[72:84] - real))", antes="HIST", porque=L("Sem tendência nem estação, a previsão é uma linha reta. Diga ao modelo que há subida, que há estação e de quantos meses.", "With no trend or season, the forecast is a flat line. Tell the model there's a climb, a season, and how many months it has.")),
      caso(L("Erra menos de 15 caixas por mês", "Off by less than 15 crates a month"), "import numpy as np\ndef test_bom():\n    assert np.mean(np.abs(np.array(prever(serie[:84])) - serie[84:])) < 15", antes="HIST")],
      """
from statsmodels.tsa.holtwinters import ExponentialSmoothing

def prever(serie):
    modelo = ExponentialSmoothing(serie, trend="add", seasonal="mul", seasonal_periods=12)
    ajuste = modelo.fit()
    return ajuste.forecast(12)
""", L("`.fit()` procura sozinho os melhores α, β e γ dentro do passado. Três palavras suas fizeram o trabalho: `trend`, `seasonal` e `seasonal_periods`. Para amortecer, acrescente `damped_trend=True`.", "`.fit()` finds the best α, β and γ within the past on its own. Three words of yours did the work: `trend`, `seasonal` and `seasonal_periods`. To damp it, add `damped_trend=True`."),
      [L("A subida soma; a estação multiplica. Qual é o período de uma série mensal?", "The climb adds; the season multiplies. What's the period of a monthly series?"), "`trend=\"add\", seasonal=\"mul\", seasonal_periods=12`."], pacotes=["statsmodels"],
      contexto=nota(L("Este exercício baixa o statsmodels, com o SciPy e o pandas: uns 30 MB, só na primeira vez. No celular, prefira o Wi-Fi. A variável `serie` já traz as 96 vendas mensais de lenha.", "This exercise downloads statsmodels, with SciPy and pandas: about 30 MB, first time only. On a phone, use Wi-Fi. The variable `serie` already holds the 96 monthly firewood sales.")))],
    escolha(L("Uma loja nova tem só **9 meses** de venda. O sócio quer Holt-Winters com estação anual. O que você responde?", "A new shop has only **9 months** of sales. The partner wants Holt-Winters with a yearly season. What do you reply?"),
        [(L("Dá, se o gama for bem baixo para não exagerar", "It works, if gamma is very low so it doesn't overdo it"), False, L("O gama corrige uma estação que já existe. Aqui nem há a primeira.", "Gamma corrects a season that already exists. Here there isn't even a first one.")),
         (L("Não dá: nenhum mês se repetiu ainda", "It doesn't work: no month has repeated yet"), True, L("Sem um ciclo inteiro, estação e tendência são a mesma coisa para o modelo.", "Without a full cycle, season and trend look the same to the model.")),
         (L("Dá, porque nove meses já cobrem as quatro estações", "It works, since nine months cover all four seasons"), False, L("Cobrem três trimestres, e uma vez só.", "They cover three quarters, and only once."))],
        L("O ideal é ter dois ciclos ou mais. Até lá, peça emprestada a estação de uma loja parecida, ou use o nível com cautela.", "Ideally you'd have two cycles or more. Until then, borrow the season from a similar shop, or use the level with caution."),
        [L("Quantas vezes o modelo viu janeiro?", "How many times has the model seen January?"), L("No máximo uma. Dá para saber se foi a estação?", "At most once. Could you tell whether it was the season?")]),
    L("α cuida do nível, β da subida, γ da estação. Preveja o efeito de cada um antes de girar.", "α handles the level, β the climb, γ the season. Predict each one's effect before turning it."),
    [escolha(L("O desenho do ano está mudando: o pico passou de janeiro para dezembro. Qual botão ajuda?", "The yearly shape is changing: the peak moved from January to December. Which knob helps?"),
        [("α", False, L("Ele mexe no nível.", "It moves the level.")), ("β", False, L("Ele mexe na inclinação.", "It moves the slope.")), ("γ", True, L("Ele deixa os fatores de cada mês se atualizarem.", "It lets each month's factor update."))],
        L("γ maior faz a estação aprender mais rápido.", "A larger γ makes the season learn faster."), [L("O que mudou: altura, subida ou desenho?", "What changed: height, climb or shape?"), L("O desenho da estação.", "The shape of the season.")])], desafio=True))

# ================= 06 Pegadas =================
M.append(missao("m06a", L("O passeio do esquilo bêbado", "The tipsy squirrel's walk"), "groundhog",
    L("Um esquilo comeu frutinhas fermentadas e saiu andando. Cada passo para um lado qualquer. De longe parece ter um plano: sobe, desce, faz curva. Não tem. E tem gente que vende curso ensinando a prever esse esquilo.",
      "A squirrel ate some fermented berries and wandered off. Every step goes any old way. From afar it seems to have a plan: up, down, a curve. It doesn't. And there are people selling courses on predicting that squirrel."),
    L("Num **passeio aleatório**, o valor de hoje é o de ontem mais um susto. O melhor palpite para amanhã é **hoje**, e nenhum modelo melhora isso.\nUma série é **estacionária** quando o comportamento não muda com o tempo: mesma média, mesmo espalhamento. Muitos modelos pedem isso. O passeio não é: ele vaga.\nO remédio é a **diferença**: olhar quanto mudou, e não quanto vale. Se as mudanças forem estáveis, dá para trabalhar com elas e depois **desfazer**, somando de volta.",
      "In a **random walk**, today's value is yesterday's plus a jolt. The best guess for tomorrow is **today**, and no model improves on that.\nA series is **stationary** when its behaviour doesn't change over time: same mean, same spread. Many models ask for that. A random walk isn't: it wanders.\nThe remedy is **differencing**: look at how much it changed, not how much it's worth. If the changes are stable, you can work with them and then **undo** it, adding back up."),
    [termo(L("Estacionária", "Stationary"), L("Série cuja média e cujo espalhamento não dependem da data.", "A series whose mean and spread don't depend on the date.")), termo(L("Diferença (d)", "Differencing (d)"), L("Trocar cada valor pela mudança desde o anterior. Com d = 1, faz-se uma vez.", "Replace each value with its change from the previous one. With d = 1, it's done once."))],
    [desenhar(L("Primeiro, tente você. Desenhe os próximos sete passos do esquilo e abra a cortina. Erre no máximo **7\u00a0pontos**, em média", "First, try it yourself. Draw the squirrel's next seven steps and open the curtain. Be off by at most **7\u00a0points**, on average"), "passeio", 7, 7,
        L("Quem deixa a linha parada no último valor erra de 2 a 6 pontos, conforme a data. Dá para ganhar uma vez com um palpite ousado, mas ninguém ganha sempre: o próximo passo não avisa.", "Leaving the line flat at the last value misses by 2 to 6 points, depending on the date. A bold guess may win once, but nobody wins every time: the next step gives no warning."),
        [L("Você vê alguma coisa no passado que diga para que lado ele vai?", "Do you see anything in the past that says which way it's heading?"), L("Ponha os sete pontos na altura do último valor antes da cortina.", "Put all seven points at the height of the last value before the curtain.")], ref="ultimo", hist=35),
     bancada(L("Siga o esquilo. Olhe as pegadas do **valor** e depois as da **mudança**. Em qual delas ainda há pegadas?", "Follow the squirrel. Look at the footprints of the **value**, then of the **change**. Which one still has footprints?"), "pegadas",
        [param("d", L("O que olhar", "What to look at"), [op(0, "O valor", "The value"), op(1, "A mudança de um dia para o outro", "The change from day to day")], curto=L("Olhar", "Look at"))], ["r1", "fora", "dp"],
        [{"d": 0}, {"d": 1}],
        L("No valor, 24 pegadas passam do acaso: hoje se parece com ontem, porque o esquilo só andou um passo. Na mudança, **nenhuma**. Os passos não deixam pista, e por isso não há o que prever além de “fica onde está”.", "In the value, 24 footprints go beyond chance: today looks like yesterday, because the squirrel only took one step. In the change, **none**. The steps leave no clue, so there's nothing to forecast beyond “it stays put”."),
        [L("Cada haste mostra quanto a série se parece com ela mesma alguns passos atrás.", "Each stem shows how much the series resembles itself a few steps back."), L("Rode as duas opções e compare as pegadas fora do acaso.", "Run both options and compare the footprints beyond chance.")],
        cobrir={"d": [0, 1]}, cobrirTx=L("Olhar o valor e a mudança", "Look at the value and the change"), graf="pegadas", fixos={"serie": "passeio"}, contexto=grafico("passeio", L("O caminho do esquilo em 200 passos", "The squirrel's path over 200 steps"))),
     python(L("Escreva `desfazer`: some as mudanças previstas de volta, a partir do último valor", "Write `undo`: add the forecast changes back up, starting from the last value"), "desfazer.py", """
import numpy as np

def diferenca(serie):
    return np.diff(serie)

def desfazer(ultimo, diferencas):
    return ultimo + np.array(diferencas)
""", [caso(L("Ida e volta devolvem a série", "There and back returns the series"), "import numpy as np\ndef test_volta():\n    serie = np.array([100, 103, 101, 108])\n    assert np.allclose(desfazer(serie[0], diferenca(serie)), serie[1:])", porque=L("A mudança do terceiro dia se soma à do segundo. É preciso acumular.", "The third day's change adds to the second's. You need to accumulate.")),
      caso(L("Mudança prevista zero: linha reta", "Zero forecast change: flat line"), "import numpy as np\ndef test_reta():\n    assert np.allclose(desfazer(50, [0, 0, 0]), 50)"),
      caso(L("Mudança constante: rampa", "Constant change: a ramp"), "import numpy as np\ndef test_rampa():\n    assert np.allclose(desfazer(50, [2, 2, 2]), [52, 54, 56])")],
      """
import numpy as np

def diferenca(serie):
    return np.diff(serie)

def desfazer(ultimo, diferencas):
    return ultimo + np.cumsum(diferencas)
""", L("`np.cumsum` é o contrário de `np.diff`. É esse o “I” de ARIMA, de *integrado*: modelar as mudanças e somar de volta.", "`np.cumsum` is the opposite of `np.diff`. That's the “I” in ARIMA, for *integrated*: model the changes and add them back up."),
      [L("O terceiro dia já andou três mudanças.", "By the third day, three changes have happened."), L("Troque `np.array` por `np.cumsum`.", "Swap `np.array` for `np.cumsum`.")])],
    escolha(L("Um vídeo promete: “com este indicador, você prevê o preço da ação amanhã”. O gráfico mostra a previsão colada no preço, um dia atrasada. O que está acontecendo?", "A video promises: “with this indicator, you can predict tomorrow's share price”. The chart shows the forecast hugging the price, one day late. What's going on?"),
        [(L("O método funciona, e o atraso de um dia é normal", "The method works, and a one-day lag is normal"), False, L("O atraso é o truque inteiro: ele mostra ontem.", "The lag is the whole trick: it's showing yesterday.")),
         (L("Ele repete o preço de ontem, como faz o palpite simples", "It repeats yesterday's price, just like the simple guess"), True, L("Preço de ação se parece muito com passeio aleatório. Colar em ontem é fácil e não dá lucro.", "Share prices look a lot like a random walk. Hugging yesterday is easy and earns nothing.")),
         (L("O gráfico está certo, e falta só diminuir o α", "The chart is right, and it just needs a smaller α"), False, L("Nenhum α cria pista onde não há.", "No α creates a clue where there isn't one."))],
        L("Peça o MASE contra “repetir ontem” e o teste com origem móvel. Este curso não ensina a ganhar com ações, e desconfie de quem promete isso.", "Ask for the MASE against “repeat yesterday” and a rolling-origin test. This course doesn't teach you to profit from shares, and be wary of anyone who promises that."),
        [L("Um dia atrasada: de que dia é o valor mostrado?", "One day late: whose value is being shown?"), L("De ontem.", "Yesterday's.")]),
    L("No passeio aleatório, o melhor palpite é o último valor. Se só a mudança é estável, modele a mudança e some de volta.", "In a random walk, the best guess is the last value. If only the change is stable, model the change and add it back up."),
    [escolha(L("As diferenças previstas são +3, −1 e +2, e o último valor é 40. Onde a série está no terceiro passo?", "The forecast differences are +3, −1 and +2, and the last value is 40. Where is the series at step three?"),
        [("42", False, L("Somou só a última diferença.", "You added only the last difference.")), ("44", True, "40 + 3 − 1 + 2."), ("46", False, L("Ignorou o sinal de −1.", "You ignored the minus sign on −1."))],
        L("As mudanças se acumulam.", "Changes accumulate."), [L("Some todas até o terceiro passo.", "Add them all up to step three."), "40 + 4."])]))

M.append(missao("m06b", L("A mesma pegada, sete dias depois", "The same footprint, seven days later"), "groundhog",
    L("Na neve, dá para saber quem passou e de quanto em quanto volta. Uma série também deixa pegadas: ela se parece com ela mesma de ontem, da semana passada, do ano passado. Vamos medir o quanto.",
      "In the snow, you can tell who walked by and how often they return. A series leaves footprints too: it resembles itself yesterday, last week, last year. Let's measure how much."),
    L("**Autocorrelação** é a correlação da série com ela mesma, k passos atrás. O gráfico de todas elas é a **ACF**:\n- desce devagar: há tendência, e falta tirar a diferença;\n- picos em 7, 14, 21: há estação semanal;\n- tudo dentro da faixa azul: nada a aproveitar.\nA **PACF** mostra só o efeito **direto** de cada atraso. Se hoje depende de ontem, e ontem de anteontem, hoje se parece com anteontem por tabela. A PACF tira esse eco.",
      "**Autocorrelation** is the correlation of the series with itself, k steps back. The chart of all of them is the **ACF**:\n- falls slowly: there's a trend, and it needs differencing;\n- peaks at 7, 14, 21: there's a weekly season;\n- everything inside the blue band: nothing to use.\nThe **PACF** shows only each lag's **direct** effect. If today depends on yesterday, and yesterday on the day before, today resembles the day before second-hand. The PACF removes that echo."),
    [termo("ACF", L("Função de autocorrelação: a pegada total de cada atraso.", "Autocorrelation function: each lag's total footprint.")), termo("PACF", L("Autocorrelação parcial: a pegada direta, sem o eco dos atrasos do meio.", "Partial autocorrelation: the direct footprint, without the echo of the lags in between.")), termo(L("Atraso (lag)", "Lag"), L("Quantos passos para trás se olha.", "How many steps back you look."))],
    [python(L("Calcule a autocorrelação no atraso `k`", "Work out the autocorrelation at lag `k`"), "pegadas.py", """
import numpy as np

def autocorrelacao(serie, k):
    desvio = np.array(serie) - np.mean(serie)
    return np.sum(desvio * desvio) / np.sum(desvio ** 2)
""", [caso(L("No atraso 7, uma série semanal se reconhece", "At lag 7, a weekly series recognises itself"), "import numpy as np\ndef test_semana():\n    serie = np.tile([1, 2, 3, 4, 8, 9, 7], 20)\n    assert autocorrelacao(serie, 7) > 0.9"),
      caso(L("No atraso 3, ela não se reconhece", "At lag 3, it doesn't"), "import numpy as np\ndef test_tres():\n    serie = np.tile([1, 2, 3, 4, 8, 9, 7], 20)\n    assert autocorrelacao(serie, 3) < 0", porque=L("A conta está comparando cada dia com ele mesmo. Compare com o de `k` dias antes.", "The sum compares each day with itself. Compare it with the one `k` days earlier.")),
      caso(L("Bate com a conta à mão", "Matches the sum by hand"), "import numpy as np\ndef test_mao():\n    assert np.isclose(autocorrelacao([1, 2, 3, 4], 1), 0.25)")],
      """
import numpy as np

def autocorrelacao(serie, k):
    desvio = np.array(serie) - np.mean(serie)
    return np.sum(desvio[k:] * desvio[:-k]) / np.sum(desvio ** 2)
""", L("A mesma fatia do MASE: `[k:]` é hoje, `[:-k]` é k dias antes. No statsmodels, `acf(serie, nlags=24)` devolve todas de uma vez.", "The same slice as in MASE: `[k:]` is today, `[:-k]` is k days earlier. In statsmodels, `acf(serie, nlags=24)` returns them all at once."),
      [L("Você precisa de dois pedaços do desvio, deslocados em k.", "You need two pieces of the deviation, shifted by k."), "`desvio[k:] * desvio[:-k]`."]),
     bancada(L("Tire a semana do pão. Qual operação deixa o **menor espalhamento** e menos pegadas?", "Take the week out of the bread. Which operation leaves the **smallest spread** and fewer footprints?"), "pegadas",
        [param("D", L("Diferença de 7 dias (esta sexta menos a passada)", "7-day difference (this Friday minus the last)"), [op(0, "Não", "No"), op(1, "Sim", "Yes")], curto=L("De 7 dias", "7-day")), param("d", L("Diferença de 1 dia", "1-day difference"), [op(0, "Não", "No"), op(1, "Sim", "Yes")], curto=L("De 1 dia", "1-day"))], ["rm", "fora", "dp"],
        [{"D": 0, "d": 1}, {"D": 1, "d": 1}, {"D": 1, "d": 0}],
        L("A diferença de 7 dias derruba o espalhamento de 28 para 6,8. Somar a de 1 dia **piora**: sobe para 9,5, com duas pegadas negativas fortes, nos atrasos 1 e 7. Diferença demais também é erro. A de −0,49 no atraso 7 aparece até com uma diferença só: é a marca que ela deixa, e a letra MA do ciclo, no mundo 7, cuida dela.", "The 7-day difference cuts the spread from 28 to 6.8. Adding the 1-day one makes it **worse**: up to 9.5, with two strong negative footprints, at lags 1 and 7. Too much differencing is an error too. The −0.49 at lag 7 shows up even with a single difference: it's the mark differencing leaves, and the cycle's MA letter, in world 7, takes care of it."),
        [L("O pão tem semana forte e quase nenhuma tendência.", "Bread has a strong week and almost no trend."), L("Experimente a de 7 dias sozinha.", "Try the 7-day one on its own.")],
        metas=[meta(L("Espalhamento abaixo de 7 pães", "Spread under 7 loaves"), "dp", "<=", 7)], graf="pegadas", fixos={"serie": "pao"},
        prever=prever(L("fazer **as duas** diferenças vai…", "taking **both** differences will…"), [L("deixar a série mais calma que com uma só", "make the series calmer than with one"), L("espalhar mais do que com uma só", "spread it more than with one"), L("não mudar nada", "change nothing")], 1, L("Cada diferença soma dois sustos. Se ela não tira um padrão, só acrescenta barulho.", "Each difference adds two jolts together. If it removes no pattern, it only adds noise.")))],
    numero(L("Numa série, cada dia vale **0,8 do anterior** mais um susto. A autocorrelação com ontem é 0,80. Qual é a autocorrelação com **anteontem**, só pelo eco?", "In a series, each day is worth **0.8 of the previous one** plus a jolt. The autocorrelation with yesterday is 0.80. What's the autocorrelation with the **day before yesterday**, from the echo alone?"), 0.64,
        L("0,8 × 0,8 = **0,64**, embora anteontem não tenha efeito direto nenhum. Na ACF aparecem 0,80, 0,64, 0,51… Na PACF, só a primeira haste, e as outras perto de zero. É assim que se reconhece uma memória de um passo só.", "0.8 × 0.8 = **0.64**, even though the day before has no direct effect at all. The ACF shows 0.80, 0.64, 0.51… The PACF, just the first stem, with the rest near zero. That's how you spot a one-step memory."),
        [L("O efeito passa por ontem. Duas passagens de 0,8.", "The effect goes through yesterday. Two passes of 0.8."), "0,8 × 0,8."], tolerancia=0.005, rotulo=L("Autocorrelação", "Autocorrelation")),
    L("ACF que desce devagar pede diferença; pico no ciclo pede diferença sazonal. Pare quando o espalhamento parar de cair.", "A slowly falling ACF asks for differencing; a peak at the cycle asks for seasonal differencing. Stop when the spread stops falling."),
    [escolha(L("A ACF de uma série por hora tem picos em 24, 48 e 72. O que fazer primeiro?", "The ACF of an hourly series peaks at 24, 48 and 72. What comes first?"),
        [(L("Diferença de 1 hora, duas vezes seguidas", "A 1-hour difference, twice in a row"), False, L("Isso não tira o ciclo do dia.", "That doesn't remove the daily cycle.")), (L("Diferença de 24 horas", "A 24-hour difference"), True, L("Compara cada hora com a mesma hora de ontem.", "It compares each hour with the same hour yesterday.")), (L("Nada, pois picos são acaso", "Nothing, since peaks are chance"), False, L("Acaso não volta de 24 em 24.", "Chance doesn't come back every 24."))],
        L("Pico no ciclo: diferença do tamanho do ciclo.", "A peak at the cycle: a difference the size of the cycle."), [L("De quanto em quanto ela volta?", "How often does it come back?"), "24."])]))

M.append(missao("m06c", L("Coincidência de longe parece amizade", "From afar, coincidence looks like friendship"), "raposa",
    L("Descobri um segredo! Quando sobe o preço do queijo, sobe a fila do correio. Correlação de 0,8! Vou tabelar o queijo e acabar com a fila. Podem aplaudir.",
      "I've found a secret! When the price of cheese goes up, so does the queue at the post office. Correlation of 0.8! I'll cap the price of cheese and end the queue. You may applaud."),
    L("Duas séries que **vagam** ou que **crescem** parecem ligadas mesmo sem ter nada a ver. Cada uma tem poucas subidas e descidas longas, e duas ondas longas batem com facilidade. Isso se chama **correlação espúria**.\nPara testar, compare as **mudanças**: quando uma sobe de um mês para o outro, a outra sobe também?\nE cuidado com a caça às pegadas: numa série sem nada, 1 em cada 20 hastes sai da faixa só por acaso.",
      "Two series that **wander** or **grow** look linked even when they have nothing to do with each other. Each has a few long rises and falls, and two long waves match easily. That's called **spurious correlation**.\nTo test it, compare the **changes**: when one rises from one month to the next, does the other rise too?\nAnd mind the footprint hunt: in a series with nothing in it, 1 stem in 20 leaves the band by pure chance."),
    [termo(L("Correlação espúria", "Spurious correlation"), L("Duas séries que andam juntas por acaso ou por uma terceira causa, como o tempo que passa.", "Two series that move together by chance, or through a third cause, such as time passing.")), termo(L("Ruído branco", "White noise"), L("Série sem pegada nenhuma: cada valor é um sorteio novo.", "A series with no footprints: each value is a fresh draw."))],
    [bancada(L("Sorteei **300 pares** de passeios sem ligação entre si. Quantos parecem ligados (correlação acima de 0,5)?", "I drew **300 pairs** of unrelated random walks. How many look linked (correlation above 0.5)?"), "coincidencia",
        [param("olhar", L("O que comparar", "What to compare"), [op("nivel", "Os valores", "The values"), op("mudanca", "As mudanças", "The changes")]), param("n", L("Tamanho de cada série", "Length of each series"), [op(50, "50"), op(200, "200")], ini=50, curto=L("Tamanho", "Length"))], ["enganos", "tipica"],
        [{"olhar": "nivel", "n": 50}, {"olhar": "nivel", "n": 200}, {"olhar": "mudanca", "n": 200}],
        L("Comparando valores, perto de **40%** dos pares parecem amigos, e juntar mais dados não ajuda. Comparando mudanças, nenhum engana.", "Comparing values, close to **40%** of the pairs look like friends, and more data doesn't help. Comparing changes, none of them fools you."),
        [L("Rode os valores com 50 e com 200 pontos.", "Run the values with 50 and with 200 points."), L("Depois rode as mudanças.", "Then run the changes.")],
        cobrir={"olhar": ["nivel", "mudanca"], "n": [50, 200]}, cobrirTx=L("Comparar valores e mudanças, com séries curtas e longas", "Compare values and changes, with short and long series"),
        prever=prever(L("com séries **mais longas**, os enganos nos valores vão…", "with **longer** series, the false links in the values will…"), [L("quase sumir, porque há mais dados", "nearly vanish, because there's more data"), L("continuar tão comuns quanto antes", "stay as common as before"), L("dobrar, porque há mais acaso", "double, because there's more chance")], 1, L("Série que vaga não ganha informação nova com o tempo do jeito que esperamos. Foi assim que muita manchete nasceu.", "A wandering series doesn't gain new information over time the way we expect. Plenty of headlines were born this way."))),
     python(L("Conte quantas pegadas passam do acaso. O limite é `1.96 / √n`, para os dois lados", "Count how many footprints go beyond chance. The limit is `1.96 / √n`, on both sides"), "acaso.py", """
import numpy as np

def fora(serie, atrasos):
    desvio = np.array(serie) - np.mean(serie)
    total = np.sum(desvio ** 2)
    pegadas = [np.sum(desvio[k:] * desvio[:-k]) / total for k in range(1, atrasos + 1)]
    return sum(p > 0.5 for p in pegadas)
""", [caso(L("Série semanal: conta os picos e os vales", "Weekly series: counts peaks and troughs"), "import numpy as np\ndef test_semana():\n    serie = np.tile([1, 2, 3, 4, 8, 9, 7], 20)\n    assert fora(serie, 7) == 7", porque=L("Pegada negativa também é pegada. Compare o valor absoluto com o limite.", "A negative footprint is still a footprint. Compare the absolute value with the limit.")),
      caso(L("Em 100 sorteios puros, sai perto de 1 em 20", "In 100 pure draws, about 1 in 20 gets out"), "import numpy as np\ndef test_ruido():\n    sorteio = np.random.default_rng(3)\n    conta = sum(fora(sorteio.normal(size=300), 20) for _ in range(100))\n    assert 50 < conta < 150", porque=L("O limite depende do tamanho da série: `1.96 / np.sqrt(len(serie))`.", "The limit depends on the length of the series: `1.96 / np.sqrt(len(serie))`."))],
      """
import numpy as np

def fora(serie, atrasos):
    desvio = np.array(serie) - np.mean(serie)
    total = np.sum(desvio ** 2)
    pegadas = [np.sum(desvio[k:] * desvio[:-k]) / total for k in range(1, atrasos + 1)]
    limite = 1.96 / np.sqrt(len(serie))
    return sum(abs(p) > limite for p in pegadas)
""", L("Em 20 hastes de puro sorteio, uma costuma sair da faixa. Uma haste solta no atraso 13 não é descoberta. Um pico no 7, repetido no 14, é.", "In 20 stems of pure chance, one usually leaves the band. A lone stem at lag 13 is no discovery. A peak at 7, repeated at 14, is."),
      [L("Troque o 0,5 pelo limite certo e não esqueça as pegadas negativas.", "Swap 0.5 for the right limit, and don't forget negative footprints."), "`abs(p) > 1.96 / np.sqrt(len(serie))`."])],
    escolha(L("Nos meses quentes, sobem as vendas de sorvete e os afogamentos. Um vereador quer proibir sorvete na praia. O que um bom teste mostraria?", "In hot months, both ice cream sales and drownings go up. A councillor wants to ban ice cream at the beach. What would a good test show?"),
        [(L("Que o sorvete causa afogamento, mas só no verão", "That ice cream causes drowning, but only in summer"), False, L("Falta procurar quem empurra os dois.", "You still need to look for what's pushing both.")),
         (L("Que a correlação está errada e deve dar zero", "That the correlation is wrong and should be zero"), False, L("A conta está certa; a leitura é que não.", "The sum is right; the reading isn't.")),
         (L("Que, entre dias de mesmo calor, a ligação some", "That, among equally hot days, the link vanishes"), True, L("O calor empurra os dois. Tirada a estação, não sobra nada.", "Heat pushes both. With the season removed, nothing is left."))],
        L("Tire tendência e estação dos dois lados antes de falar em ligação. E ligação ainda não é causa.", "Remove trend and season from both sides before talking about a link. And a link still isn't a cause."),
        [L("O que mais sobe no verão?", "What else goes up in summer?"), L("A temperatura. Compare dias com a mesma.", "Temperature. Compare days that share it.")]),
    L("Duas séries que vagam ou crescem parecem ligadas à toa. Compare as mudanças, sem tendência e sem estação.", "Two series that wander or grow look linked for no reason. Compare the changes, with trend and season removed."),
    [escolha(L("Você olha 40 atrasos de uma série sem padrão. Quantas hastes devem sair da faixa só por acaso?", "You look at 40 lags of a patternless series. How many stems should leave the band by chance?"),
        [(L("Nenhuma", "None"), False, L("A faixa de 95% deixa escapar 5%.", "A 95% band lets 5% slip out.")), (L("Umas 2", "About 2"), True, L("1 em cada 20.", "1 in 20.")), (L("Umas 20", "About 20"), False, L("Isso seria metade.", "That would be half."))],
        L("5% de 40 são 2.", "5% of 40 is 2."), [L("Quanto é 5% de 40?", "What's 5% of 40?"), "2."])], desafio=True))

# a série da lenha entra pronta nos casos que a pedem
import json
from pathlib import Path
_y = json.loads((Path(__file__).resolve().parent.parent / "conteudo/series.json").read_text(encoding="utf-8"))["series"]["armazem"]["y"]
for m in M:
    for e in m["etapas"]:
        for c in e.get("casos", []):
            if c["antes"]["pt"] == "HIST": c["antes"] = cod("import numpy as np\nserie = np.array(%s, dtype=float)" % _y)

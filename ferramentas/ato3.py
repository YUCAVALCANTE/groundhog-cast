"""Parte 3, Verão: Chalé ARIMA, Salão Prophet e Prateleiras."""
import json
from pathlib import Path
from conteudo import *
M = []
_S = json.loads((Path(__file__).resolve().parent.parent / "conteudo/series.json").read_text(encoding="utf-8"))["series"]
GENTE = L("pessoas", "people")

# ================= 07 Chalé ARIMA =================
M.append(missao("m07a", L("Três letras na porta do chalé", "Three letters on the lodge door"), "groundhog",
    L("O chalé tem três trancas: AR, I e MA. Parece senha de banco. Não é: cada letra é uma pegada que você já sabe ler. Entre, tem chocolate quente, e a pista de esqui quer saber quanta gente vem.",
      "The lodge has three locks: AR, I and MA. It sounds like a bank password. It isn't: each letter is a footprint you can already read. Come in, there's hot chocolate, and the ski slope wants to know how many people are coming."),
    L("**ARIMA(p, d, q)** junta três ideias:\n- **AR (p):** hoje depende dos p valores anteriores;\n- **I (d):** quantas vezes se tirou a diferença;\n- **MA (q):** hoje corrige parte dos q **erros** anteriores da previsão.\nO **SARIMA** repete as três letras no ciclo: (P, D, Q) com período m.\nPistas: PACF que corta no passo p sugere AR; ACF que corta no passo q sugere MA. Pista não é prova: quem decide é a origem móvel.",
      "**ARIMA(p, d, q)** combines three ideas:\n- **AR (p):** today depends on the p previous values;\n- **I (d):** how many times differencing was applied;\n- **MA (q):** today corrects part of the forecast's q previous **errors**.\n**SARIMA** repeats the three letters at the cycle: (P, D, Q) with period m.\nClues: a PACF that cuts off at step p suggests AR; an ACF that cuts off at step q suggests MA. A clue isn't proof: the rolling origin decides."),
    [termo("AR", L("Autorregressivo: usa os próprios valores passados.", "Autoregressive: uses the series' own past values.")), termo("MA", L("Média móvel dos erros. Não é a média móvel do mundo das Estações: aqui entram os erros de previsão.", "Moving average of errors. Not the moving average from Seasons: here it's the forecast errors that go in.")), termo("SARIMA", L("ARIMA com as mesmas letras aplicadas ao ciclo sazonal.", "ARIMA with the same letters applied to the seasonal cycle.")), termo(L("Resíduo", "Residual"), L("O que sobra depois do modelo: real menos previsto, dentro do passado.", "What's left after the model: actual minus forecast, within the past.")), termo(L("p do resíduo", "Residual p"), L("Nota de um teste que procura padrão no que sobrou. Abaixo de 0,05: sinal de que ainda há padrão lá dentro. De 0,05 para cima: o teste não achou nenhum.", "The score of a test that looks for a pattern in what's left. Below 0.05: a sign that there's still a pattern in there. From 0.05 up: the test found none."))],
    [classificar(L("Que letra cada frase descreve?", "Which letter does each sentence describe?"),
        [("ar", "AR"), ("i", "I"), ("ma", "MA")],
        [(L("Ontem veio muita gente; hoje deve vir mais que o normal", "Lots of people came yesterday; today should be above normal too"), "ar"), (L("Previ 300 e vieram 340; hoje somo uma parte desses 40", "I forecast 300 and 340 came; today I add part of those 40"), "ma"),
         (L("Em vez do total, modelo a mudança desde ontem", "Instead of the total, I model the change since yesterday"), "i"), (L("Hoje = média + 0,6 × (ontem − média)", "Today = mean + 0.6 × (yesterday − mean)"), "ar")],
        L("AR lembra de **valores**, MA lembra de **erros**, I troca o valor pela **mudança**.", "AR remembers **values**, MA remembers **errors**, I swaps the value for the **change**."),
        [L("Procure o que a frase guarda: valor, erro ou mudança.", "Look for what the sentence keeps: a value, an error or a change."), L("“Previ 300 e vieram 340” fala de um erro.", "“I forecast 300 and 340 came” is about an error.")]),
     bancada(L("Ache um modelo da pista que erre até **35 pessoas** e não deixe padrão no resíduo (p de **0,05** ou mais)", "Find a slope model that's off by up to **35 people** and leaves no pattern in the residual (p of **0.05** or more)"), "tabela",
        [param("ordem", "(p, d, q)", [op("100", "(1, 0, 0)"), op("011", "(0, 1, 1)"), op("111", "(1, 1, 1)"), op("201", "(2, 0, 1)")]), param("saz", L("Letras do ciclo", "Cycle letters"), [op("nao", "Sem (ARIMA)", "None (ARIMA)"), op("sim", "(1, 0, 1) de 7 dias (SARIMA)", "(1, 0, 1) over 7 days (SARIMA)")], curto=L("Ciclo", "Cycle"))], ["mae", "maeref", "ljung"],
        [{"ordem": "100", "saz": "nao"}, {"ordem": "011", "saz": "sim"}, {"ordem": "100", "saz": "sim"}],
        L("Sem as letras do ciclo, o teste do resíduo dá p = 0: sobra um fim de semana inteiro lá dentro. Com elas, o padrão some em três dos quatro modelos; no (2, 0, 1) ainda sobra algo (p = 0,02). E o mais simples, (1, 0, 0), erra 31, contra 46 do palpite. Mais letras não ajudaram.", "Without the cycle letters, the residual test gives p = 0: a whole weekend is left inside. With them, the pattern vanishes in three of the four models; in (2, 0, 1) something is still left (p = 0.02). And the simplest, (1, 0, 0), is off by 31, against 46 for the guess. More letters didn't help."),
        [L("Fim de semana lota. Alguma letra precisa saber disso.", "Weekends are packed. Some letter needs to know that."), L("Ligue as letras do ciclo e comece pelo modelo mais simples.", "Turn on the cycle letters and start with the simplest model.")],
        metas=[meta(L("Erro médio de até 35 pessoas", "Average error of up to 35 people"), "mae", "<=", 35), meta(L("Resíduo sem padrão: p de 0,05 ou mais", "Patternless residual: p of 0.05 or more"), "ljung", ">=", .05)], fixos={"tab": "pista", "neve": "nao", "serie": "pista"},
        prever=prever(L("sem as letras do ciclo, onde vai parar o **fim de semana**?", "without the cycle letters, where does the **weekend** end up?"), [L("No resíduo, como um padrão que volta", "In the residual, as a pattern that returns"), L("Na letra I, que tira a diferença", "In the letter I, which takes the difference"), L("Ele some sozinho com o tempo", "It fades away on its own")], 0, L("O que o modelo não explica sobra no resíduo. É lá que se procura o que faltou.", "Whatever the model doesn't explain is left in the residual. That's where you look for what's missing.")),
        contexto=grafico("pista", L("Visitantes da pista de esqui por dia", "Ski slope visitors per day"), ultimos=70))],
    numero(L("Um AR(1): `hoje = 300 + 0,6 × (ontem − 300)`. Ontem vieram **400** pessoas. Quantas o modelo prevê para **depois de amanhã** (três passos à frente de ontem)?", "An AR(1): `today = 300 + 0.6 × (yesterday − 300)`. **400** people came yesterday. How many does the model forecast for the **day after tomorrow** (three steps ahead of yesterday)?"), 321.6,
        L("Hoje: 300 + 60 = 360. Amanhã: 300 + 36 = 336. Depois: 300 + 21,6 = **321,6**. O susto de 100 vai sumindo, e a previsão volta para a média. Todo AR estacionário termina assim.", "Today: 300 + 60 = 360. Tomorrow: 300 + 36 = 336. Then: 300 + 21.6 = **321.6**. The jolt of 100 fades, and the forecast goes back to the mean. Every stationary AR ends this way."),
        [L("Use a previsão de hoje para prever amanhã, e a de amanhã para prever depois.", "Use today's forecast to forecast tomorrow, and tomorrow's for the day after."), L("100 × 0,6 × 0,6 × 0,6 = 21,6 acima da média.", "100 × 0.6 × 0.6 × 0.6 = 21.6 above the mean.")], unidade=GENTE, tolerancia=0.5, rotulo=L("Previsão", "Forecast")),
    L("AR lembra valores, MA lembra erros, I usa mudanças. Comece pelo menor e deixe a origem móvel decidir.", "AR remembers values, MA remembers errors, I uses changes. Start with the smallest and let the rolling origin decide."),
    [escolha(L("Em SARIMA(1,0,0)(1,0,1) com período 7, o que o 7 diz?", "In SARIMA(1,0,0)(1,0,1) with period 7, what does the 7 say?"),
        [(L("Que o modelo olha os últimos sete valores", "That the model looks at the last seven values"), False, L("Isso seria p = 7.", "That would be p = 7.")), (L("Que o ciclo volta a cada sete medidas", "That the cycle returns every 7 points"), True, L("As letras do segundo grupo agem a cada volta.", "The second group's letters act once per turn.")), (L("Que ele prevê sete dias à frente", "That it forecasts seven days ahead"), False, L("O horizonte é você quem pede.", "You choose the horizon."))],
        L("Período do ciclo.", "The cycle's period."), [L("Dias da semana.", "Days of the week."), L("De quanto em quanto volta?", "How often does it return?")])]))

M.append(missao("m07b", L("A neve de amanhã", "Tomorrow's snow"), "alce",
    L("Neve boa enche a pista, qualquer alce sabe. Então ponha a neve no modelo. Só me explique uma coisa: quando você prevê o sábado na segunda-feira, **de onde tirou** a neve do sábado?",
      "Good snow fills the slope, any moose knows that. So put the snow in the model. Just explain one thing: when you forecast Saturday on a Monday, **where did you get** Saturday's snow?"),
    L("**SARIMAX** é o SARIMA com **variáveis externas** (o X, de *exogenous*). O modelo aprende quanto cada centímetro de neve traz de gente e deixa o resto com as letras.\nPara prever, ele pede a neve dos **dias futuros**. Há três situações:\n- futuro **conhecido**: feriado, promoção marcada, preço já decidido;\n- futuro **previsto**: a neve informada pelo boletim, com o erro dele;\n- futuro **desconhecido**: a neve medida no dia. Usar isso no teste é puxar a aba.",
      "**SARIMAX** is SARIMA with **external variables** (the X, for *exogenous*). The model learns how many people each centimetre of snow brings and leaves the rest to the letters.\nTo forecast, it asks for the snow on **future days**. There are three situations:\n- **known** future: a holiday, a scheduled sale, a price already set;\n- **forecast** future: the snow reported by the bulletin, error included;\n- **unknown** future: the snow measured on the day. Using that in a test is pulling the flap."),
    [termo(L("Variável externa (exógena)", "External (exogenous) variable"), L("Informação de fora da série que ajuda a explicá-la: neve, preço, feriado.", "Information from outside the series that helps explain it: snow, price, holiday.")), termo(L("Coeficiente", "Coefficient"), L("Quanto a série muda quando a variável sobe uma unidade, com o resto igual.", "How much the series changes when the variable rises by one unit, all else equal."))],
    [bancada(L("Rode o modelo **sem neve**, com a neve do **boletim** e com a neve **medida no dia**", "Run the model with **no snow**, with the **bulletin's** snow and with the snow **measured on the day**"), "tabela",
        [param("neve", L("Neve usada nos dias previstos", "Snow used for the forecast days"), [op("nao", "Nenhuma", "None"), op("informada", "A do boletim, publicada antes", "The bulletin's, published beforehand"), op("medida", "A medida no próprio dia", "Measured on the day itself")], curto=L("Neve", "Snow"))], ["mae", "maeref", "ganho"],
        [{"neve": "nao"}, {"neve": "informada"}, {"neve": "medida"}],
        L("Sem neve, 31. Com o boletim, 24. Com a neve medida, 15: o número mais bonito da tabela, e o único que **não existe na vida real**. Na segunda-feira, ninguém mediu a neve do sábado. O que você pode prometer é 24.", "No snow: 31. With the bulletin: 24. With the measured snow: 15, the prettiest number in the table and the only one that **doesn't exist in real life**. On Monday, nobody had measured Saturday's snow. What you can promise is 24."),
        [L("Rode as três e desconfie da melhor.", "Run all three and be suspicious of the best."), L("Pergunte de cada uma: eu teria esse número na data da previsão?", "Ask of each: would I have this number on the forecast date?")],
        cobrir={"neve": ["nao", "informada", "medida"]}, cobrirTx=L("Rodar as três", "Run all three"), fixos={"tab": "pista", "ordem": "100", "saz": "sim", "serie": "pista"},
        prever=prever(L("qual delas vai dar o **menor** erro no teste?", "which one will give the **smallest** test error?"), [L("Nenhuma neve: menos dado, menos confusão", "No snow: less data, less confusion"), L("A do boletim, que é feita para prever", "The bulletin's, which is made for forecasting"), L("A medida no próprio dia", "The one measured on the day")], 2, L("Claro: ela conhece o futuro. Erro pequeno não é prova de honestidade.", "Of course: it knows the future. A small error is no proof of honesty."))),
     python(L("Monte o SARIMAX de verdade. Ele treina com a neve **medida** do passado e prevê com a **informada** pelo boletim", "Build the real SARIMAX. It trains on the past's **measured** snow and forecasts with the bulletin's **reported** one"), "pista.py", """
from statsmodels.tsa.statespace.sarimax import SARIMAX

def prever(visitantes, neve, informada):
    «# visitantes e neve: o passado   informada: a neve prevista dos próximos dias|# visitors and snow: the past   reported: the snow forecast for the coming days»
    modelo = SARIMAX(visitantes, order=(1, 0, 0), seasonal_order=(1, 0, 1, 7), trend="c")
    ajuste = modelo.fit(disp=False)
    return ajuste.forecast(len(informada))
""", [caso(L("Prevê um valor para cada dia do boletim", "Forecasts one value per bulletin day"), "def test_dias():\n    assert len(prever(visitantes[:143], neve[:143], informada[143:])) == 7", antes="PISTA"),
      caso(L("Mais neve prevista, mais gente prevista", "More snow forecast, more people forecast"), "def test_neve():\n    pouco = prever(visitantes[:143], neve[:143], informada[143:])\n    muito = prever(visitantes[:143], neve[:143], informada[143:] + 10)\n    assert (muito - pouco).mean() > 40".replace("pouco", "menor").replace("muito", "maior"), antes="PISTA", porque=L("A previsão não mudou com a neve. Passe `exog=` no modelo **e** na previsão.", "The forecast didn't change with the snow. Pass `exog=` to the model **and** to the forecast.")),
      caso(L("Erra menos que repetir a semana passada", "Errs less than repeating last week"), "import numpy as np\ndef test_vence():\n    previsto = prever(visitantes[:143], neve[:143], informada[143:])\n    real = visitantes[143:]\n    assert np.mean(np.abs(previsto - real)) < np.mean(np.abs(visitantes[136:143] - real))", antes="PISTA")],
      """
from statsmodels.tsa.statespace.sarimax import SARIMAX

def prever(visitantes, neve, informada):
    modelo = SARIMAX(visitantes, exog=neve, order=(1, 0, 0), seasonal_order=(1, 0, 1, 7), trend="c")
    ajuste = modelo.fit(disp=False)
    return ajuste.forecast(len(informada), exog=informada)
""", L("Um `exog` no treino e outro na previsão. Se você esquecer o segundo, o statsmodels reclama em vez de inventar a neve, e faz muito bem.", "One `exog` for training and another for forecasting. If you forget the second, statsmodels complains instead of making up the snow, and rightly so."),
      [L("O modelo nem sabe que existe neve. Onde se entrega uma variável externa?", "The model doesn't even know snow exists. Where do you hand in an external variable?"), L("`SARIMAX(..., exog=neve)` e `ajuste.forecast(..., exog=informada)`.", "`SARIMAX(..., exog=neve)` and `ajuste.forecast(..., exog=informada)`.")], pacotes=["statsmodels"],
      contexto=nota(L("Este exercício usa o statsmodels (uns 30 MB na primeira vez) e leva alguns segundos para ajustar.", "This exercise uses statsmodels (about 30 MB the first time) and takes a few seconds to fit.")))],
    multipla(L("Uma rede de cinemas prevê o público da próxima semana, toda segunda. Quais variáveis externas ela **já conhece** na hora?", "A cinema chain forecasts next week's audience every Monday. Which external variables does it **already know** at that point?"),
        [(L("Os filmes que vão estrear na quinta", "The films opening on Thursday"), True), (L("A chuva que vai cair no sábado, medida", "Saturday's rain, as measured"), False, L("Medida, ela só existe no domingo. Na segunda você tem, no máximo, a previsão do tempo.", "Measured, it only exists on Sunday. On Monday the most you have is the weather forecast.")), (L("O preço do ingresso da próxima semana", "Next week's ticket price"), True), (L("As notas que o público dará aos filmes novos", "The ratings audiences will give the new films"), False, L("Ninguém viu os filmes ainda. Essa nota nasce depois da estreia.", "Nobody has seen the films yet. That rating is born after opening day.")), (L("Se há feriado na próxima semana", "Whether there's a holiday next week"), True)],
        L("Estreia, preço e feriado estão na agenda. A chuva pode entrar como **previsão** do tempo; medida, só no domingo.", "Openings, price and holidays are in the diary. Rain can come in as a weather **forecast**; as a measurement, only on Sunday."),
        [L("Está na agenda ou ainda vai acontecer?", "Is it in the diary, or is it still to happen?"), L("Duas delas só existem **depois** do dia: uma sai do pluviômetro, a outra sai da cabeça do público.", "Two of them only exist **after** the day: one comes from the rain gauge, the other from the audience's head.")]),
    L("Variável externa só ajuda se o valor futuro dela existir na data da previsão. Teste com o que você teria.", "An external variable only helps if its future value exists on the forecast date. Test with what you'd have."),
    [escolha(L("O coeficiente da neve deu 9. Ele quer dizer que…", "The snow coefficient came to 9. It means that…"),
        [(L("nevou em média 9 cm", "it snowed 9 cm on average"), False, L("Coeficiente não é média da variável.", "A coefficient isn't the variable's average.")), (L("9% das visitas vêm da neve", "9% of visits come from snow"), False, L("Ele não é porcentagem.", "It isn't a percentage.")), (L("cada cm a mais traz perto de 9 pessoas", "each extra cm brings about 9 people"), True, L("Com o resto igual.", "All else equal."))],
        L("Mudança na série por unidade da variável.", "Change in the series per unit of the variable."), [L("Visitantes por centímetro.", "Visitors per centimetre."), L("Um cm a mais, quantas pessoas a mais?", "One more cm, how many more people?")])]))

M.append(missao("m07c", L("O que sobrou no prato", "What's left on the plate"), "raposa",
    L("Apertei um botão chamado “automático” e ele testou quarenta modelos em meu nome. Escolheu um com cinco letras e dois acentos. Está pronto, certo? É automático!",
      "I pressed a button called “automatic” and it tried forty models on my behalf. It picked one with five letters and two hats. It's ready, right? It's automatic!"),
    L("A escolha automática (**AutoARIMA**) tenta várias ordens e fica com a de menor **AIC**, uma nota que premia o ajuste e cobra por cada letra a mais. Economiza tempo, mas não dispensa você:\n- o AIC compara modelos na **mesma** série e com a **mesma** diferença (d e D iguais);\n- ele olha um passo à frente, **dentro** do passado;\n- o **resíduo** ainda precisa ser conferido: média perto de zero e sem pegadas;\n- quem decide a entrega é a origem móvel, contra a referência.",
      "Automatic selection (**AutoARIMA**) tries several orders and keeps the one with the lowest **AIC**, a score that rewards fit and charges for each extra letter. It saves time, but it doesn't replace you:\n- AIC compares models on the **same** series with the **same** differencing (equal d and D);\n- it looks one step ahead, **inside** the past;\n- the **residual** still needs checking: mean near zero and no footprints;\n- what decides delivery is the rolling origin, against the baseline."),
    [termo("AIC", L("Critério de informação de Akaike. Quanto menor, melhor o equilíbrio entre ajuste e número de parâmetros.", "Akaike information criterion. Lower means a better balance between fit and number of parameters.")), termo(L("Resíduo", "Residual"), L("O real menos o que o modelo disse, um passo à frente.", "Actual minus what the model said, one step ahead.")), termo("Ljung-Box", L("Teste que junta várias pegadas do resíduo. p baixo: ainda há padrão.", "A test that pools several residual footprints. Low p: there's still a pattern."))],
    [escolha(L("Veja o resíduo deste modelo escolhido pelo botão. O que falta?", "Look at the residual of this model picked by the button. What's missing?"),
        [(L("Nada: a média do resíduo é zero, e isso basta", "Nothing: the residual's mean is zero, and that's enough"), False, L("Média zero com forma clara ainda é padrão.", "Zero mean with a clear shape is still a pattern.")),
         (L("Uma letra de ciclo: ele erra igual a cada sete dias", "A cycle letter: it errs the same way every seven days"), True, L("Sobe todo sábado, cai toda segunda. Dá para prever o erro, então ele não devia estar aí.", "Up every Saturday, down every Monday. You can predict the error, so it shouldn't be there.")),
         (L("Mais uma diferença de um dia, para acalmar a série", "One more one-day difference, to calm the series down"), False, L("O problema volta de 7 em 7, e não de 1 em 1.", "The problem returns every 7, not every 1."))],
        L("Se você consegue prever o erro do modelo, o modelo ainda não acabou.", "If you can predict the model's error, the model isn't finished."),
        [L("Conte os dias entre um pico e outro.", "Count the days between one peak and the next."), L("Sete.", "Seven.")],
        contexto=desenho([-22, -18, -25, -12, 14, 38, 27, -20, -24, -17, -9, 10, 41, 22, -26, -15, -21, -14, 18, 35, 30, -19, -22, -20, -8, 12, 44, 21], L("Resíduo do modelo: real menos previsto", "Model residual: actual minus forecast"), GENTE, "2026-03-02")),
     python(L("Escreva `aprovado`: a média do resíduo perto de zero **e** nenhuma pegada forte do 1 ao 7", "Write `approved`: the residual's mean near zero **and** no strong footprint from 1 to 7"), "residuo.py", """
import numpy as np

def autocorrelacao(serie, k):
    desvio = serie - serie.mean()
    return np.sum(desvio[k:] * desvio[:-k]) / np.sum(desvio ** 2)

def aprovado(residuo):
    residuo = np.array(residuo, dtype=float)
    limite = 2.6 / np.sqrt(len(residuo))
    return True
""", [caso(L("Aprova um sorteio puro", "Approves a pure draw"), "import numpy as np\ndef test_bom():\n    assert aprovado(np.random.default_rng(3).normal(size=300))"),
      caso(L("Reprova quem erra sempre para o mesmo lado", "Rejects one that always errs the same way"), "import numpy as np\ndef test_vies():\n    assert not aprovado(np.random.default_rng(3).normal(size=300) + 2)", porque=L("A média do resíduo é 2, com espalhamento 1. Compare a média com `limite * residuo.std()`.", "The residual's mean is 2, with a spread of 1. Compare the mean with `limit * residual.std()`.")),
      caso(L("Reprova quem deixou a semana para trás", "Rejects one that left the week behind"), "import numpy as np\ndef test_semana():\n    assert not aprovado(np.random.default_rng(3).normal(size=300) + np.tile([0, 0, 0, 0, 0, 3, 0], 43)[:300] - 3 / 7)", porque=L("Há uma pegada forte no atraso 7. Percorra os atrasos de 1 a 7.", "There's a strong footprint at lag 7. Go through lags 1 to 7."))],
      """
import numpy as np

def autocorrelacao(serie, k):
    desvio = serie - serie.mean()
    return np.sum(desvio[k:] * desvio[:-k]) / np.sum(desvio ** 2)

def aprovado(residuo):
    residuo = np.array(residuo, dtype=float)
    limite = 2.6 / np.sqrt(len(residuo))
    if abs(residuo.mean()) > limite * residuo.std():
        return False
    return all(abs(autocorrelacao(residuo, k)) < limite for k in range(1, 8))
""", L("O limite é 2,6 e não 1,96 porque olhamos várias hastes de uma vez, e uma sempre tenta escapar. O Ljung-Box faz isso com mais cuidado: `acorr_ljungbox(residuo, lags=[14], model_df=3)`. O `model_df` é o número de letras ajustadas (p + q + P + Q): cada uma gasta um pouco da prova.", "The limit is 2.6, not 1.96, because we look at several stems at once, and one always tries to slip away. Ljung-Box does this more carefully: `acorr_ljungbox(residuo, lags=[14], model_df=3)`. `model_df` is the number of fitted letters (p + q + P + Q): each one uses up a bit of the evidence."),
      [L("Duas perguntas: a média está longe de zero? Alguma pegada passa do limite?", "Two questions: is the mean far from zero? Does any footprint pass the limit?"), L("`abs(residuo.mean()) > limite * residuo.std()` e um `all(...)` com os sete atrasos.", "`abs(residuo.mean()) > limite * residuo.std()` and an `all(...)` over the seven lags.")])],
    escolha(L("Para prever passagens de ônibus 14 dias à frente, há três candidatos, avaliados nas mesmas datas. Qual você entrega?", "To forecast bus tickets 14 days ahead, there are three candidates, scored on the same dates. Which one do you deliver?"),
        [(L("SARIMA(2,1,2): o botão automático preferiu este", "SARIMA(2,1,2): the automatic button preferred this one"), False, L("Menor AIC, mas no horizonte da decisão erra mais que o outro.", "Lowest AIC, but at the decision's horizon it errs more than the other.")),
         (L("SARIMA(1,1,1): erra menos a 14 dias e tem resíduo limpo", "SARIMA(1,1,1): errs less at 14 days and has a clean residual"), True, L("O teste no horizonte da decisão pesa mais que uma nota de dentro do passado.", "A test at the decision's horizon outweighs a score from inside the past.")),
         (L("ARIMA(5,1,0): mais letras, logo vê mais coisa", "ARIMA(5,1,0): more letters, so it sees more"), False, L("Resíduo com padrão e erro pior que o da referência.", "A patterned residual and an error worse than the baseline's."))],
        L("AIC para encurtar a lista; origem móvel para escolher; resíduo para confirmar.", "AIC to shorten the list; rolling origin to choose; residual to confirm."),
        [L("Qual coluna imita a decisão de verdade?", "Which column mimics the real decision?"), L("O erro a 14 dias.", "The 14-day error.")],
        contexto=tabela([L("Modelo", "Model"), "AIC", L("Erro a 14 dias", "14-day error"), L("Resíduo (p)", "Residual (p)")], [["SARIMA(2,1,2)", 1902, 61, L("0,31", "0.31")], ["SARIMA(1,1,1)", 1907, 54, L("0,24", "0.24")], ["ARIMA(5,1,0)", 1961, 79, L("0,00", "0.00")], [L("Repetir a semana", "Repeat the week"), "", 66, ""]], L("Todos com a mesma diferença", "All with the same differencing"))),
    L("O automático encurta a lista. Você confere o resíduo e deixa a origem móvel escolher.", "Automatic selection shortens the list. You check the residual and let the rolling origin choose."),
    [escolha(L("O Ljung-Box do resíduo deu p = 0,001. O que isso sugere?", "The residual's Ljung-Box gave p = 0.001. What does that suggest?"),
        [(L("O modelo está ótimo, com erro de 0,1%", "The model is great, with a 0.1% error"), False, L("p não é erro da previsão.", "p isn't the forecast error.")), (L("Ainda há padrão no resíduo", "The residual still has a pattern"), True, L("Um resíduo sem padrão raramente daria isso.", "A patternless residual would rarely give this.")), (L("O resíduo é puro sorteio", "The residual is a pure draw"), False, L("É o contrário.", "It's the opposite."))],
        L("p baixo: falta alguma coisa no modelo.", "Low p: something is missing from the model."), [L("A hipótese do teste é “sem padrão”.", "The test's hypothesis is “no pattern”."), L("p baixo derruba essa hipótese.", "A low p knocks that down.")])], desafio=True))

# ================= 08 Salão Prophet =================
M.append(missao("m08a", L("Somar curvas até parecer o ano", "Adding curves until it looks like the year"), "groundhog",
    L("No salão há um órgão de papel. Cada lingueta levanta uma onda: uma longa, duas médias, três curtas. Puxando as certas, a soma fica com a cara do ano inteiro. O Prophet toca assim. Vamos montar um pequeno, para ver por dentro.",
      "In the hall there's a paper organ. Each pull-tab raises a wave: one long, two medium, three short. Pull the right ones and their sum looks like the whole year. That's how Prophet plays. Let's build a small one to see inside."),
    L("O **Prophet**, biblioteca aberta da Meta (a empresa do Facebook), não lembra de ontem. Ele ajusta uma **soma de curvas** ao calendário:\n- **tendência** em retas que podem dobrar em datas de **quebra**;\n- **estações** feitas de ondas de seno e cosseno (séries de Fourier);\n- **feriados**, cada um com o seu empurrão.\nAqui você monta uma versão **didática** da mesma ideia, com mínimos quadrados. O Prophet de verdade usa estatística bayesiana e segura as quebras para não exagerar. Os resultados dele no jogo foram calculados antes, com a versão 1.6.0.",
      "**Prophet**, an open library from Meta (Facebook's company), doesn't remember yesterday. It fits a **sum of curves** to the calendar:\n- a **trend** of straight lines that may bend at **break** dates;\n- **seasons** made of sine and cosine waves (Fourier series);\n- **holidays**, each with its own push.\nHere you build a **teaching** version of the same idea, with least squares. The real Prophet uses Bayesian statistics and holds the breaks back so they don't overdo it. Its results in the game were computed beforehand, with version 1.6.0."),
    [termo("Prophet", L("Biblioteca de previsão da Meta, de código aberto: tendência com quebras, estações e feriados.", "Meta's open-source forecasting library: trend with breaks, seasons and holidays.")), termo("Fourier", L("Somar senos e cossenos de tamanhos diferentes para desenhar qualquer forma que se repete.", "Adding sines and cosines of different sizes to draw any repeating shape.")), termo(L("Quebra (changepoint)", "Changepoint"), L("Data em que a tendência muda de inclinação.", "A date when the trend changes slope."))],
    [python(L("Monte as colunas: constante, reta, uma **quebra** e uma volta de seno e cosseno por ano", "Build the columns: constant, straight line, one **break** and one sine and cosine turn per year"), "curvas.py", """
import numpy as np

def curvas(dias, quebra):
    «# dias: 0, 1, 2...   quebra: o dia em que a inclinação muda|# days: 0, 1, 2...   break_point: the day the slope changes»
    dias = np.array(dias, dtype=float)
    volta = 2 * np.pi * dias / 365.25
    return np.column_stack([
        np.ones(len(dias)),
        dias,
        np.zeros(len(dias)),
        np.sin(volta),
        np.cos(volta),
    ])
""", [caso(L("Antes da quebra, a terceira coluna é zero", "Before the break, the third column is zero"), "import numpy as np\ndef test_antes():\n    assert np.allclose(curvas([0, 50, 100], 100)[:, 2], 0)"),
      caso(L("Depois dela, conta os dias desde a quebra", "After it, it counts days since the break"), "import numpy as np\ndef test_depois():\n    assert np.allclose(curvas([90, 110, 150], 100)[:, 2], [0, 10, 50])", porque=L("A coluna da quebra está toda em zero. Ela deve valer `dias - quebra`, mas só depois da quebra.", "The break column is all zeros. It should be `days - break_point`, but only after the break.")),
      caso(L("Reconstrói uma série que dobrou no dia 200", "Rebuilds a series that bent on day 200"), "import numpy as np\ndef test_ajuste():\n    dias = np.arange(400)\n    serie = 50 + 0.2 * dias - 0.5 * np.maximum(0, dias - 200) + 8 * np.sin(2 * np.pi * dias / 365.25)\n    X = curvas(dias, 200)\n    assert np.allclose(X @ np.linalg.lstsq(X, serie, rcond=None)[0], serie)")],
      """
import numpy as np

def curvas(dias, quebra):
    dias = np.array(dias, dtype=float)
    volta = 2 * np.pi * dias / 365.25
    return np.column_stack([
        np.ones(len(dias)),
        dias,
        np.maximum(0, dias - quebra),
        np.sin(volta),
        np.cos(volta),
    ])
""", L("Com cinco colunas e `np.linalg.lstsq` você tem um Prophet de brinquedo. O de verdade espalha 25 quebras possíveis pelos primeiros 80% da série e só usa as que os dados pedem.", "With five columns and `np.linalg.lstsq` you have a toy Prophet. The real one scatters 25 possible breaks over the first 80% of the series and only uses the ones the data ask for."),
      [L("Antes da quebra, nada. Depois, cresce um por dia.", "Before the break, nothing. After it, it grows by one a day."), "`np.maximum(0, dias - quebra)`."]),
     bancada(L("No Prophet real, `changepoint_prior_scale` diz quanto a tendência pode dobrar. Ache um valor que erre até **23**", "In the real Prophet, `changepoint_prior_scale` sets how much the trend may bend. Find a value that's off by up to **23**"), "tabela",
        [param("cps", "changepoint_prior_scale", [op(.001, "0,001 (quase reta)", "0.001 (nearly straight)"), op(.05, "0,05 (padrão)", "0.05 (default)"), op(.5, "0,5 (bem solta)", "0.5 (very loose)")], curto=L("Folga", "Looseness"))], ["mae", "maeref", "ganho"],
        [{"cps": .001}, {"cps": .05}, {"cps": .5}],
        L("Dura demais, a tendência não viu que o mercado parou de crescer em 2024: erro de 60, pior que o palpite (39). Com 0,05 ou 0,5, cai para 22. O padrão costuma ser um bom começo.", "Too stiff, the trend missed that the market stopped growing in 2024: an error of 60, worse than the guess (39). At 0.05 or 0.5, it drops to 22. The default is usually a good start."),
        [L("Olhe o gráfico: a série cresce do mesmo jeito até o fim?", "Look at the chart: does the series grow the same way to the end?"), L("Ela muda de rumo em 2024. Dê folga para dobrar.", "It changes course in 2024. Give it room to bend.")],
        metas=[meta(L("Erro médio de até 23 vendas", "Average error of up to 23 sales"), "mae", "<=", 23)], cobrir={"cps": [.001, .05]}, cobrirTx=L("Comparar a tendência dura com a padrão", "Compare the stiff trend with the default"), fixos={"tab": "mercado", "modelo": "psoma", "fer": "nao", "serie": "mercado"},
        contexto=grafico("mercado", L("Vendas do mercado por dia, de 2022 a 2025", "Market sales per day, 2022 to 2025")))],
    escolha(L("Um site mudou de preço em março e a venda passou a cair. O modelo ainda prevê subida em junho. Qual é a causa mais provável?", "A website changed its price in March and sales started falling. The model still forecasts a rise in June. What's the likeliest cause?"),
        [(L("A tendência está presa à reta antiga e não pôde dobrar", "The trend is stuck on the old line and couldn't bend"), True, L("Solte as quebras, ou marque a data da mudança você mesmo.", "Loosen the breaks, or mark the date of the change yourself.")),
         (L("A estação anual está com ondas de mais", "The yearly season has too many waves"), False, L("Onda que se repete não explica uma queda que fica.", "A repeating wave doesn't explain a lasting fall.")),
         (L("Faltam feriados de março na lista", "March holidays are missing from the list"), False, L("Feriado empurra um dia, e não três meses.", "A holiday pushes one day, not three months."))],
        L("No Prophet, você também pode informar a data: `changepoints=['2026-03-10']`. Atenção: a sua lista **substitui** as 25 quebras automáticas. E elas só cobrem os primeiros 80% da série: mudança recente pede `changepoint_range=0.95`.", "In Prophet you can also give the date: `changepoints=['2026-03-10']`. Careful: your list **replaces** the 25 automatic breaks. And those only cover the first 80% of the series: a recent change needs `changepoint_range=0.95`."),
        [L("O que mudou em março: um dia, a forma do ano ou o rumo?", "What changed in March: one day, the yearly shape or the direction?"), L("O rumo.", "The direction.")]),
    L("Prophet soma tendência com quebras, estações em ondas e feriados. Ele ajusta curvas ao calendário e não lembra de ontem.", "Prophet adds a trend with breaks, wavy seasons and holidays. It fits curves to the calendar and doesn't remember yesterday."),
    [escolha(L("Por que o Prophet aceita bem uma série com dias faltando?", "Why does Prophet cope well with missing days?"),
        [(L("Porque preenche os buracos com a média", "Because it fills gaps with the average"), False, L("Ele não preenche nada.", "It fills nothing in.")), (L("Porque ajusta curvas às datas que existem", "It fits curves to the dates that exist"), True, L("Sem ontem na conta, ontem pode faltar.", "With no yesterday in the sum, yesterday may be missing.")), (L("Porque apaga as semanas incompletas", "Because it deletes incomplete weeks"), False, L("Também não.", "Not that either."))],
        L("Ele usa a data, e não o valor anterior.", "It uses the date, not the previous value."), [L("O modelo precisa do valor de ontem?", "Does the model need yesterday's value?"), L("Não.", "No.")])]))

M.append(missao("m08b", L("O feriado que muda de lugar", "The holiday that moves around"), "raposa",
    L("Ano passado o Carnaval foi em março. Este ano, em fevereiro. Alguém está mexendo nas datas só para me irritar! Exijo que a Páscoa compareça ao meu gabinete.",
      "Last year Carnival was in March. This year, in February. Someone is moving the dates just to annoy me! I demand that Easter report to my office."),
    L("Feriado **móvel** engana a estação: ela espera o pico no mesmo lugar e erra duas vezes, onde ele estava e onde ele foi.\nA saída é dar ao modelo uma **lista de datas**, passadas **e** futuras, com uma janela em volta: o movimento do Carnaval começa no sábado, e o da Páscoa, na quinta-feira.\nConta útil: **terça de Carnaval = domingo de Páscoa − 47 dias**. Promoção entra do mesmo jeito, desde que a data já esteja decidida.",
      "A **moving** holiday fools the season: it expects the peak in the same place and errs twice, where it was and where it went.\nThe way out is to give the model a **list of dates**, past **and** future, with a window around each: Carnival's rush starts on Saturday, and Easter's on Thursday.\nHandy sum: **Carnival Tuesday = Easter Sunday − 47 days**. Sales days go in the same way, as long as the date is already decided."),
    [termo(L("Feriado móvel", "Moving holiday"), L("Feriado que muda de data a cada ano: Páscoa, Carnaval, Corpus Christi.", "A holiday whose date changes each year: Easter, Carnival, Corpus Christi.")), termo(L("Janela do feriado", "Holiday window"), L("Os dias antes e depois que também mudam. No Prophet: `lower_window` e `upper_window`.", "The days before and after that change too. In Prophet: `lower_window` and `upper_window`."))],
    [python(L("Escreva `carnaval`: recebe o domingo de Páscoa e devolve os **cinco dias** do efeito, de sábado a quarta-feira de Cinzas", "Write `carnival`: it takes Easter Sunday and returns the **five days** of the effect, from Saturday to Ash Wednesday"), "feriados.py", """
from datetime import date, timedelta

def carnaval(pascoa):
    terca = pascoa - timedelta(days=47)
    return [terca]
""".replace("terca", "dia"), [caso(L("Em 2025, de 1º a 5 de março", "In 2025, from 1 to 5 March"), "from datetime import date\ndef test_2025():\n    assert carnaval(date(2025, 4, 20)) == [date(2025, 3, d) for d in (1, 2, 3, 4, 5)]", porque=L("A terça está certa (4 de março). Falta a janela: três dias antes e um depois.", "The Tuesday is right (4 March). The window is missing: three days before and one after.")),
      caso(L("Em 2026, cruza de 14 a 18 de fevereiro", "In 2026, it runs from 14 to 18 February"), "from datetime import date\ndef test_2026():\n    assert carnaval(date(2026, 4, 5)) == [date(2026, 2, d) for d in (14, 15, 16, 17, 18)]")],
      """
from datetime import date, timedelta

def carnaval(pascoa):
    dia = pascoa - timedelta(days=47)
    return [dia + timedelta(days=k) for k in range(-3, 2)]
""", L("No Prophet, isso vira uma linha por ano com `lower_window=-3` e `upper_window=1`. Ele estima um empurrão separado para cada dia da janela: o sábado enche, a quarta esvazia.", "In Prophet this becomes one row per year with `lower_window=-3` and `upper_window=1`. It estimates a separate push for each day in the window: Saturday fills up, Wednesday empties."),
      [L("Sábado é três dias antes da terça. Quarta é um depois.", "Saturday is three days before Tuesday. Wednesday is one after."), L("`range(-3, 2)` dá −3, −2, −1, 0 e 1.", "`range(-3, 2)` gives −3, −2, −1, 0 and 1.")]),
     bancada(L("Prophet real, mesmas 12 datas de corte. Quanto vale a **lista de feriados e promoções**? Chegue a **20 ou menos** nos dias especiais", "The real Prophet, same 12 cut dates. What's the **list of holidays and sales** worth? Get to **20 or less** on special days"), "tabela",
        [param("fer", L("Feriados e promoções", "Holidays and sales"), [op("nao", "Sem lista", "No list"), op("sim", "Com a lista de datas", "With the list of dates")], curto=L("Lista", "List")), param("modelo", L("A estação", "The season"), [op("psoma", "Soma", "Adds"), op("pvezes", "Multiplica", "Multiplies")])], ["mae", "maeesp", "maeref"],
        [{"fer": "nao", "modelo": "psoma"}, {"fer": "sim", "modelo": "psoma"}],
        L("Nos dias especiais, o erro cai de 134 para 18. Na média de todos os dias, de 22 para 15. Foi a **lista** que fez isso, e não o nome do modelo: sem ela, o Prophet se perde no Carnaval como qualquer um.", "On special days, the error drops from 134 to 18. Averaged over all days, from 22 to 15. It was the **list** that did it, not the model's name: without it, Prophet gets lost at Carnival like anyone else."),
        [L("Veja a coluna dos dias especiais.", "Look at the special days column."), L("Dê a lista ao modelo.", "Give the model the list.")],
        metas=[meta(L("Erro de até 20 nos dias especiais", "Error of up to 20 on special days"), "maeesp", "<=", 20)], cobrir={"fer": ["nao", "sim"]}, cobrirTx=L("Rodar sem e com a lista", "Run without and with the list"), fixos={"tab": "mercado", "cps": .05, "serie": "mercado"},
        prever=prever(L("sem a lista, o erro nos dias especiais será…", "without the list, the error on special days will be…"), [L("parecido com o dos outros dias", "similar to other days"), L("umas seis vezes o da média geral", "about six times the overall average"), L("zero, porque a estação anual já cobre", "zero, because the yearly season covers it")], 1, L("O Carnaval de 2025 caiu quase três semanas depois do de 2024. A estação anual procurou a festa na data errada.", "Carnival 2025 fell almost three weeks later than in 2024. The yearly season looked for the party on the wrong date.")))],
    escolha(L("Você entrega a previsão de **2027** com a lista de feriados só até 2026. O que o modelo vai fazer no próximo Carnaval?", "You deliver the forecast for **2027** with a holiday list that stops in 2026. What will the model do next Carnival?"),
        [(L("Calcular a data sozinho a partir dos anos anteriores", "Work out the date itself from previous years"), False, L("Ele não sabe fazer a conta da Páscoa.", "It can't do the Easter sum.")),
         (L("Tratar como dia comum, sem nenhum aviso", "Treat it as an ordinary day, with no warning"), True, L("Ele aprendeu o efeito, mas ninguém disse quando será.", "It learned the effect, but nobody told it when.")),
         (L("Parar com um erro, pedindo as datas que faltam", "Stop with an error, asking for the missing dates"), False, L("Seria ótimo, mas ele segue em silêncio.", "That would be great, but it carries on silently."))],
        L("Lista de feriado precisa cobrir o futuro inteiro da previsão. Ponha isso na conferência de toda entrega.", "A holiday list must cover the forecast's whole future. Put that on every delivery checklist."),
        [L("O modelo conhece o efeito. Conhece a data?", "The model knows the effect. Does it know the date?"), L("Não. E também não reclama.", "No. And it doesn't complain either.")]),
    L("Feriado móvel e promoção entram como lista de datas, com janela, e a lista precisa chegar ao futuro.", "Moving holidays and sales go in as a list of dates, with a window, and the list must reach into the future."),
    [escolha(L("Páscoa em 28 de março de 2027. Quando é a terça de Carnaval?", "Easter is on 28 March 2027. When is Carnival Tuesday?"),
        [(L("9 de fevereiro", "9 February"), True, L("28 de março menos 47 dias.", "28 March minus 47 days.")), (L("16 de fevereiro", "16 February"), False, L("São 40 dias antes.", "That's 40 days before.")), (L("2 de março", "2 March"), False, L("São 26 dias antes.", "That's 26 days before."))],
        L("28 dias até 28 de fevereiro, e mais 19.", "28 days back to 28 February, and 19 more."), [L("Volte 28 dias: 28 de fevereiro.", "Go back 28 days: 28 February."), L("Faltam 19.", "19 to go.")])]))

M.append(missao("m08c", L("Uma corrida com a mesma largada", "A race with one starting line"), "raposa",
    L("Li numa revista que o Prophet é o melhor. Li em outra que é o pior. As duas com foto colorida! Groundhog, organize uma corrida. Uma corrida **justa**, desta vez.",
      "I read in one magazine that Prophet is the best. I read in another that it's the worst. Both with colour photos! Groundhog, organise a race. A **fair** race, this time."),
    L("Comparação justa tem regra escrita antes da largada:\n1. as **mesmas datas** de corte e o mesmo horizonte;\n2. a **mesma medida**;\n3. a **mesma informação**: se um recebe a lista de feriados, diga isso;\n4. a **referência** corre junto;\n5. cada um com um ajuste razoável, e não um ajustado a noite toda contra outro no padrão.\nE o resultado vale para **esta** série. O Prophet brilha com calendário forte e feriados; perde em séries curtas, ou quando o passado recente manda.",
      "A fair comparison has rules written before the start:\n1. the **same cut dates** and the same horizon;\n2. the **same measure**;\n3. the **same information**: if one gets the holiday list, say so;\n4. the **baseline** runs too;\n5. each with reasonable tuning, not one tuned all night against another on defaults.\nAnd the result holds for **this** series. Prophet shines with a strong calendar and holidays; it loses on short series, or when the recent past rules."),
    [termo(L("Comparação justa", "Fair comparison"), L("Mesmas datas, mesmo horizonte, mesma medida, mesma informação e a referência junto.", "Same dates, same horizon, same measure, same information, baseline included."))],
    [bancada(L("Ponha os quatro na mesma pista: 12 datas, 30 dias à frente", "Put all four on the same track: 12 dates, 30 days ahead"), "tabela",
        [param("modelo", L("Quem corre", "Who's running"), [op("ref", "Repetir a semana", "Repeat the week"), op("ano", "Repetir o ano passado", "Repeat last year"), op("hw", "Holt-Winters amortecido", "Damped Holt-Winters"), op("psoma", "Prophet 1.6.0")], curto=L("Modelo", "Model")), param("fer", L("Lista de feriados (só o Prophet usa)", "Holiday list (only Prophet uses it)"), [op("nao", "Sem", "Without"), op("sim", "Com", "With")], ini="nao", curto=L("Feriados", "Holidays"))], ["mae", "maeesp", "ganho"],
        [{"modelo": "ref", "fer": "nao"}, {"modelo": "hw", "fer": "nao"}, {"modelo": "psoma", "fer": "nao"}, {"modelo": "psoma", "fer": "sim"}],
        L("Palpite 39, Holt-Winters 26, Prophet sem feriados 22, com feriados 15. Dos 11 pontos entre o Holt-Winters e o campeão, **7 vieram da lista**, e 4 da troca de método. Nem esses 4 são justos: o Prophet recebeu também a época do ano, e este Holt-Winters só conhece a semana. Um SARIMAX com a mesma lista e a mesma época entraria na briga.", "Guess 39, Holt-Winters 26, Prophet without holidays 22, with holidays 15. Of the 11 points between Holt-Winters and the champion, **7 came from the list**, and 4 from switching method. Even those 4 aren't quite fair: Prophet was also given the time of year, and this Holt-Winters only knows the week. A SARIMAX with the same list and the same season would be in the running."),
        [L("Rode o Prophet duas vezes: sem e com a lista.", "Run Prophet twice: without and with the list."), L("Compare Holt-Winters com Prophet **sem** lista: essa é a diferença entre os métodos.", "Compare Holt-Winters with Prophet **without** the list: that's the difference between methods.")],
        cobrir={"modelo": ["ref", "hw", "psoma"], "fer": ["nao", "sim"]}, cobrirTx=L("Rodar a referência, o Holt-Winters e o Prophet sem e com feriados", "Run the baseline, Holt-Winters and Prophet without and with holidays"), metas=[meta(L("Terminar com um erro de até 16", "Finish with an error of up to 16"), "mae", "<=", 16)], fixos={"tab": "mercado", "cps": .05, "serie": "mercado"}, graf="barras:mae"),
     multipla(L("Um artigo diz: “o nosso modelo vence o Prophet por 20%”. O que tornaria essa comparação **injusta**?", "An article says: “our model beats Prophet by 20%”. What would make that comparison **unfair**?"),
        [(L("O Prophet rodou no padrão, e o deles foi ajustado 200 vezes", "Prophet ran on defaults, and theirs was tuned 200 times"), True), (L("Cada um foi testado em datas diferentes", "Each was tested on different dates"), True), (L("Os dois foram comparados com a referência sazonal", "Both were compared with the seasonal baseline"), False, L("Isso é justo, e até necessário: a mesma régua para os dois.", "That's fair, even necessary: the same yardstick for both.")), (L("Só o deles recebeu os dados de promoção", "Only theirs was given the promotion data"), True), (L("O teste usou doze datas de corte", "The test used twelve cut dates"), False, L("Doze datas deixam o teste mais firme, e valem igual para os dois.", "Twelve dates make the test sturdier, and they apply equally to both."))],
        L("Mostrar a referência e usar várias datas são sinais bons. As outras três dão vantagem a um dos lados.", "Showing the baseline and using several dates are good signs. The other three tilt the race."),
        [L("Procure o que um teve e o outro não.", "Look for what one had and the other didn't."), L("Pergunte o mesmo de cada frase: isso valeu para os **dois** lados? Compare ajuste, datas e dados.", "Ask the same of each sentence: did that apply to **both** sides? Compare tuning, dates and data.")])],
    escolha(L("Uma cafeteria abriu há **quatro meses** e muda de cardápio toda semana. O sócio quer Prophet “porque o mercado usou”. Qual é a sua resposta?", "A coffee shop opened **four months** ago and changes its menu every week. The partner wants Prophet “because the market used it”. What's your answer?"),
        [(L("Sim: o que venceu no mercado vence na cafeteria", "Yes: what won at the market wins at the coffee shop"), False, L("Lá havia quatro anos de calendário. Aqui não há nem um ano.", "The market had four years of calendar. Here there isn't even one.")),
         (L("Testar contra repetir a semana e contra a suavização simples", "Test it against repeating the week and simple smoothing"), True, L("Com série curta e mudança rápida, os simples costumam ganhar. O teste decide.", "On a short, fast-changing series, simple methods often win. The test decides.")),
         (L("Não: Prophet só funciona com vendas de mercado", "No: Prophet only works on market sales"), False, L("Funciona em muitas séries com calendário forte.", "It works on many series with a strong calendar."))],
        L("Não existe modelo campeão, existe modelo campeão **nesta** série.", "There's no champion model, only a champion on **this** series."),
        [L("O Prophet aprende o calendário. Quanto calendário há aqui?", "Prophet learns the calendar. How much calendar is there here?"), L("Quatro meses. Nenhum feriado se repetiu.", "Four months. No holiday has repeated.")],
        contexto=caderno("prophet.ipynb", L("Rode o Prophet de verdade", "Run the real Prophet"), L("O caderno traz a série do mercado, a lista de feriados e a mesma corrida que você acabou de ver. No fim, há um lugar para pôr a sua própria série.", "The notebook holds the market series, the holiday list and the same race you've just seen. At the end there's a place for your own series."))),
    L("Corrida justa: mesmas datas, mesma medida, mesma informação e a referência na pista.", "A fair race: same dates, same measure, same information and the baseline on the track."),
    [escolha(L("O modelo A recebeu a lista de feriados e o B não. A venceu por 7. O que se pode afirmar?", "Model A got the holiday list and B didn't. A won by 7. What can you claim?"),
        [(L("A é um método melhor que B", "A is a better method than B"), False, L("Pode ter sido só a lista.", "It may have been just the list.")), (L("A com a lista vence B sem a lista", "A with the list beats B without it"), True, L("É só isso que foi medido.", "That's all that was measured.")), (L("A lista vale exatamente 7", "The list is worth exactly 7"), False, L("Parte pode ser do método.", "Part of it may be the method."))],
        L("Mudaram duas coisas ao mesmo tempo.", "Two things changed at once."), [L("Quantas diferenças há entre os dois?", "How many differences are there between the two?"), L("Duas: o método e a lista.", "Two: the method and the list.")])], desafio=True))

# ================= 09 Prateleiras =================
M.append(missao("m09a", L("Trezentos itens e uma tabela só", "Three hundred items, one table"), "alce",
    L("A farmácia tem trezentos itens. Não vou ajustar trezentos modelos à mão, tenho chifre, não paciência. Uma estante inteira deve ter algo em comum, não? Quando a gripe chega, a prateleira toda sente.",
      "The pharmacy has three hundred items. I'm not tuning three hundred models by hand; I have antlers, not patience. A whole shelf must have something in common, no? When flu season comes, every shelf feels it."),
    L("**LightGBM** e **XGBoost** são árvores de decisão somadas. Não conhecem tempo: veem uma **tabela**. Cada linha é um item numa data; cada coluna, algo que já se sabia:\n- **defasagens:** a venda de 4, 5, 52 semanas atrás;\n- **médias** de janelas que terminam **antes** do corte;\n- **calendário:** semana do ano, feriado.\nUm só modelo aprende com todos os itens juntos (modelo **global**). Limite sério: árvore não passa do maior valor que viu, então tendência forte pede outro cuidado.",
      "**LightGBM** and **XGBoost** are decision trees added together. They don't know time: they see a **table**. Each row is an item on a date; each column, something already known:\n- **lags:** sales 4, 5, 52 weeks ago;\n- **averages** over windows that end **before** the cut;\n- **calendar:** week of the year, holiday.\nA single model learns from all items together (a **global** model). A serious limit: trees can't go beyond the largest value they saw, so a strong trend needs extra care."),
    [termo(L("Defasagem", "Lag feature"), L("O valor de k períodos atrás, usado como coluna.", "The value from k periods ago, used as a column.")), termo("LightGBM / XGBoost", L("Bibliotecas de árvores em sequência, em que cada árvore corrige o erro das anteriores (gradient boosting).", "Libraries of trees in sequence, each correcting the previous ones' error (gradient boosting).")), termo(L("Modelo global", "Global model"), L("Um modelo treinado com muitas séries ao mesmo tempo.", "One model trained on many series at once."))],
    [escolha(L("A farmácia compra com **4 semanas** de antecedência. Qual é a defasagem mais **recente** que pode entrar na tabela?", "The pharmacy orders **4 weeks** ahead. What's the most **recent** lag that can go into the table?"),
        [(L("1 semana: quanto mais recente, melhor o modelo", "1 week: the more recent, the better the model"), False, L("Na hora da compra, a semana anterior à entrega ainda não aconteceu.", "At order time, the week before delivery hasn't happened yet.")),
         (L("4 semanas: é a última venda conhecida na hora", "4 weeks: the last sale known by then"), True, L("A defasagem mínima é do tamanho do horizonte.", "The smallest lag is the size of the horizon.")),
         (L("52 semanas: só vale a mesma época do ano passado", "52 weeks: only the same time last year counts"), False, L("Ela ajuda, mas não é a mais recente que se conhece.", "It helps, but it isn't the most recent one known."))],
        L("Para prever h passos à frente de uma vez, nenhuma defasagem pode ser menor que h. É a cortina em forma de tabela.", "To forecast h steps ahead in one go, no lag can be smaller than h. It's the curtain in table form."),
        [L("Hoje é a semana 10 e a entrega é na 14. Até que semana você tem venda?", "It's week 10 and delivery is in week 14. Up to which week do you have sales?"), "14 − 10."]),
     ordenar(L("A farmácia quer um modelo para os trezentos itens. Ponha o trabalho em ordem", "The pharmacy wants one model for all three hundred items. Put the work in order"),
        [L("Definir o que a compra pede: 4 semanas à frente", "Settle what the order needs: 4 weeks ahead"), L("Montar as colunas só com o que se sabia 4 semanas antes", "Build the columns using only what was known 4 weeks earlier"), L("Treinar um modelo com as linhas de todos os itens", "Train one model on the rows of every item"), L("Medir em datas que ele não viu, ao lado do palpite simples", "Measure on dates it hasn't seen, next to the simple guess"), L("Pôr para decidir a compra, se ele vencer", "Let it decide the order, if it wins")],
        L("O horizonte vem primeiro porque manda nas colunas: com 4 semanas de antecedência, a venda da semana passada não entra.", "The horizon comes first because it rules the columns: ordering 4 weeks ahead, last week's sales can't go in."),
        [L("Antes de escolher colunas, você precisa saber para quando é a previsão.", "Before choosing columns, you need to know when the forecast is for."), L("Só se decide com ele depois de medir, e só se mede depois de treinar.", "You only decide with it after measuring, and only measure after training.")]),
     python(L("Monte a tabela: para cada semana `t`, as defasagens pedidas e o **alvo**. Nada pode vir depois de `t - h`", "Build the table: for each week `t`, the requested lags and the **target**. Nothing may come after `t - h`"), "defasagens.py", """
import numpy as np

def tabela(serie, atrasos, h):
    «# atrasos: por exemplo [0, 1], contados para trás a partir da última semana conhecida, t - h|# lags: for example [0, 1], counted back from the last known week, t - h»
    linhas, alvo = [], []
    for t in range(h + max(atrasos), len(serie)):
        linhas.append([serie[t - k] for k in atrasos])
        alvo.append(serie[t])
    return np.array(linhas), np.array(alvo)
""", [caso(L("A primeira linha usa só o que já se sabia", "The first row uses only what was known"), "import numpy as np\ndef test_primeira():\n    X, y = tabela(np.arange(10), [0, 1], 4)\n    assert X[0].tolist() == [1, 0] and y[0] == 5", porque=L("Com horizonte 4, para prever a semana 5 a última conhecida é a 1. A tabela está usando a própria semana 5.", "With a horizon of 4, to forecast week 5 the last known one is week 1. The table is using week 5 itself.")),
      caso(L("Nenhuma coluna alcança o futuro", "No column reaches the future"), "import numpy as np\ndef test_cortina():\n    X, y = tabela(np.arange(50), [0, 3, 8], 4)\n    assert (y[:, None] - X).min() == 4"),
      caso(L("Uma linha por semana possível", "One row per possible week"), "import numpy as np\ndef test_linhas():\n    X, y = tabela(np.arange(50), [0, 3, 8], 4)\n    assert X.shape == (38, 3) and len(y) == 38")],
      """
import numpy as np

def tabela(serie, atrasos, h):
    linhas, alvo = [], []
    for t in range(h + max(atrasos), len(serie)):
        linhas.append([serie[t - h - k] for k in atrasos])
        alvo.append(serie[t])
    return np.array(linhas), np.array(alvo)
""", L("Um `- h` separa um modelo honesto de um vidente. Empilhe as tabelas dos trezentos itens e entregue ao LightGBM: `lgb.train(params, lgb.Dataset(X, y))`.", "One `- h` separates an honest model from a clairvoyant. Stack the three hundred items' tables and hand them to LightGBM: `lgb.train(params, lgb.Dataset(X, y))`."),
      [L("Qual é a última semana conhecida quando se prevê `t`?", "What's the last known week when forecasting `t`?"), "`serie[t - h - k]`."])],
    escolha(L("A venda de máscaras dobrou e bateu recorde. O LightGBM com defasagens, treinado antes da alta, prevê o quê?", "Mask sales doubled and hit a record. What does the LightGBM with lags, trained before the rise, forecast?"),
        [(L("Valores ainda maiores, porque ele estica a subida", "Even larger values, because it stretches the climb"), False, L("Árvore não estica reta.", "Trees don't extend lines.")),
         (L("Algo perto do maior valor que viu no treino", "Something near the largest value seen in training"), True, L("Cada folha devolve uma média de casos já vistos.", "Each leaf returns an average of cases already seen.")),
         (L("Zero, porque o valor novo fica fora da tabela", "Zero, because the new value is outside the table"), False, L("Ele cai na última folha, e não some.", "It falls in the last leaf; it doesn't vanish."))],
        L("Saídas comuns: prever a **razão** em relação à média recente, ou tirar a tendência antes. E retreinar.", "Common ways out: forecast the **ratio** to the recent average, or remove the trend first. And retrain."),
        [L("O que há dentro de cada folha da árvore?", "What's inside each leaf of the tree?"), L("A média dos exemplos de treino que caíram ali.", "The average of the training examples that landed there.")]),
    L("Para árvores, previsão vira tabela: cada coluna só pode ter o que se sabia h períodos antes.", "For trees, forecasting becomes a table: each column may only hold what was known h periods earlier."),
    [escolha(L("Horizonte de 7 dias, previsto de uma vez. Qual coluna vaza?", "A 7-day horizon, forecast in one go. Which column leaks?"),
        [(L("Venda de 7 dias antes do alvo", "Sales 7 days before the target"), False, L("É a mais recente permitida.", "It's the most recent one allowed.")), (L("Venda de 2 dias antes do alvo", "Sales 2 days before the target"), True, L("Na hora da previsão, ela ainda não existe.", "At forecast time it doesn't exist yet.")), (L("Dia da semana do alvo", "The target's day of the week"), False, L("O calendário é conhecido.", "The calendar is known."))],
        L("Defasagem menor que o horizonte vaza.", "A lag smaller than the horizon leaks."), [L("Compare cada defasagem com 7.", "Compare each lag with 7."), L("2 é menor que 7.", "2 is smaller than 7.")])]))

M.append(missao("m09b", L("A média esconde a prateleira", "The average hides the shelf"), "raposa",
    L("O relatório diz: “erro caiu em toda a farmácia”. Toda! Então mandem o modelo novo cuidar de tudo, inclusive do colírio que vende uma vez por mês. O que poderia dar errado?",
      "The report says: “error is down across the whole pharmacy”. The whole of it! So let the new model run everything, including the eye drop that sells once a month. What could go wrong?"),
    L("Com centenas de séries, um número só mistura mundos. Separe por **grupo**:\n- **giro constante:** vende toda semana, sem época;\n- **de estação:** antigripal, protetor solar;\n- **raros:** quase sempre zero.\nUse uma medida que permita juntar séries de tamanhos diferentes, como o **MASE**. Aqui a unidade é repetir a semana anterior. E conte também em quantos itens o modelo **piora**: a média pode melhorar com cem itens piorando.",
      "With hundreds of series, a single number mixes different worlds. Split by **group**:\n- **steady sellers:** sell every week, no season;\n- **seasonal:** cold medicine, sunscreen;\n- **rare:** nearly always zero.\nUse a measure that lets you pool series of different sizes, such as **MASE**. Here the unit is repeating the previous week. And count how many items the model makes **worse**: the average can improve while a hundred items get worse."),
    [termo(L("Segmentar", "Segment"), L("Medir separado por grupo antes de olhar a média geral.", "Measure by group before looking at the overall average."))],
    [bancada(L("LightGBM de verdade contra dois simples: repetir o ano passado e a média de 13 semanas. Meça **por grupo** e termine num par com MASE de até **0,76**", "The real LightGBM against two simple ones: repeating last year and the 13-week average. Measure **by group** and finish on a pair with a MASE of up to **0.76**"), "tabela",
        [param("modelo", L("Método", "Method"), [op("lgbm", "LightGBM, um só para todos", "LightGBM, one for all"), op("anopassado", "Repetir o ano passado", "Repeat last year"), op("media", "Média de 13 semanas", "13-week average")]), param("grupo", L("Itens", "Items"), [op("todos", "Os 300", "All 300"), op("sempre", "Giro constante (120)", "Steady (120)"), op("estacao", "De estação (100)", "Seasonal (100)"), op("raros", "Raros (80)", "Rare (80)")])], ["mase", "viesp"],
        [{"modelo": "lgbm", "grupo": "todos"}, {"modelo": "anopassado", "grupo": "todos"}, {"modelo": "lgbm", "grupo": "estacao"}, {"modelo": "anopassado", "grupo": "estacao"}, {"modelo": "lgbm", "grupo": "raros"}, {"modelo": "anopassado", "grupo": "raros"}, {"modelo": "lgbm", "grupo": "sempre"}, {"modelo": "media", "grupo": "sempre"}],
        L("Contra a média, o LightGBM parece um gigante: 0,97 contra 1,65. Só que a média é uma referência fraca para item de estação. Contra **repetir o ano passado**, a folga é de 9% no geral (0,97 contra 1,07) e 17% nos de estação (0,99 contra 1,19). No giro constante, a média simples vence (0,75 contra 0,80). Nos raros, repetir o ano vence com folga (0,95 contra 1,20). Use cada um onde ganha.", "Against the average, LightGBM looks like a giant: 0.97 against 1.65. But the average is a weak baseline for seasonal items. Against **repeating last year**, the margin is 9% overall (0.97 against 1.07) and 17% on seasonal ones (0.99 against 1.19). On steady sellers, the plain average wins (0.75 against 0.80). On rare ones, repeating the year wins comfortably (0.95 against 1.20). Use each where it wins."),
        [L("Comece pelos 300 e depois abra cada grupo.", "Start with all 300, then open each group."), L("Veja quem vence no giro constante.", "See who wins on steady sellers.")],
        metas=[meta(L("Terminar num par com MASE de até 0,76", "Finish on a pair with a MASE of up to 0.76"), "mase", "<=", .76)], cobrir={"grupo": ["todos", "sempre", "estacao", "raros"], "modelo": ["lgbm", "anopassado", "media"]}, cobrirTx=L("Passar pelos quatro grupos e pelos três métodos", "Go through the four groups and all three methods"), fixos={"tab": "farmacia"}, contexto={**tabela([L("Itens", "Items"), "LightGBM", L("Ano", "Year"), L("Média 13", "Avg 13")], [[L("Os 300", "All 300"), .97, 1.07, 1.65], [L("Giro constante", "Steady"), .80, 1.04, .75], [L("De estação", "Seasonal"), .99, 1.19, 3.22], [L("Raros", "Rare"), 1.20, .95, 1.05]], L("O MASE de cada método: LightGBM, repetir o ano passado e a média de 13 semanas", "MASE of each method: LightGBM, repeating last year and the 13-week average")), "depois": True, "casas": 2},
        prever=prever(L("se o LightGBM vence no geral, ele vence em…", "if LightGBM wins overall, it wins in…"), [L("todos os grupos", "every group"), L("pelo menos um grupo", "at least one group"), L("nenhum grupo", "no group")], 1, L("É tudo que a média garante. O resto você tem de medir.", "That's all an average guarantees. You have to measure the rest."))),
     python(L("Escreva `por_grupo`: o erro médio de cada grupo e **quantos itens pioraram** contra a referência", "Write `per_group`: each group's average error and **how many items got worse** against the baseline"), "grupos.py", """
def por_grupo(grupos, erro_novo, erro_referencia):
    «# três listas, uma posição por item. Devolva {grupo: (erro médio novo, quantos pioraram)}|# three lists, one position per item. Return {group: (mean new error, how many got worse)}»
    resultado = {}
    return resultado
""", [caso(L("Um grupo só", "A single group"), "def test_um():\n    assert por_grupo(['a', 'a'], [1, 3], [2, 2]) == {'a': (2, 1)}", porque=L("O dicionário ainda sai vazio ou sem os números certos. Comece juntando, para cada grupo, as posições dele na lista.", "The dictionary still comes out empty or without the right numbers. Start by collecting, for each group, its positions in the list.")),
      caso(L("A média melhora e mesmo assim há quem piore", "The average improves and still some get worse"), "def test_escondido():\n    r = por_grupo(['a', 'b', 'b', 'b'], [1, 3, 3, 3], [9, 2, 2, 2])\n    assert r == {'a': (1, 0), 'b': (3, 3)}".replace("escondido", "media"), porque=L("No total o erro caiu, mas os três itens do grupo b pioraram. Separe antes de tirar a média.", "Overall the error fell, but all three items in group b got worse. Split before averaging.")),
      caso(L("Empate não conta como piora", "A tie doesn't count as worse"), "def test_igual():\n    assert por_grupo(['x'], [2], [2]) == {'x': (2, 0)}")],
      """
def por_grupo(grupos, erro_novo, erro_referencia):
    resultado = {}
    for g in set(grupos):
        itens = [i for i, outro in enumerate(grupos) if outro == g]
        media = sum(erro_novo[i] for i in itens) / len(itens)
        pior = sum(erro_novo[i] > erro_referencia[i] for i in itens)
        resultado[g] = (media, pior)
    return resultado
""", L("A segunda coluna salva reputações: “melhorou na média, e piorou em 41 dos 300; são estes”.", "The second column saves reputations: “better on average, worse on 41 of 300; here they are”."),
      [L("Percorra os grupos e junte as posições de cada um.", "Go through the groups and collect each one's positions."), L("`set(grupos)` dá os grupos. Conte `erro_novo[i] > erro_referencia[i]`.", "`set(grupos)` gives the groups. Count `erro_novo[i] > erro_referencia[i]`.")])],
    escolha(L("Uma rede tem 20 lojas. O modelo novo melhora o erro médio em 12%, mas **piora em 9 lojas**, todas pequenas. O que fazer?", "A chain has 20 shops. The new model improves average error by 12%, but **gets worse in 9 shops**, all small. What do you do?"),
        [(L("Trocar em todas: a média da rede é o que importa", "Switch everywhere: the chain's average is what matters"), False, L("As nove lojas vão sentir, e vão parar de confiar na previsão.", "Those nine shops will feel it, and stop trusting the forecast.")),
         (L("Trocar nas 11 em que melhora e estudar as outras 9", "Switch in the 11 that improve and study the other 9"), True, L("Cada loja fica com o que funciona nela.", "Each shop keeps what works for it.")),
         (L("Não trocar em nenhuma até vencer em todas as vinte", "Switch nowhere until it wins in all twenty"), False, L("Joga fora um ganho real em onze lojas.", "That throws away a real gain in eleven shops."))],
        L("Cuidado só com um detalhe: escolha o método de cada loja numas datas e confirme em **outras**. Com vinte lojas, alguma vence por sorte.", "Just mind one detail: pick each shop's method on some dates and confirm on **others**. With twenty shops, one of them wins by luck."),
        [L("Precisa ser um método só?", "Does it have to be a single method?"), L("Não. Separe por loja.", "No. Split by shop.")]),
    L("Meça por grupo e conte quem piorou. A média geral esconde a prateleira inteira.", "Measure by group and count who got worse. The overall average hides a whole shelf."),
    [escolha(L("Por que não somar o erro em caixas dos 300 itens?", "Why not add up the error in boxes across the 300 items?"),
        [(L("Porque os que vendem muito dominam a conta", "Because the big sellers dominate the sum"), True, L("Errar 50 aspirinas esconde um remédio raro sempre em falta.", "Being off by 50 aspirins hides a rare medicine that's always out.")), (L("Porque erro em caixas não se soma", "Because errors in boxes can't be added"), False, L("Soma, sim; só diz pouco.", "They can; it just says little.")), (L("Porque 300 itens são poucos", "Because 300 items is too few"), False, L("O problema é o tamanho de cada um.", "The problem is each one's size."))],
        L("Por isso o MASE: cada item na própria escala.", "Hence MASE: each item on its own scale."), [L("Um item vende 900, outro vende 1.", "One item sells 900, another sells 1."), L("Quem manda na soma?", "Who rules the sum?")])]))

M.append(missao("m09c", L("O remédio que quase nunca sai", "The medicine that almost never sells"), "alce",
    L("Colírio raro: três meses parado, e um dia pedem quatro caixas. Um esperto me sugeriu prever **zero**. Acerta quase toda semana! E o paciente que precisa, faz o quê, lê o gráfico?",
      "A rare eye drop: three months on the shelf, then one day someone wants four boxes. A clever fellow suggested forecasting **zero**. Right almost every week! And what does the patient who needs it do, read the chart?"),
    L("Na demanda **intermitente**, o zero ganha no MAE e deixa a prateleira vazia. Duas perguntas ajudam mais:\n- **quanto** sai quando sai?\n- de quanto em quanto **tempo** sai?\nO método de **Croston** suaviza as duas separadamente e divide: tamanho ÷ intervalo = demanda média por semana. A correção **SBA** multiplica por (1 − α/2), porque a divisão puxa para cima.\nPara **produto novo**, sem passado, empreste o de itens parecidos e diga que é empréstimo.",
      "With **intermittent** demand, zero wins on MAE and leaves the shelf empty. Two questions help more:\n- **how much** sells when it sells?\n- **how often** does it sell?\n**Croston's** method smooths the two separately and divides: size ÷ interval = average demand per week. The **SBA** correction multiplies by (1 − α/2), because the division pulls upwards.\nFor a **new product**, with no past, borrow from similar items and say it's borrowed."),
    [termo(L("Demanda intermitente", "Intermittent demand"), L("Série com muitos zeros e vendas soltas.", "A series with many zeros and scattered sales.")), termo("Croston", L("Método que prevê tamanho e intervalo das vendas em separado.", "A method that forecasts sale size and interval separately.")), termo(L("Produto novo (cold start)", "New product (cold start)"), L("Prever sem passado próprio, usando itens parecidos.", "Forecasting with no past of its own, using similar items."))],
    [python(L("Complete o Croston: suavize o **tamanho** e o **intervalo** só quando há venda", "Complete Croston: smooth the **size** and the **interval** only when there's a sale"), "croston.py", """
def croston(serie, alfa):
    tamanho, intervalo, espera = None, None, 1
    for valor in serie:
        if valor > 0:
            if tamanho is None:
                tamanho, intervalo = valor, espera
            else:
                tamanho = valor
                intervalo = espera
            espera = 1
        else:
            espera += 1
    if tamanho is None:
        return 0
    return tamanho / intervalo
""".replace("espera", "contagem"), [caso(L("4 caixas a cada 4 semanas dá 1 por semana", "4 boxes every 4 weeks gives 1 a week"), "def test_regular():\n    assert croston([0, 0, 0, 4, 0, 0, 0, 4], 0.1) == 1".replace("regular", "igual")),
      caso(L("Um pedido grande muda só um pouco", "One big order only changes it a little"), "def test_calmo():\n    assert abs(croston([0, 2, 0, 2, 0, 12], 0.5) - 3.5) < 1e-9".replace("calmo", "peso"), porque=L("O último pedido tomou conta de tudo. Misture com o que já se sabia: `alfa * novo + (1 - alfa) * antigo`.", "The last order took over. Mix it with what was known: `alpha * new + (1 - alpha) * old`.")),
      caso(L("Nunca vendeu: prevê zero", "Never sold: forecasts zero"), "def test_nada():\n    assert croston([0, 0, 0], 0.1) == 0".replace("nada", "zero"))],
      """
def croston(serie, alfa):
    tamanho, intervalo, contagem = None, None, 1
    for valor in serie:
        if valor > 0:
            if tamanho is None:
                tamanho, intervalo = valor, contagem
            else:
                tamanho = alfa * valor + (1 - alfa) * tamanho
                intervalo = alfa * contagem + (1 - alfa) * intervalo
            contagem = 1
        else:
            contagem += 1
    if tamanho is None:
        return 0
    return tamanho / intervalo
""", L("Pediram 2, 2 e depois 12: o tamanho vai a 7, e não a 12. Dividido por 2 semanas, 3,5 por semana. Para usar o SBA, multiplique o fim por `(1 - alfa / 2)`.", "They ordered 2, 2 and then 12: the size goes to 7, not 12. Over 2 weeks, that's 3.5 a week. For SBA, multiply the end by `(1 - alfa / 2)`."),
      [L("É a mesma suavização do mundo 5, feita duas vezes.", "It's the same smoothing as in world 5, done twice."), "`tamanho = alfa * valor + (1 - alfa) * tamanho`."]),
     bancada(L("Só os 80 itens raros. Ache o método com o menor **RMSSE**, a régua que castiga o pedido que ninguém esperava", "Only the 80 rare items. Find the method with the lowest **RMSSE**, the ruler that punishes the order nobody expected"), "tabela",
        [param("modelo", L("Método", "Method"), [op("repetir", "Repetir a semana", "Repeat the week"), op("anopassado", "Repetir o ano passado", "Repeat last year"), op("media", "Média de 13 semanas", "13-week average"), op("croston", "Croston (SBA)"), op("lgbm", "LightGBM")])], ["mase", "rmsse", "viesp"],
        [{"modelo": "repetir"}, {"modelo": "lgbm"}, {"modelo": "media"}, {"modelo": "croston"}],
        L("Os dois que copiam uma semana só são os piores: repetir o ano (0,81) e repetir a semana (0,78). Croston vence por pouco (0,62), seguido da média (0,64) e do LightGBM (0,65). A diferença é pequena, e todos dão “uma fração de caixa por semana”. A decisão que importa é outra: manter uma ou duas caixas **sempre** na prateleira.", "The two that copy a single point are the worst: repeating the year (0.81) and repeating the week (0.78). Croston wins narrowly (0.62), followed by the average (0.64) and LightGBM (0.65). The gap is small, and they all say “a fraction of a box a week”. The decision that matters is another: **always** keep one or two boxes on the shelf."),
        [L("Procure a coluna RMSSE: é o RMSE na escala de cada item.", "Look at the RMSSE column: it's RMSE on each item's own scale."), L("Um dos métodos foi feito para zeros.", "One of the methods was made for zeros.")],
        metas=[meta(L("RMSSE de até 0,63", "RMSSE of up to 0.63"), "rmsse", "<=", .63)], graf="barras:rmsse", fixos={"tab": "farmacia", "grupo": "raros"})],
    escolha(L("Chega um **protetor solar novo**, sem nenhuma venda. Como você prevê o primeiro verão?", "A **new sunscreen** arrives, with no sales at all. How do you forecast its first summer?"),
        [(L("Com zero, até ele juntar um ano de histórico", "Zero, until it builds up a year of history"), False, L("Sem estoque ele nunca vende, e o zero se confirma sozinho.", "With no stock it never sells, and the zero proves itself right.")),
         (L("Com a curva dos protetores parecidos, e revisão semanal", "The curve of similar sunscreens, reviewed weekly"), True, L("Empreste a forma do verão e ajuste o tamanho com as primeiras semanas.", "Borrow the summer's shape and adjust the size with the first weeks.")),
         (L("Com a média de venda de todos os itens da farmácia", "The average sales of every item in the pharmacy"), False, L("Mistura fralda com colírio. Parecido é outro protetor.", "It mixes nappies with eye drops. Similar means another sunscreen."))],
        L("Registre a origem: “curva emprestada de 4 produtos; revisar na 3ª semana”.", "Write down the source: “curve borrowed from 4 products; review in week 3”."),
        [L("Quem já viveu esse verão no lugar dele?", "Who has already lived this summer in its place?"), L("Produtos parecidos.", "Similar products.")]),
    L("Demanda rara: preveja tamanho e intervalo, não o zero. Produto novo: empreste a curva e diga que emprestou.", "Rare demand: forecast size and interval, not zero. New product: borrow the curve and say you did."),
    [escolha(L("Um item vende em média 3 caixas, uma vez a cada 6 semanas. A demanda por semana é…", "An item sells 3 boxes on average, once every 6 weeks. Demand per week is…"),
        [("0", False, L("É o valor mais comum, não a demanda média.", "That's the most common value, not the average demand.")), (L("0,5", "0.5"), True, "3 ÷ 6."), ("3", False, L("Isso é quando vende.", "That's when it sells."))],
        L("Tamanho ÷ intervalo.", "Size ÷ interval."), [L("Divida.", "Divide."), "3 ÷ 6."])], desafio=True))

for m in M:
    for e in m["etapas"]:
        for c in e.get("casos", []):
            if c["antes"]["pt"] == "PISTA": c["antes"] = cod("import numpy as np\nvisitantes = np.array(%s, dtype=float)\nneve = np.array(%s, dtype=float)\ninformada = np.array(%s, dtype=float)" % tuple(_S["pista"][k] for k in ("y", "neve", "informada")))

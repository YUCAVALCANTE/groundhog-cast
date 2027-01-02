"""Parte 4, Outono: Leque, Geada e Almanaque."""
from conteudo import *
M = []
PAES = L("pães", "loaves")

# ================= 10 Leque =================
M.append(missao("m10a", L("Um número é pouco", "One number isn't enough"), "raposa",
    L("Um número! Eu pedi **um** número. “Vão vir 212 pessoas.” Assim cabe no cartaz. Por que essa marmota insiste em abrir um leque de papel toda vez que eu pergunto?",
      "One number! I asked for **one** number. “212 people will come.” That fits on a poster. Why does this groundhog insist on opening a paper fan every time I ask?"),
    L("Quase nenhuma previsão acerta em cheio. A **faixa** conta quanto pode errar: “entre 190 e 240, em 8 de cada 10 dias”.\nO jeito mais direto de montá-la é olhar os **erros passados** de verdade:\n1. preveja em muitas datas de corte e guarde real − previsto;\n2. pegue o quantil 10% e o 90% desses erros;\n3. some os dois à previsão nova.\nQuanto mais longe o horizonte, mais o leque abre. Faixa que não abre com a distância merece desconfiança.",
      "Almost no forecast hits the exact number. The **range** says how far off it may be: “between 190 and 240, on 8 days out of 10”.\nThe most direct way to build it is to look at real **past errors**:\n1. forecast at many cut dates and keep actual − forecast;\n2. take the 10% and 90% quantiles of those errors;\n3. add both to the new forecast.\nThe further the horizon, the wider the fan. A range that doesn't widen with distance deserves suspicion."),
    [termo(L("Faixa de previsão", "Prediction interval"), L("Intervalo onde o **próximo valor** deve cair, com uma chance declarada.", "An interval where the **next value** should fall, with a stated chance.")), termo(L("Nível", "Level"), L("A chance prometida: 80%, 95%. Maior nível, faixa mais larga.", "The promised chance: 80%, 95%. A higher level means a wider range."))],
    [python(L("Monte a faixa de 80% com os erros passados (real − previsto)", "Build the 80% range from past errors (actual − forecast)"), "leque.py", """
import numpy as np

def faixa(previsto, erros, nivel=0.8):
    «# devolva (baixo, alto)|# return (low, high)»
    return previsto, previsto
""", [caso(L("Erros de −10 a 10: a faixa de 80% vai de −8 a +8", "Errors from −10 to 10: the 80% range goes from −8 to +8"), "import numpy as np\ndef test_igual():\n    assert np.allclose(faixa(100, np.arange(-10, 11)), (92, 108))", porque=L("Fora da faixa ficam 20%: metade de cada lado. Use os quantis 0,1 e 0,9.", "20% stay outside the range: half on each side. Use the 0.1 and 0.9 quantiles.")),
      caso(L("Erro torto, faixa torta", "Lopsided errors, lopsided range"), "import numpy as np\ndef test_vies():\n    a, b = faixa(50, np.arange(0, 101))\n    assert np.allclose((a, b), (60, 140))"),
      caso(L("Nível 50% dá uma faixa menor", "A 50% level gives a narrower range"), "import numpy as np\ndef test_nivel():\n    assert np.allclose(faixa(0, np.arange(-10, 11), 0.5), (-5, 5))")],
      """
import numpy as np

def faixa(previsto, erros, nivel=0.8):
    fora = (1 - nivel) / 2
    return previsto + np.quantile(erros, fora), previsto + np.quantile(erros, 1 - fora)
""", L("Sem curva normal e sem fórmula de livro. Se os erros são tortos, a faixa sai torta também, e é o certo: faltar e sobrar não têm o mesmo tamanho.", "No normal curve and no textbook formula. If the errors are lopsided, so is the range, and rightly so: falling short and going over aren't the same size."),
      [L("Quanto fica de fora em cada ponta, com nível 80%?", "How much stays outside at each end, at an 80% level?"), L("10%. Some à previsão `np.quantile(erros, 0.1)` e `np.quantile(erros, 0.9)`.", "10%. Add `np.quantile(erros, 0.1)` and `np.quantile(erros, 0.9)` to the forecast.")]),
     escolha(L("A faixa de 80% para amanhã é **190 a 240**. O que isso promete?", "Tomorrow's 80% range is **190 to 240**. What does that promise?"),
        [(L("Que amanhã vêm 215 pessoas, o meio da faixa", "That 215 people come tomorrow, the middle of the range"), False, L("O meio nem precisa ser a previsão.", "The middle needn't even be the forecast.")),
         (L("Que, em dias assim, 8 de cada 10 caem dentro", "That, over many such days, 8 in 10 fall inside"), True, L("E dois em cada dez caem fora, sem que nada esteja quebrado.", "And two in ten fall outside, without anything being broken.")),
         (L("Que a chance de vir mais de 240 é de exatos 20%", "That the chance of more than 240 is exactly 20%"), False, L("Os 20% se dividem entre abaixo de 190 e acima de 240.", "The 20% is split between below 190 and above 240."))],
        L("A promessa é sobre muitas faixas, e dá para conferir. É o assunto da próxima missão.", "The promise is about many ranges, and it can be checked. That's the next mission."),
        [L("80% de quê?", "80% of what?"), L("De muitos dias parecidos.", "Of many similar days.")])],
    escolha(L("Segundo a agência do clima dos Estados Unidos, a marmota mais famosa do país acerta cerca de **35%** das vezes. Ela anuncia “mais seis semanas de inverno”, sem faixa nem chance. O que falta ao anúncio?", "According to the US weather agency, the country's most famous groundhog is right about **35%** of the time. She announces “six more weeks of winter”, with no range and no chance. What's missing from the announcement?"),
        [(L("Mais certeza: previsão boa não mostra dúvida", "More certainty: a good forecast shows no doubt"), False, L("Dúvida escondida não some, só pega de surpresa.", "Hidden doubt doesn't vanish, it just takes you by surprise.")),
         (L("O histórico de acertos, para a cidade saber quanto confiar", "The track record, so the town knows how far to trust it"), True, L("Com 35% de acerto entre duas opções, apostar no contrário sairia melhor.", "Right 35% of the time between two options, betting on the opposite would do better.")),
         (L("Uma segunda marmota, para desempatar os anos difíceis", "A second groundhog, to break ties in hard years"), False, L("Dois palpites sem histórico continuam sem histórico.", "Two guesses with no track record still have none."))],
        L("Dói, mas é verdade. Anotar os próprios erros foi a melhor ideia que eu já tive.", "It hurts, but it's true. Writing down my own errors was the best idea I ever had."),
        [L("Como alguém decide quanto confiar em você?", "How does anyone decide how far to trust you?"), L("Olhando quantas vezes você acertou.", "By looking at how often you were right.")]),
    L("Previsão vem com faixa, chance e histórico. Monte a faixa com os erros de verdade.", "A forecast comes with a range, a chance and a track record. Build the range from real errors."),
    [escolha(L("Mantendo os mesmos dados, a faixa de 95% comparada à de 80% é…", "With the same data, the 95% range compared with the 80% one is…"),
        [(L("mais estreita, porque tem mais certeza", "narrower, because it's more certain"), False, L("Para errar menos, ela precisa cobrir mais.", "To miss less, it has to cover more.")), (L("mais larga", "wider"), True, L("Cobre mais casos.", "It covers more cases.")), (L("igual, só muda o nome", "the same, only the name changes"), False, L("Muda o quantil.", "The quantile changes."))],
        L("Mais chance de acertar custa largura.", "More chance of being right costs width."), [L("Pense numa rede de pesca.", "Think of a fishing net."), L("Para pegar mais, rede maior.", "To catch more, a bigger net.")])]))

M.append(missao("m10b", L("A faixa também presta contas", "The range answers for itself too"), "groundhog",
    L("Promessa de 80% que acerta 44%? Isso não é leque, é enfeite. Vamos contar: de cada faixa que eu dei, quantas continham o que aconteceu? É o único jeito honesto.",
      "A promise of 80% that's right 44% of the time? That's not a fan, it's an ornament. Let's count: of every range I gave, how many held what happened? It's the only honest way."),
    L("**Cobertura** é a parte das faixas que conteve o real. Uma faixa de 80% deve cobrir perto de 80%.\nMuitas faixas de fábrica são estreitas demais, porque usam o erro de **um passo**, medido **dentro** do treino, e não contam que o modelo pode estar errado.\nA **previsão conformal** conserta isso com simplicidade:\n1. preveja datas que o modelo **não viu**, no **mesmo horizonte**;\n2. ordene o tamanho dos erros;\n3. use como margem o erro na posição ⌈(n + 1) × nível⌉.\nEla supõe que o erro de amanhã se parece com os de ontem. Quando o mundo muda, essa suposição quebra.",
      "**Coverage** is the share of ranges that held the actual value. An 80% range should cover close to 80%.\nMany factory ranges are too narrow, because they use the **one-step** error, measured **inside** the training data, and ignore that the model may be wrong.\n**Conformal prediction** fixes this simply:\n1. forecast dates the model **hasn't seen**, at the **same horizon**;\n2. sort the sizes of the errors;\n3. use as margin the error at position ⌈(n + 1) × level⌉.\nIt assumes tomorrow's error looks like yesterday's. When the world changes, that assumption breaks."),
    [termo(L("Cobertura", "Coverage"), L("Quantas faixas, em cada cem, contiveram o valor real.", "How many ranges, out of a hundred, held the actual value.")), termo(L("Previsão conformal", "Conformal prediction"), L("Montar a faixa a partir dos erros em datas não vistas, sem supor forma nenhuma para eles.", "Building the range from errors on unseen dates, without assuming any shape for them."))],
    [bancada(L("Energia da usina, **14 dias** à frente. Prometa 80% e cumpra: cobertura entre **76% e 84%**", "Power plant output, **14 days** ahead. Promise 80% and deliver: coverage between **76% and 84%**"), "faixa",
        [param("jeito", L("De onde vem a margem", "Where the margin comes from"), [op("dentro", "Erro de 1 dia, dentro do treino", "1-day error, inside training"), op("teste", "Erros a 14 dias, em datas não vistas", "14-day errors, on unseen dates")], curto=L("Margem", "Margin")), param("nivel", L("Chance prometida", "Promised chance"), [op(.5, "50%"), op(.8, "80%"), op(.95, "95%")], ini=.8, curto=L("Promessa", "Promise"))], ["cobertura", "largura"],
        [{"jeito": "dentro", "nivel": .8}, {"jeito": "dentro", "nivel": .95}, {"jeito": "teste", "nivel": .8}],
        L("Com o erro de um dia, a faixa de “80%” acertou **44%**. Aumentar para 95% só levou a 66%: a largura estava errada na raiz. Com erros a 14 dias, 80% prometidos, 80% cumpridos. A faixa dobrou de largura porque a dúvida era mesmo essa.", "With the one-day error, the “80%” range was right **44%** of the time. Raising it to 95% only got to 66%: the width was wrong at the root. With 14-day errors, 80% promised, 80% delivered. The range doubled in width because that's how big the doubt really was."),
        [L("O erro de amanhã tem o mesmo tamanho do erro de daqui a 14 dias?", "Is tomorrow's error the same size as the error 14 days out?"), L("Use erros medidos no mesmo horizonte.", "Use errors measured at the same horizon.")],
        metas=[meta(L("Cobertura de 76% ou mais", "Coverage of 76% or more"), "cobertura", ">=", .76), meta(L("Cobertura de até 84%", "Coverage of up to 84%"), "cobertura", "<=", .84)], graf="linha", fixos={"serie": "usina", "h": 14},
        prever=prever(L("a faixa feita com o erro de **um dia** vai acertar, a 14 dias…", "a range built from the **one-day** error will be right, 14 days out…"), [L("perto de 80%, como prometido", "close to 80%, as promised"), L("bem menos de 80%", "well under 80%"), L("quase 100%", "nearly 100%")], 1, L("Em 14 dias o nível da usina passeia bastante, e a margem de um dia não sabe disso.", "In 14 days the plant's level wanders a lot, and a one-day margin doesn't know it."))),
     python(L("Escreva a margem conformal: o erro na posição `⌈(n + 1) × nível⌉`, contando do menor", "Write the conformal margin: the error at position `⌈(n + 1) × level⌉`, counting from the smallest"), "conformal.py", """
import math

def margem(erros, nivel):
    «# erros: real - previsto em datas que o modelo não viu|# errors: actual - forecast on dates the model hasn't seen»
    tamanhos = sorted(abs(e) for e in erros)
    posicao = len(tamanhos)
    return tamanhos[posicao - 1]
""", [caso(L("Nove erros, nível 80%: o oitavo", "Nine errors, 80% level: the eighth"), "def test_oito():\n    assert margem([1, -2, 3, -4, 5, -6, 7, -8, 9], 0.8) == 8".replace("oito", "nivel"), porque=L("(9 + 1) × 0,8 = 8. A margem está usando sempre o maior erro.", "(9 + 1) × 0.8 = 8. The margin is always using the largest error.")),
      caso(L("Nível 50%: o quinto", "50% level: the fifth"), "def test_meio():\n    assert margem([9, -1, 8, -2, 7, -3, 6, -4, 5], 0.5) == 5"),
      caso(L("Poucos erros para tanta promessa: infinito", "Too few errors for such a promise: infinity"), "def test_curto():\n    assert margem([1, 2, 3], 0.95) == math.inf", antes="import math", porque=L("Com 3 erros, a posição seria 4, que não existe. A resposta honesta é `math.inf`.", "With 3 errors the position would be 4, which doesn't exist. The honest answer is `math.inf`."))],
      """
import math

def margem(erros, nivel):
    tamanhos = sorted(abs(e) for e in erros)
    posicao = math.ceil((len(tamanhos) + 1) * nivel)
    if posicao > len(tamanhos):
        return math.inf
    return tamanhos[posicao - 1]
""", L("Com três erros não dá para prometer 95%, e a função diz isso na cara. Para prometer 95% são precisos pelo menos 19 erros.", "Three errors can't back a 95% promise, and the function says so outright. Promising 95% takes at least 19 errors."),
      [L("`math.ceil` arredonda para cima.", "`math.ceil` rounds up."), L("`posicao = math.ceil((len(tamanhos) + 1) * nivel)`, e cuidado quando ela passa do fim da lista.", "`posicao = math.ceil((len(tamanhos) + 1) * nivel)`, and mind when it goes past the end of the list.")])],
    escolha(L("Uma faixa de 80% foi calibrada com dois anos de vendas calmas e cobria 81%. No mês em que abriu um concorrente, cobriu **30%**. O que aconteceu?", "An 80% range was calibrated on two years of calm sales and covered 81%. In the month a competitor opened, it covered **30%**. What happened?"),
        [(L("O método conformal estava errado desde o começo", "The conformal method was wrong from the start"), False, L("Ele cumpriu a promessa enquanto o mundo era o mesmo.", "It kept its promise while the world stayed the same.")),
         (L("Foi azar: 30% é normal para uma faixa de 80%", "Bad luck: 30% is normal for an 80% range"), False, L("Num mês inteiro, não é.", "Over a whole month, it isn't.")),
         (L("Os erros novos já não parecem os antigos", "New errors no longer look like the old"), True, L("Calibre de novo com erros recentes e avise quem usa.", "Recalibrate with recent errors and tell whoever uses it."))],
        L("Acompanhe a cobertura mês a mês. Quando ela cai, é o primeiro sinal de que o mundo mudou.", "Track coverage month by month. When it falls, it's the first sign that the world has changed."),
        [L("O que a faixa supõe sobre o futuro?", "What does the range assume about the future?"), L("Que os erros continuam do mesmo tipo.", "That errors stay of the same kind.")]),
    L("Confira a cobertura: 80% prometidos, perto de 80% cumpridos, no horizonte da decisão.", "Check coverage: 80% promised, close to 80% delivered, at the decision's horizon."),
    [escolha(L("Uma faixa de 80% cobriu 99% em 200 datas. O que isso sugere?", "An 80% range covered 99% over 200 dates. What does that suggest?"),
        [(L("Ela é excelente: quanto mais, melhor", "It's excellent: the more the better"), False, L("Larga demais não ajuda a decidir.", "Too wide doesn't help anyone decide.")), (L("Ela está larga demais", "It's too wide"), True, L("Dá para apertar e continuar cumprindo os 80%.", "It can be tightened and still deliver 80%.")), (L("Ela está estreita demais", "It's too narrow"), False, L("Estreita cobriria menos.", "Narrow would cover less."))],
        L("Cobertura boa é a prometida, não a máxima.", "Good coverage is the promised one, not the highest."), [L("Dizer “entre 0 e 1 milhão” acerta sempre.", "Saying “between 0 and 1 million” is always right."), L("E ajuda em quê?", "And what good is that?")])]))

M.append(missao("m10c", L("Convencer a Prefeita", "Convincing the Mayor"), "raposa",
    L("Está bem, aceito o leque. Mas só se ele me disser o que **fazer**. Quantas cadeiras eu alugo para a festa da colheita? Não me venha com “entre 190 e 240”. Eu alugo cadeiras, não intervalos.",
      "Fine, I accept the fan. But only if it tells me what to **do**. How many chairs do I rent for the harvest fair? Don't give me “between 190 and 240”. I rent chairs, not intervals."),
    L("Cada ponta do leque é um **quantil**, e cada decisão pede o seu. Cadeira que falta irrita muito: alugue pelo quantil 90%. Brinde que sobra vai para o lixo: compre pelo 40%.\nPara avaliar a previsão de um quantil existe a **perda de quantil** (*pinball*): errar para o lado caro pesa mais. No quantil 90%, ficar abaixo do real custa 0,9 por unidade; ficar acima, 0,1.\nE **cenário** é outra coisa: uma história com “se”. “Se chover, 120.” Ele não tem chance marcada, a menos que alguém a calcule.",
      "Each end of the fan is a **quantile**, and each decision asks for its own. A missing chair annoys people a lot: rent at the 90% quantile. A leftover souvenir is thrown away: buy at the 40%.\nTo score a quantile forecast there's the **quantile loss** (*pinball*): erring on the costly side weighs more. At the 90% quantile, falling below actual costs 0.9 per unit; going above, 0.1.\nA **scenario** is something else: a story with an “if”. “If it rains, 120.” It has no stated chance, unless someone works it out."),
    [termo(L("Perda de quantil (pinball)", "Quantile loss (pinball)"), L("Medida que pesa diferente o erro para cima e para baixo, conforme o quantil pedido.", "A measure that weighs erring high and low differently, depending on the quantile.")), termo(L("Cenário", "Scenario"), L("Uma previsão com condição: o que acontece **se** tal coisa ocorrer.", "A forecast with a condition: what happens **if** such a thing occurs."))],
    [classificar(L("O que é cada frase?", "What is each sentence?"),
        [("faixa", L("Faixa", "Range")), ("quantil", L("Quantil", "Quantile")), ("cen", L("Cenário", "Scenario"))],
        [(L("“Entre 190 e 240, em 8 de cada 10 festas”", "“Between 190 and 240, at 8 fairs out of 10”"), "faixa"), (L("“Se a estrada fechar, vêm uns 90”", "“If the road closes, about 90 come”"), "cen"), (L("“Com 240 cadeiras, sobra lugar em 9 de cada 10 festas”", "“With 240 chairs, there's room at 9 fairs out of 10”"), "quantil"), (L("“Com o preço antigo, teriam vindo 300”", "“At the old price, 300 would have come”"), "cen")],
        L("A faixa de 80% é o pedaço entre o quantil 10% e o 90%. O cenário começa com uma condição, e a Prefeita adora misturar os dois no discurso.", "The 80% range is the stretch between the 10% and the 90% quantiles. A scenario starts with a condition, and the Mayor loves mixing the two in speeches."),
        [L("Tem um “se”, mesmo escondido?", "Is there an “if”, even a hidden one?"), L("Duas pontas: faixa. Uma ponta: quantil. Condição: cenário.", "Two ends: range. One end: quantile. Condition: scenario.")]),
     python(L("Escreva a perda de quantil média", "Write the average quantile loss"), "pinball.py", """
import numpy as np

def perda(real, previsto, q):
    «# abaixo do real custa q por unidade; acima, 1 - q|# below actual costs q per unit; above, 1 - q»
    falta = np.array(real, dtype=float) - np.array(previsto, dtype=float)
    return np.mean(np.abs(falta))
""", [caso(L("Faltaram 10 no quantil 90%: custa 9", "10 short at the 90% quantile: costs 9"), "import numpy as np\ndef test_falta():\n    assert np.isclose(perda([100], [90], 0.9), 9)", porque=L("Ficar abaixo do real pesa `q`, e não 1.", "Falling below actual weighs `q`, not 1.")),
      caso(L("Sobraram 10 no quantil 90%: custa 1", "10 over at the 90% quantile: costs 1"), "import numpy as np\ndef test_sobra():\n    assert np.isclose(perda([100], [110], 0.9), 1)"),
      caso(L("Com q = 0,5, é metade do MAE", "With q = 0.5, it's half the MAE"), "import numpy as np\ndef test_meio():\n    assert np.isclose(perda([10, 20], [14, 12], 0.5), 3)")],
      """
import numpy as np

def perda(real, previsto, q):
    falta = np.array(real, dtype=float) - np.array(previsto, dtype=float)
    return np.mean(np.where(falta > 0, q * falta, (q - 1) * falta))
""", L("É a conta do jornaleiro em forma de régua. No LightGBM, `objective=\"quantile\"` com `alpha=0.9` treina direto com ela, e cada quantil vira um modelo.", "It's the newsvendor's sum in ruler form. In LightGBM, `objective=\"quantile\"` with `alpha=0.9` trains directly on it, and each quantile becomes a model."),
      [L("Separe os dois lados com `np.where(falta > 0, ..., ...)`.", "Split the two sides with `np.where(falta > 0, ..., ...)`."), L("Falta: `q * falta`. Sobra: `(q - 1) * falta`, que fica positivo.", "Short: `q * falta`. Over: `(q - 1) * falta`, which comes out positive.")])],
    escolha(L("A Prefeita exige um cartaz. Qual frase é **honesta** e ainda assim ajuda a decidir?", "The Mayor demands a poster. Which sentence is **honest** and still helps people decide?"),
        [(L("“Virão 212 pessoas à festa da colheita”", "“212 people will come to the harvest fair”"), False, L("Precisa demais: quase nunca acerta em cheio.", "Too precise: it's hardly ever exactly right.")),
         (L("“O público da festa é impossível de prever”", "“The fair's attendance is impossible to predict”"), False, L("Não é verdade, e não ajuda a alugar cadeira nenhuma.", "Not true, and it won't help rent a single chair.")),
         (L("“Espere de 190 a 240; teremos 240 lugares”", "“Expect 190 to 240; we'll have 240 seats”"), True, L("Faixa e decisão juntas, em nove palavras.", "Range and decision together, in a handful of words."))],
        L("A Prefeita leu, pensou e disse: “240 cadeiras. Isso eu sei alugar”. Vitória.", "The Mayor read it, thought, and said: “240 chairs. That I can rent”. Victory."),
        [L("Procure a frase que traz a dúvida **e** a ação.", "Look for the sentence with both the doubt **and** the action."), L("A faixa e o número de lugares.", "The range and the number of seats.")]),
    L("Entregue a faixa junto com a decisão. Cada custo pede o seu quantil; cenário sempre leva um “se”.", "Deliver the range along with the decision. Each cost asks for its own quantile; a scenario always carries an “if”."),
    [escolha(L("No quantil 90%, qual erro custa mais?", "At the 90% quantile, which error costs more?"),
        [(L("Prever 10 a mais que o real", "Forecasting 10 above actual"), False, L("Custa 0,1 por unidade.", "It costs 0.1 per unit.")), (L("Prever 10 a menos que o real", "Forecasting 10 below actual"), True, L("Custa 0,9 por unidade.", "It costs 0.9 per unit.")), (L("Os dois custam igual", "Both cost the same"), False, L("Só no quantil 50%.", "Only at the 50% quantile."))],
        L("Quantil alto castiga a falta.", "A high quantile punishes shortage."), [L("Para que serve pedir o quantil 90%?", "Why ask for the 90% quantile?"), L("Para quase nunca faltar.", "So you almost never run out.")])], desafio=True))

# ================= 11 Geada =================
M.append(missao("m11a", L("Susto ou mudança?", "A scare or a change?"), "alce",
    L("Uma geada mata a horta numa noite, e na semana seguinte tudo rebrota. Outra chega e não vai mais embora. As duas começam iguais. Eu preciso saber qual é qual **antes** de arrancar as mudas.",
      "One frost kills the garden overnight, and the next week everything sprouts again. Another arrives and never leaves. Both start the same. I need to know which is which **before** pulling up the seedlings."),
    L("Um ponto estranho pode ser quatro coisas:\n- **erro de dado:** dígito a mais, sensor quebrado. Corrija ou deixe vazio;\n- **evento:** aconteceu, e passa. Marque a data, não apague;\n- **calendário:** volta todo ano. Entra como feriado;\n- **mudança de regime:** a série passa a viver em outro lugar. O passado antigo perde valor.\nPara medir “estranho”, use **mediana** e **MAD** (a mediana dos desvios). Média e desvio padrão são puxados pelo próprio ponto estranho, que assim se esconde.",
      "A strange point can be four things:\n- **data error:** an extra digit, a broken sensor. Fix it or leave it empty;\n- **event:** it happened, and it passes. Mark the date, don't delete it;\n- **calendar:** it returns every year. It goes in as a holiday;\n- **regime change:** the series moves to live somewhere else. The old past loses value.\nTo measure “strange”, use the **median** and **MAD** (the median of the deviations). Mean and standard deviation are pulled by the strange point itself, which hides that way."),
    [termo(L("Anomalia", "Anomaly"), L("Ponto que foge muito do que se esperava.", "A point far from what was expected.")), termo(L("Mudança de regime", "Regime change"), L("Quando o comportamento da série muda e não volta.", "When the series' behaviour changes and doesn't go back.")), termo("MAD", L("Mediana dos desvios em relação à mediana. Um valor maluco quase não mexe nela.", "Median absolute deviation. One crazy value barely moves it."))],
    [classificar(L("O que é cada ponto estranho?", "What is each strange point?"),
        [("dado", L("Erro de dado", "Data error")), ("evento", L("Evento que passa", "Passing event")), ("cal", L("Calendário", "Calendar")), ("reg", L("Mudança de regime", "Regime change"))],
        [(L("A padaria vendeu 1.280 pães num dia; no papel está 128", "The bakery sold 1,280 loaves in a day; on paper it says 128"), "dado"), (L("A ponte caiu, e a feira ficou vazia por um fim de semana", "The bridge fell, and the fair was empty for a weekend"), "evento"), (L("Abriu uma estrada nova, e o café vende 14 a mais por dia desde então", "A new road opened, and the café has sold 14 more a day ever since"), "reg"), (L("A farmácia some com todo o antigripal em maio, de novo", "The pharmacy runs out of cold medicine in May, again"), "cal")],
        L("Só o erro de dado se corrige. Os outros três aconteceram, e cada um pede um tratamento.", "Only a data error gets corrected. The other three happened, and each asks for its own treatment."),
        [L("Aconteceu de verdade? Passa? Volta?", "Did it really happen? Does it pass? Does it return?"), L("Estrada nova não fecha na semana que vem.", "A new road won't close next week.")]),
     python(L("Marque os pontos estranhos com **mediana e MAD**. Estranho: mais de `limiar` vezes `1.4826 × MAD` longe da mediana", "Flag strange points with **median and MAD**. Strange: more than `threshold` times `1.4826 × MAD` away from the median"), "geada.py", """
import numpy as np

def anomalias(serie, limiar=3.5):
    serie = np.array(serie, dtype=float)
    centro = np.mean(serie)
    desvio = np.std(serie)
    return [int(i) for i in np.where(np.abs(serie - centro) > limiar * desvio)[0]]
""".replace("centro", "comum"), [caso(L("Acha o dígito a mais", "Finds the extra digit"), "def test_um():\n    assert anomalias([92, 88, 95, 101, 1280, 90, 97]) == [4]", porque=L("O 1.280 puxou a média e inchou o desvio padrão, e ficou escondido atrás deles. Troque por mediana e MAD.", "1,280 pulled the mean and inflated the standard deviation, and hid behind them. Swap in the median and MAD.")),
      caso(L("Dois pontos estranhos não se protegem", "Two strange points don't shield each other"), "def test_dois():\n    assert anomalias([50, 52, 49, 51, 300, 50, 310, 48, 51]) == [4, 6]"),
      caso(L("Série normal: nenhum alarme", "Normal series: no alarm"), "def test_comum():\n    assert anomalias([92, 88, 95, 101, 90, 97, 94]) == []")],
      """
import numpy as np

def anomalias(serie, limiar=3.5):
    serie = np.array(serie, dtype=float)
    comum = np.median(serie)
    desvio = 1.4826 * np.median(np.abs(serie - comum))
    return [int(i) for i in np.where(np.abs(serie - comum) > limiar * desvio)[0]]
""", L("O 1,4826 deixa a MAD na mesma escala do desvio padrão quando os dados são normais. Numa série com estação, aplique isto ao **resto** da decomposição, senão todo sábado vira anomalia.", "The 1.4826 puts MAD on the same scale as the standard deviation when data are normal. On a seasonal series, apply this to the decomposition's **remainder**, or every Saturday becomes an anomaly."),
      [L("Duas trocas: `np.mean` e `np.std`.", "Two swaps: `np.mean` and `np.std`."), L("`comum = np.median(serie)` e `desvio = 1.4826 * np.median(np.abs(serie - comum))`.", "`comum = np.median(serie)` and `desvio = 1.4826 * np.median(np.abs(serie - comum))`.")])],
    escolha(L("A vazão anual do rio Nilo, medida em Assuã de 1871 a 1970. Se você estivesse em 1920 e fosse prever 1921, que passado usaria?", "The Nile's annual flow, measured at Aswan from 1871 to 1970. If you were in 1920 forecasting 1921, which past would you use?"),
        [(L("Todos os anos desde 1871, porque mais dado é melhor", "Every year since 1871, because more data is better"), False, L("Os primeiros anos puxariam a previsão uns 100 pontos para cima.", "The early years would pull the forecast about 100 points too high.")),
         (L("Só os anos depois da queda, perto de 1899", "Only the years after the drop, around 1899"), True, L("Antes a média era perto de 1.100; depois, perto de 850.", "Before it, the average was about 1,100; after, about 850.")),
         (L("Só o último ano, 1920, como num passeio aleatório", "Only the last year, 1920, as in a random walk"), False, L("Aqui a série volta para a média. Um ano só carrega muito susto.", "Here the series returns to its mean. A single year carries too much jolt."))],
        L("Esta é uma das séries mais estudadas do mundo para achar mudança de regime. Mais dado só ajuda quando é do mesmo mundo.", "This is one of the most studied series in the world for finding regime change. More data only helps when it's from the same world."),
        [L("A altura da série é a mesma nas duas metades?", "Is the series' height the same in both halves?"), L("Ela desce um degrau perto de 1899.", "It goes down a step around 1899.")],
        contexto=grafico("nilo", L("Vazão anual do Nilo em Assuã (dados reais)", "Annual flow of the Nile at Aswan (real data)"), marcas=[(28, L("1899", "1899"))])),
    L("Erro de dado se corrige, evento se marca, calendário se modela e mudança de regime aposenta o passado antigo.", "Fix data errors, mark events, model the calendar, and let a regime change retire the old past."),
    [escolha(L("Por que usar a mediana em vez da média para achar um ponto estranho?", "Why use the median instead of the mean to find a strange point?"),
        [(L("Porque a mediana é sempre maior", "Because the median is always larger"), False, L("Pode ser maior ou menor.", "It may be larger or smaller.")), (L("Porque o ponto estranho quase não a move", "Because the strange point barely moves it"), True, L("Ela só olha a posição do meio.", "It only looks at the middle position.")), (L("Porque a média não funciona com inteiros", "Because the mean doesn't work on integers"), False, L("Funciona, sim.", "It does."))],
        L("O suspeito não pode ajudar a escrever a régua.", "The suspect mustn't help write the ruler."), [L("Troque 101 por 1.010. O que muda em cada uma?", "Swap 101 for 1,010. What changes in each?"), L("A média dispara; a mediana fica.", "The mean shoots up; the median stays.")])]))

M.append(missao("m11b", L("O sino antes da nevasca", "The bell before the blizzard"), "groundhog",
    L("Regra de alarme escrita **depois** do problema é desculpa. A Sombra adora: “era óbvio que ia dar errado”. Óbvio quando? Vamos pendurar o sino hoje, com a regra colada nele.",
      "An alarm rule written **after** the trouble is an excuse. The Shadow loves it: “it was obvious this would go wrong”. Obvious when? Let's hang the bell today, with the rule stuck on it."),
    L("Todo modelo envelhece. Para perceber cedo, acompanhe o **erro** dele, e não só a série. Uma regra de alerta tem dois botões:\n- **limiar:** a partir de quantos desvios o erro é estranho;\n- **seguidos:** quantos dias em fila são precisos para tocar.\nSino sensível demais toca à toa, e a cidade para de ouvir. Lento demais, avisa quando já nevou. Escreva também **quem** age e **o que** faz: conferir os dados, voltar ao palpite simples, retreinar.",
      "Every model ages. To notice early, track its **error**, not just the series. An alert rule has two knobs:\n- **threshold:** how many deviations make an error strange;\n- **in a row:** how many consecutive days it takes to ring.\nToo sensitive a bell rings for nothing, and the town stops listening. Too slow, and it warns once the snow has fallen. Also write down **who** acts and **what** they do: check the data, go back to the simple guess, retrain."),
    [termo(L("Alarme falso", "False alarm"), L("O sino tocou e nada tinha mudado.", "The bell rang and nothing had changed.")), termo(L("Monitorar", "Monitor"), L("Acompanhar erro, viés e cobertura depois que o modelo entrou em uso.", "Tracking error, bias and coverage after the model is in use."))],
    [bancada(L("No dia 100 a previsão do pão começou a piorar. Ache uma regra **sem alarme falso** que avise em até **7 dias**", "On day 100 the bread forecast started getting worse. Find a rule with **no false alarms** that warns within **7 days**"), "alerta",
        [param("limiar", L("Erro estranho a partir de", "Strange error starts at"), [op(1.5, "1,5 desvio", "1.5 deviations"), op(2, "2 desvios", "2 deviations"), op(3, "3 desvios", "3 deviations"), op(4, "4 desvios", "4 deviations")], curto=L("Limiar", "Threshold")), param("seguidos", L("Dias seguidos para tocar", "Days in a row to ring"), [op(1, "1"), op(2, "2"), op(3, "3")], curto=L("Seguidos", "In a row"))], ["falsos", "demora"],
        [{"limiar": 2, "seguidos": 1}, {"limiar": 4, "seguidos": 1}, {"limiar": 2, "seguidos": 2}],
        L("Um dia só acima de 2 desvios: avisa em 4 dias, mas tocou 4 vezes à toa antes. Limiar 4: leva um mês. Dois dias **seguidos** acima de 2 quase nunca acontecem por acaso, e o aviso chega em uma semana.", "A single day above 2 deviations: warns in 4 days, but rang 4 times for nothing before that. Threshold 4: takes a month. Two days **in a row** above 2 almost never happen by chance, and the warning comes within a week."),
        [L("Um susto isolado é comum. E dois seguidos?", "A lone scare is common. And two in a row?"), L("Limiar 2 com 2 dias seguidos.", "Threshold 2 with 2 days in a row.")],
        metas=[meta(L("Nenhum alarme falso", "No false alarms"), "falsos", "<=", 0), meta(L("Aviso em até 7 dias", "A warning within 7 days"), "demora", "<=", 7)], fixos={"serie": "erros"},
        contexto=grafico("erros", L("Erro da previsão por dia: real menos previsto", "Forecast error per day: actual minus forecast"), marcas=[(100, L("dia 100", "day 100"))]),
        prever=prever(L("para acabar com os alarmes falsos sem demorar demais, o melhor é…", "to end false alarms without taking too long, it's best to…"), [L("só subir o limiar", "just raise the threshold"), L("pedir dois dias seguidos", "ask for two days in a row"), L("olhar a série, e não o erro", "watch the series, not the error")], 1, L("O acaso raramente repete no dia seguinte. A mudança, sim.", "Chance rarely repeats the next day. A change does."))),
     python(L("Escreva o sino: devolva o **primeiro dia** em que a regra toca, ou `None`", "Write the bell: return the **first day** the rule rings, or `None`"), "sino.py", """
def alerta(erros, limite, seguidos):
    «# toca quando o tamanho do erro passa do limite por vários dias em fila|# rings when the size of the error is over the limit for several days in a row»
    conta = 0
    for dia, erro in enumerate(erros):
        if erro > limite:
            conta += 1
        if conta == seguidos:
            return dia
    return None
""", [caso(L("Dois dias em fila", "Two days in a row"), "def test_fila():\n    assert alerta([0, 9, 9, 0], 5, 2) == 2".replace("fila", "dois")),
      caso(L("Dois dias soltos não tocam", "Two scattered days don't ring"), "def test_longe():\n    assert alerta([9, 0, 0, 9, 0], 5, 2) is None", porque=L("A conta não volta a zero quando o erro se acalma.", "The count doesn't go back to zero when the error calms down.")),
      caso(L("Erro para baixo também conta", "Errors on the low side count too"), "def test_menos():\n    assert alerta([0, -9, -8, 1], 5, 2) == 2", porque=L("Use o tamanho do erro: `abs(erro)`.", "Use the size of the error: `abs(error)`."))],
      """
def alerta(erros, limite, seguidos):
    conta = 0
    for dia, erro in enumerate(erros):
        if abs(erro) > limite:
            conta += 1
        else:
            conta = 0
        if conta == seguidos:
            return dia
    return None
""", L("Nove linhas que você pode pendurar hoje no seu trabalho. Calcule o `limite` com os erros de uma época boa e congele o número.", "Nine lines you could hang up at work today. Work out the `limit` from the errors of a good period and freeze the number."),
      [L("O que deve acontecer com `conta` num dia calmo?", "What should happen to `conta` on a calm day?"), L("Um `else: conta = 0`, e `abs(erro)` no `if`.", "An `else: conta = 0`, and `abs(erro)` in the `if`.")])],
    ordenar(L("O sino tocou na previsão de estoque do hospital. Ponha as ações em ordem", "The bell rang on the hospital's stock forecast. Put the actions in order"),
        [L("Conferir se os dados chegaram certos e completos", "Check whether the data arrived correct and complete"), L("Passar a usar o palpite simples com folga maior, e avisar a equipe", "Switch to the simple guess with a larger margin, and tell the team"), L("Descobrir o que mudou e desde quando", "Find out what changed and since when"), L("Refazer o modelo com o passado que ainda vale e testar contra a referência", "Rebuild the model with the past that still holds and test it against the baseline"), L("Voltar ao modelo e anotar o caso no caderno", "Return to the model and log the case in the notebook")],
        L("Primeiro o dado, porque metade dos alarmes é arquivo quebrado. Depois a segurança: ninguém fica sem soro enquanto se investiga.", "Data first, because half the alarms are a broken file. Then safety: nobody goes without saline while you investigate."),
        [L("O que é mais rápido de conferir? E o que protege as pessoas enquanto isso?", "What's the quickest to check? And what protects people meanwhile?"), L("Dados, proteção, causa, conserto, registro.", "Data, protection, cause, fix, log.")]),
    L("Escreva a regra antes: quanto erro, por quantos dias, quem age e o que faz.", "Write the rule beforehand: how much error, for how many days, who acts and what they do."),
    [escolha(L("O sino toca três vezes por semana e nunca é nada. O maior risco é…", "The bell rings three times a week and it's never anything. The biggest risk is…"),
        [(L("gastar o sino", "wearing out the bell"), False, L("O problema é quem ouve.", "The problem is whoever's listening.")), (L("ninguém ligar quando for de verdade", "being ignored when it's real"), True, L("Alarme demais ensina a ignorar.", "Too many alarms teach people to ignore them.")), (L("o modelo ficar bom demais", "the model becoming too good"), False, L("Alarme não muda o modelo.", "An alarm doesn't change the model."))],
        L("Peça dias seguidos ou suba o limiar.", "Ask for days in a row or raise the threshold."), [L("O que você faz com um alarme de carro que toca toda noite?", "What do you do about a car alarm that goes off every night?"), L("Nada.", "Nothing.")])]))

M.append(missao("m11c", L("Quando o céu esvaziou", "When the sky emptied"), "groundhog",
    L("Esta história é de verdade, e é do Brasil. Em abril de 2020 quase ninguém voou. Todo modelo do mundo disse “sete milhões de passageiros”, porque era o que abril sempre tinha. Vieram quatrocentos mil. Vamos voltar lá, com a cortina fechada.",
      "This story is true, and it's from Brazil. In April 2020 almost nobody flew. Every model in the world said “seven million passengers”, because that's what April always had. Four hundred thousand came. Let's go back there, with the curtain closed."),
    L("Numa quebra, o passado vira um mau professor. O que ajuda:\n- **reagir rápido:** métodos que olham só o agora erram menos do que os que repetem o ano;\n- **marcar** o período para ele não virar estação no ano seguinte;\n- **suspender** a previsão automática e dizer isso com clareza.\nE os modelos prontos, como **Chronos** (Amazon) e **TimesFM** (Google)? Foram treinados com milhares de séries e preveem a sua sem treino. São um bom candidato a mais, na mesma pista e contra a mesma referência. Também não adivinham pandemia.",
      "In a break, the past becomes a bad teacher. What helps:\n- **react fast:** methods that only look at now err less than those repeating last year;\n- **mark** the period so it doesn't become a season next year;\n- **suspend** the automatic forecast and say so clearly.\nAnd ready-made models, such as **Chronos** (Amazon) and **TimesFM** (Google)? They were trained on thousands of series and forecast yours without training. They're one more good candidate, on the same track against the same baseline. They don't foresee pandemics either."),
    [termo(L("Modelo pronto (de fundação)", "Foundation model"), L("Modelo já treinado com muitas séries, que prevê uma série nova sem ajuste. Chronos e TimesFM são exemplos.", "A model already trained on many series that forecasts a new one without fitting. Chronos and TimesFM are examples.")), termo(L("Retreinar", "Retrain"), L("Ajustar o modelo de novo com dados mais recentes.", "Fit the model again with newer data."))],
    [cortina(L("Passageiros de avião no Brasil, de 2020 a 2021, três meses por vez. **Repetir o ano passado** ou **repetir o último mês**?", "Air passengers in Brazil, 2020 to 2021, three months at a time. **Repeat last year** or **repeat last month**?"), "voos", 3, [("sazonal", L("Repetir o ano passado", "Repeat last year")), ("ultimo", L("Repetir o último mês", "Repeat last month"))], 1,
        L("Em tempos normais, repetir o ano é o melhor palpite desta série. Na quebra, ele errou 3,8 milhões por mês, e o último mês errou 1,8. Nenhum dos dois viu abril chegar. A referência certa também muda quando o mundo muda.", "In normal times, repeating last year is this series' best guess. In the break, it was off by 3.8 million a month, and last month by 1.8. Neither saw April coming. The right baseline changes too when the world does."),
        [L("Abra as seis datas. Veja a de abril de 2020.", "Open all six dates. Look at April 2020."), L("Compare as médias no fim da tabela.", "Compare the averages at the end of the table.")], cortes=6, pula=65, hist=36, porque=L("Depois da queda, “o ano passado” era um mundo que não existia mais.", "After the fall, “last year” was a world that no longer existed.")),
     multipla(L("Estamos em 2022, e a aviação voltou. Você vai retreinar o modelo mensal. O que fazer com **2020 e 2021**?", "It's 2022, and flying is back. You're retraining the monthly model. What do you do with **2020 and 2021**?"),
        [(L("Marcar o período, para abril de 2020 não virar estação", "Mark the period, so April 2020 doesn't become a season"), True), (L("Apagar os dois anos do arquivo original", "Delete both years from the original file"), False), (L("Testar se o nível de antes voltou mesmo", "Test whether the earlier level has really returned"), True), (L("Deixar como está, porque o modelo se vira sozinho", "Leave it as is, because the model copes on its own"), False), (L("Medir o erro só em datas depois da volta", "Measure the error only on dates after the recovery"), True)],
        L("O arquivo original nunca se apaga. Marque, teste e julgue o modelo no mundo em que ele vai trabalhar.", "The original file is never deleted. Mark, test, and judge the model in the world it will work in."),
        [L("O modelo sazonal vai procurar um abril parecido. Qual vai achar?", "The seasonal model will look for a similar April. Which one will it find?"), L("São três certas.", "Three are right.")])],
    escolha(L("Um estudo de dezembro de 2026 com **mil séries semanais do varejo** encontrou empate em acerto entre Chronos-2, TimesFM-2.5, AutoARIMA e N-HiTS, com custos muito diferentes. O que levar para o seu trabalho?", "A December 2026 study on **a thousand weekly retail series** found a tie in accuracy between Chronos-2, TimesFM-2.5, AutoARIMA and N-HiTS, at very different costs. What do you take to your own work?"),
        [(L("Usar sempre o mais novo, porque empatou gastando mais", "Always use the newest, since it tied while costing more"), False, L("Empatar gastando mais é perder.", "Tying while spending more is losing.")),
         (L("Ignorar os modelos prontos, porque não venceram", "Ignore ready-made models, since they failed to win"), False, L("Empatar sem treino nenhum é notável, e útil quando há pouco passado.", "Tying with no training at all is remarkable, and useful when there's little history.")),
         (L("Testar um de cada na sua série, e pesar o custo", "Test one of each on your series, and weigh the cost"), True, L("O resultado vale para aquelas mil séries. A sua pode ser outra história.", "The result holds for those thousand series. Yours may be another story."))],
        L("Fonte: arXiv 2612.08361, lida em 29/12/2026. Este campo muda rápido: confira a data de tudo que ler.", "Source: arXiv 2612.08361, read on 29 Dec 2026. This field moves fast: check the date on everything you read."),
        [L("As séries do estudo são iguais às suas?", "Are the study's series like yours?"), L("Talvez não. O que decide, então?", "Maybe not. So what decides?")],
        contexto=caderno("chronos.ipynb", L("Experimente um modelo pronto", "Try a ready-made model"), L("O caderno roda o Chronos na série dos voos, ao lado do palpite simples e do AutoARIMA, nas mesmas datas.", "The notebook runs Chronos on the flights series, next to the simple guess and AutoARIMA, on the same dates."))),
    L("Na quebra, reaja rápido, avise e marque o período. Modelo pronto entra na mesma corrida que os outros.", "In a break, react fast, say so and mark the period. A ready-made model joins the same race as the rest."),
    [escolha(L("O modelo sazonal previu um abril de 2021 quase vazio. Por quê?", "The seasonal model forecast a nearly empty April 2021. Why?"),
        [(L("Abril sempre foi um mês fraco para voar", "April was always a weak month for flying"), False, L("Antes de 2020 ele passava de 7 milhões.", "Before 2020 it was over 7 million.")), (L("Ele repetiu abril de 2020", "It repeated April 2020"), True, L("A quebra virou estação.", "The break became a season.")), (L("O modelo sabia da segunda onda", "The model knew about the second wave"), False, L("Ele só conhece o passado da série.", "It only knows the series' past."))],
        L("Por isso se marca o período.", "That's why you mark the period."), [L("O que o palpite sazonal faz?", "What does the seasonal guess do?"), L("Copia o mesmo mês do ano anterior.", "It copies the same month of the previous year.")])], desafio=True))

# ================= 12 Almanaque =================
M.append(missao("m12a", L("A conta que precisa fechar", "The sum that has to add up"), "alce",
    L("A cidade previu 1.000 cestas. As quatro lojas, somadas, pediram 1.250. Alguém vai ficar com 250 cestas no colo, e costuma ser eu. Por que a soma das partes não dá o todo?",
      "The town forecast 1,000 baskets. The four shops, added together, ordered 1,250. Someone will be stuck with 250 baskets, and it's usually me. Why don't the parts add up to the whole?"),
    L("Previsões em níveis diferentes (loja, cidade, país) raramente somam certo, porque cada uma foi feita por si. Juntar tudo se chama **reconciliar**:\n- **de baixo para cima:** some as lojas. Guarda o detalhe, mas carrega o barulho de cada uma;\n- **de cima para baixo:** reparta a previsão da cidade. Calma, mas pode apagar uma loja que cresce;\n- **combinada** (MinT): ajusta todos os níveis, pesando pelo erro de cada um.\nO total costuma ser mais fácil de prever que as partes: os sustos se cancelam.",
      "Forecasts at different levels (shop, town, country) rarely add up, because each was made on its own. Making them agree is called **reconciling**:\n- **bottom-up:** add up the shops. Keeps the detail but carries each one's noise;\n- **top-down:** split the town's forecast. Calm, but it may erase a growing shop;\n- **combined** (MinT): adjusts every level, weighing by each one's error.\nThe total is usually easier to forecast than the parts: the jolts cancel out."),
    [termo(L("Hierarquia", "Hierarchy"), L("Séries que se somam em outra: lojas formam a cidade.", "Series that add up into another: shops make up the town.")), termo(L("Reconciliar", "Reconcile"), L("Ajustar as previsões para as partes somarem o todo.", "Adjust forecasts so the parts add up to the whole."))],
    [python(L("Reconcilie **de cima para baixo**: mantenha a proporção entre as lojas e faça a soma dar o total da cidade", "Reconcile **top-down**: keep the proportion between shops and make them add up to the town's total"), "fechar.py", """
def reconciliar(lojas, cidade):
    «# lojas: {nome: previsão}   cidade: previsão do total|# shops: {name: forecast}   town: forecast of the total»
    return lojas
""", [caso(L("As partes somam o todo", "The parts add up to the whole"), "def test_soma():\n    r = reconciliar({'a': 500, 'b': 300, 'c': 200, 'd': 250}, 1000)\n    assert abs(sum(r.values()) - 1000) < 1e-9", porque=L("A soma continua em 1.250. Multiplique cada loja por total ÷ soma das lojas.", "The sum is still 1,250. Multiply each shop by total ÷ sum of the shops.")),
      caso(L("A proporção entre as lojas não muda", "The proportion between shops doesn't change"), "def test_proporcao():\n    r = reconciliar({'a': 500, 'b': 250}, 600)\n    assert r == {'a': 400, 'b': 200}"),
      caso(L("O dicionário original fica como estava", "The original dictionary stays as it was"), "def test_antes():\n    lojas = {'a': 10}\n    reconciliar(lojas, 5)\n    assert lojas == {'a': 10}")],
      """
def reconciliar(lojas, cidade):
    fator = cidade / sum(lojas.values())
    return {nome: previsto * fator for nome, previsto in lojas.items()}
""", L("1.000 ÷ 1.250 = 0,8. Todas encolhem 20%, inclusive a loja que estava certa. É o preço da simplicidade, e o motivo de existirem métodos combinados.", "1,000 ÷ 1,250 = 0.8. Everyone shrinks 20%, including the shop that was right. That's the price of simplicity, and why combined methods exist."),
      [L("Por quanto multiplicar 1.250 para dar 1.000?", "What do you multiply 1,250 by to get 1,000?"), "`fator = cidade / sum(lojas.values())`."]),
     escolha(L("Três lojas andam iguais há anos. A quarta ganhou um bairro novo e dobra a cada seis meses. Qual caminho serve melhor?", "Three shops have been steady for years. The fourth got a new neighbourhood and doubles every six months. Which route works best?"),
        [(L("De cima para baixo, com a proporção do ano passado", "Top-down, with last year's proportions"), False, L("Daria à quarta loja uma fatia do tempo em que ela era pequena.", "It would give the fourth shop a slice from when it was small.")),
         (L("De baixo para cima, com a quarta prevista à parte", "Bottom-up, with the fourth forecast separately"), True, L("A novidade mora numa loja só. É nesse nível que ela aparece.", "The news lives in one shop. That's the level where it shows.")),
         (L("Prever só a cidade e dividir em quatro partes iguais", "Forecast only the town and split it into four equal parts"), False, L("As lojas nunca foram iguais.", "The shops were never equal."))],
        L("Preveja no nível em que a história acontece. Depois confira se a soma faz sentido para a cidade.", "Forecast at the level where the story happens. Then check that the sum makes sense for the town."),
        [L("Em que nível a mudança está acontecendo?", "At which level is the change happening?"), L("Numa loja só.", "In a single shop.")])],
    numero(L("Cada uma de **4 lojas** erra por volta de **10 cestas**, cada uma por um motivo próprio, sem ligação. Qual é o erro típico do **total**? (os erros sem ligação se somam ao quadrado)", "Each of **4 shops** is off by about **10 baskets**, each for its own unrelated reason. What's the typical error of the **total**? (unrelated errors add up in squares)"), 20,
        L("√(10² × 4) = **20**, e não 40. Em proporção, o total erra metade do que erra cada loja. Se as quatro erram **juntas**, porque choveu na cidade toda, aí sim dá 40.", "√(10² × 4) = **20**, not 40. In proportion, the total is off by half as much as each shop. If all four err **together**, because it rained across town, then it is 40."),
        [L("Some os quadrados e tire a raiz.", "Add the squares and take the root."), "√400."], tolerancia=0.05, unidade=L("cestas", "baskets"), rotulo=L("Erro do total", "Error of the total")),
    L("As partes precisam somar o todo. Preveja no nível em que a história acontece e reconcilie o resto.", "The parts must add up to the whole. Forecast at the level where the story happens, and reconcile the rest."),
    [escolha(L("As lojas somam 480 e a previsão da cidade é 600. De cima para baixo, uma loja com 120 passa a…", "The shops add up to 480 and the town's forecast is 600. Top-down, a shop with 120 becomes…"),
        [("150", True, "120 × 600 ÷ 480."), ("96", False, L("Encolheu em vez de crescer.", "It shrank instead of growing.")), ("240", False, L("Somou a diferença inteira numa loja só.", "You gave the whole difference to one shop."))],
        L("Fator 1,25 para todas.", "A factor of 1.25 for everyone."), ["600 ÷ 480.", "120 × 1,25."])]))

M.append(missao("m12b", L("O bilhete que vai junto", "The note that goes with it"), "raposa",
    L("Recebi sua previsão. Linda! Uma planilha com uma coluna. Duas perguntas: de quando é, e quem conserta quando ela errar? Silêncio? Pois é. Até eu sei que falta alguma coisa.",
      "I received your forecast. Beautiful! A spreadsheet with one column. Two questions: when is it from, and who fixes it when it's wrong? Silence? Well then. Even I can tell something is missing."),
    L("Uma previsão entregue precisa de um **bilhete**:\n- **para qual decisão** serve e até quando vale;\n- a **data de corte** e de onde vieram os dados;\n- a **faixa**, e não só o número;\n- o erro no teste **ao lado da referência**;\n- o que ela **não sabe**: promoção, obra, greve;\n- **quem** revê, quando, e qual alerta toca antes.\nE guarde cada previsão **como foi entregue**. Sem isso, ninguém consegue medir o acerto depois, e a Sombra reescreve a história.",
      "A delivered forecast needs a **note**:\n- **which decision** it serves and until when it's valid;\n- the **cut date** and where the data came from;\n- the **range**, not just the number;\n- the test error **next to the baseline**;\n- what it **doesn't know**: sales, roadworks, strikes;\n- **who** reviews it, when, and which alert rings sooner.\nAnd keep every forecast **as delivered**. Without that, nobody can measure its accuracy later, and the Shadow rewrites history."),
    [termo(L("Registro de previsões", "Forecast log"), L("Guardar o que foi previsto, quando e com qual versão, sem nunca sobrescrever.", "Keeping what was forecast, when and with which version, never overwriting.")), termo(L("Data de corte", "Cut date"), L("O último dia de dados que a previsão conhecia.", "The last day of data the forecast knew about."))],
    [multipla(L("Qual bilhete está faltando? Marque o que **precisa** ser acrescentado a esta entrega", "What's missing from the note? Mark what **must** be added to this delivery"),
        [(L("A faixa de cada mês, com a chance prometida", "Each month's range, with the promised chance"), True), (L("O erro da referência nas mesmas datas", "The baseline's error on the same dates"), True), (L("A cor do gráfico usada na reunião", "The chart colour used in the meeting"), False), (L("Quem revê e quando", "Who reviews it and when"), True), (L("O nome de todos os modelos que perderam", "The name of every model that lost"), False)],
        L("“Erro de 13 caixas” não diz nada sem o palpite simples ao lado (29). E sem dono nem data de revisão, a previsão envelhece sozinha.", "“Error of 13 crates” says nothing without the simple guess next to it (29). And with no owner and no review date, the forecast ages alone."),
        [L("Compare com a lista da ideia.", "Compare with the list in the idea."), L("São três.", "There are three.")],
        contexto=nota(L("Previsão de lenha, janeiro a dezembro de 2026. Dados do armazém até 31/12/2025. Serve para a compra de toras. Holt-Winters, erro médio de 13 caixas no teste. Não considera a nova serraria.", "Firewood forecast, January to December 2026. Warehouse data up to 31 Dec 2025. Used for buying logs. Holt-Winters, average test error of 13 crates. Doesn't account for the new sawmill."), L("O bilhete", "The note"))),
     python(L("Escreva `escolher`: o método com menor erro médio, mas só se vencer a referência por **5% ou mais**. Senão, fique com a referência", "Write `choose`: the method with the lowest mean error, but only if it beats the baseline by **5% or more**. Otherwise, keep the baseline"), "escolher.py", """
def escolher(erros):
    «# erros: {nome: [erro em cada data]}   a referência se chama "referencia"|# errors: {name: [error at each date]}   the baseline is called "baseline"»
    medias = {nome: sum(v) / len(v) for nome, v in erros.items()}
    return min(medias, key=medias.get)
""", [caso(L("Um vencedor claro é escolhido", "A clear winner is chosen"), "def test_vence():\n    assert escolher({'«referencia|baseline»': [30, 28], 'hw': [13, 14], 'ses': [25, 24]}) == 'hw'"),
      caso(L("Por 2%, não compensa trocar", "At 2%, switching isn't worth it"), "def test_perto():\n    assert escolher({'«referencia|baseline»': [100, 100], 'hw': [98, 98]}) == '«referencia|baseline»'", porque=L("2% de ganho em poucas datas pode ser sorte, e o modelo novo dá trabalho para manter.", "A 2% gain over a few dates may be luck, and a new model takes work to maintain.")),
      caso(L("Se todos perdem, fica a referência", "If everyone loses, the baseline stays"), "def test_todos():\n    assert escolher({'«referencia|baseline»': [10, 10], 'hw': [12, 12]}) == '«referencia|baseline»'")],
      """
def escolher(erros):
    medias = {nome: sum(v) / len(v) for nome, v in erros.items()}
    melhor = min(medias, key=medias.get)
    if medias[melhor] <= 0.95 * medias["«referencia|baseline»"]:
        return melhor
    return "«referencia|baseline»"
""", L("Os 5% não são lei: são o preço que você aceita pagar por um modelo a mais para cuidar. Decida esse número **antes** de ver os resultados.", "The 5% isn't a law: it's the price you accept for one more model to look after. Decide that number **before** seeing the results."),
      [L("Guarde o melhor e compare com a referência antes de devolver.", "Keep the best and compare it with the baseline before returning."), L("`medias[melhor] <= 0.95 * medias[...]`, com o nome da referência entre colchetes.", "`medias[melhor] <= 0.95 * medias[...]`, with the baseline's name inside the brackets.")])],
    escolha(L("Em março, a previsão de janeiro foi “corrigida” no arquivo com os dados novos. Em dezembro, o erro anual saiu quase zero. Qual é o problema?", "In March, January's forecast was “corrected” in the file using new data. In December, the yearly error came out near zero. What's the problem?"),
        [(L("Nenhum: corrigir previsão antiga é boa prática", "None: correcting old forecasts is good practice"), False, L("Corrige-se a próxima. A antiga é registro do que foi dito.", "You correct the next one. The old one is a record of what was said.")),
         (L("Mediu-se um passado reescrito depois", "A rewritten past was measured, not the forecast"), True, L("É vazamento outra vez, agora no relatório.", "It's leakage again, now in the report.")),
         (L("Faltou usar o RMSE no lugar do erro médio", "RMSE should have been used instead of the average error"), False, L("Nenhuma régua conserta um registro apagado.", "No ruler fixes an erased record."))],
        L("Cada versão ganha uma linha nova, com data. Nada se sobrescreve.", "Each version gets a new row, with a date. Nothing is overwritten."),
        [L("O que as pessoas tinham em mãos em janeiro?", "What did people have in hand in January?"), L("A versão antiga. É ela que se mede.", "The old version. That's the one you measure.")]),
    L("Entregue com data de corte, faixa, referência, limites e dono. Guarde cada versão como saiu.", "Deliver with a cut date, a range, a baseline, limits and an owner. Keep every version as it went out."),
    [escolha(L("Qual informação permite saber se houve vazamento, meses depois?", "Which piece of information lets you check for leakage months later?"),
        [(L("A data de corte dos dados", "Its data cut date"), True, L("Com ela se confere o que existia na hora.", "With it you can check what existed at the time.")), (L("O nome do modelo", "The model's name"), False, L("Qualquer modelo pode vazar.", "Any model can leak.")), (L("O tamanho do arquivo", "The file's size"), False, L("Não diz nada sobre datas.", "It says nothing about dates."))],
        L("Sem data de corte, não há como auditar.", "Without a cut date, there's no way to audit."), [L("Vazamento é usar o que não existia ainda.", "Leakage is using what didn't exist yet."), L("Ainda, quando?", "Yet, when?")])]))

M.append(missao("m12c", L("A coragem de ficar com o simples", "The courage to keep it simple"), "groundhog",
    L("Última página. Você conhece suavização, ARIMA, Prophet, árvores e leque. Está com uma vontade danada de usar tudo, eu sei. Agora a prova de verdade: saber **não** usar.",
      "Last page. You know smoothing, ARIMA, Prophet, trees and fans. You're itching to use it all, I know. Now for the real exam: knowing when **not** to."),
    L("Três perguntas antes de publicar:\n1. O modelo **venceu** a referência, nas mesmas datas, por uma folga que paga o trabalho?\n2. A previsão **muda** alguma decisão? Se a compra é a mesma com ou sem ela, não gaste.\n3. O custo de errar é **suportável**? Há decisão em que a resposta certa é guardar folga, e não prever melhor.\nFicar com o palpite simples depois de testar não é desistir. É um resultado, e dos bons.",
      "Three questions before publishing:\n1. Did the model **beat** the baseline, on the same dates, by a margin that pays for the work?\n2. Does the forecast **change** any decision? If the order is the same with or without it, don't bother.\n3. Is the cost of being wrong **bearable**? For some decisions the right answer is to keep a margin, not to forecast better.\nKeeping the simple guess after testing isn't giving up. It's a result, and a good one."),
    [termo(L("Valor da previsão", "Forecast value"), L("Quanto a decisão melhora por causa dela, descontado o trabalho de mantê-la.", "How much the decision improves because of it, minus the work of maintaining it."))],
    [bancada(L("Passageiros no Brasil hoje, **12 meses** à frente, três cortes. Qual método você publica? Chegue a um erro de até **0,40 milhão**", "Passengers in Brazil today, **12 months** ahead, three cuts. Which method do you publish? Reach an error of up to **0.40 million**"), "prever",
        [param("metodo", L("Método", "Method"), [op("hw", "Holt-Winters ajustado sozinho", "Self-tuned Holt-Winters"), op("ses", "Suavização simples", "Simple smoothing"), op("movel", "Média de 12 meses", "12-month average"), op("sazderiva", "Ano passado + crescimento", "Last year + growth"), op("sazonal", "Repetir o ano passado", "Repeat last year")])], ["mae", "maeref", "ganho"],
        [{"metodo": "hw"}, {"metodo": "sazderiva"}, {"metodo": "sazonal"}],
        L("O palpite simples ganhou de todos: 0,39, contra 0,47 do Holt-Winters. A queda de 2020 ainda confunde quem aprende tendência. Os números são reais, da ANAC, e este resultado vale até alguém vencê-lo de forma justa. Talvez você, com o que aprendeu no mundo 11.", "The simple guess beat them all: 0.39, against 0.47 for Holt-Winters. The 2020 fall still confuses anything that learns a trend. The numbers are real, from Brazil's aviation agency, and this result stands until someone beats it fairly. Maybe you, with what you learned in world 11."),
        [L("Olhe a coluna do ganho: está negativa?", "Look at the gain column: is it negative?"), L("Experimente o mais simples de todos.", "Try the simplest of all.")],
        metas=[meta(L("Erro médio de até 0,40 milhão por mês", "Average error of up to 0.40 million a month"), "mae", "<=", .40)], graf="linha", fixos={"serie": "voos", "h": 12, "cortes": 3, "auto": True, "k": 12, "alfa": .3}),
     classificar(L("Publicar, ficar com o simples ou não prever?", "Publish, keep it simple, or don't forecast?"),
        [("pub", L("Publicar o modelo", "Publish the model")), ("simples", L("Ficar com o palpite simples", "Keep the simple guess")), ("nao", L("Não prever: guardar folga", "Don't forecast: keep a margin"))],
        [(L("SARIMAX da pista: erra 24, contra 46 da referência, e define a equipe do dia", "Slope SARIMAX: off by 24, against 46 for the baseline, and it sets the day's staff"), "pub"), (L("Rede neural da padaria: erra 5,5, contra 5,6 da referência, e custa caro", "Bakery neural net: off by 5.5, against 5.6 for the baseline, and it's expensive"), "simples"),
         (L("Dia exato em que o gerador do hospital vai quebrar", "The exact day the hospital generator will break down"), "nao"), (L("LightGBM dos itens de estação: erro cai para um terço e muda a compra", "LightGBM on seasonal items: error drops to a third and changes the order"), "pub")],
        L("Para o gerador, ninguém acerta o dia. Ter um segundo gerador resolve melhor que qualquer modelo.", "Nobody gets the generator's day right. A second generator solves it better than any model."),
        [L("O ganho paga o trabalho? A decisão muda?", "Does the gain pay for the work? Does the decision change?"), L("Um caso não tem conserto com previsão: precisa de reserva.", "One case can't be fixed by forecasting: it needs a backup.")])],
    escolha(L("Um cliente paga bem para você “prever a loteria com IA”. Ele tem 20 anos de sorteios, limpos e completos. O que você faz?", "A client pays well for you to “predict the lottery with AI”. They have 20 years of draws, clean and complete. What do you do?"),
        [(L("Recuso e explico: sorteios não deixam pegada", "Decline and explain: draws leave no footprints"), True, L("A ACF dá toda dentro da faixa. Não há passado que ajude.", "The ACF stays entirely inside the band. No past can help.")),
         (L("Aceito, com uma faixa de 80% em cada número", "Accept, with an 80% range on each number"), False, L("A faixa honesta seria “qualquer número”.", "The honest range would be “any number”.")),
         (L("Aceito, se ele juntar mais vinte anos de dados", "Accept, if they gather another twenty years of data"), False, L("Mais sorteio continua sendo sorteio.", "More draws are still draws."))],
        L("Dizer “isto não dá para prever” é parte do trabalho. Foi a frase que eu mais demorei para aprender.", "Saying “this can't be predicted” is part of the job. It's the sentence I took longest to learn."),
        [L("Que pegada um sorteio deixa no seguinte?", "What footprint does one draw leave on the next?"), L("Nenhuma.", "None.")]),
    L("Publique só o que vence a referência com folga e muda uma decisão. O simples, testado, também é resposta.", "Publish only what beats the baseline comfortably and changes a decision. Simple, once tested, is an answer too."),
    [escolha(L("O modelo novo ganha da referência por 30%, mas a compra é feita por contrato fixo anual. Vale publicar?", "The new model beats the baseline by 30%, but the purchase is on a fixed yearly contract. Is it worth publishing?"),
        [(L("Sim: 30% é muito ganho", "Yes: 30% is a big gain"), False, L("Ganho em quê, se nada muda?", "A gain in what, if nothing changes?")), (L("Ainda não: nenhuma decisão muda com ela", "Not yet: no decision changes because of it"), True, L("Guarde para a renovação do contrato.", "Keep it for when the contract is renewed.")), (L("Nunca: contrato e previsão não combinam", "Never: contracts and forecasts don't mix"), False, L("Na renovação, ela vale ouro.", "At renewal, it's worth gold."))],
        L("O valor está na decisão.", "The value is in the decision."), [L("O que alguém faria diferente?", "What would anyone do differently?"), L("Hoje, nada.", "Today, nothing.")])], desafio=True))

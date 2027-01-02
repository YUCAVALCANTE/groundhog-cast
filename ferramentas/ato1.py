"""Parte 1, Inverno: Primeira dobra, Estações e Cortina."""
from conteudo import *
M = []
PAES, PESSOAS = L("pães", "loaves"), L("pessoas", "people")

# ================= 01 Primeira dobra =================
M.append(missao("m01a", L("O pão de amanhã", "Tomorrow's bread"), "groundhog",
    L("Oi. Eu sou a Groundhog, a marmota que todo ano diz quando acaba o inverno. Erro mais do que acerto, e cansei de inventar desculpa. Comprei um caderno e vou aprender a prever direito. Começa pela padaria: quantos pães fazer **amanhã**, segunda-feira?",
      "Hi. I'm Groundhog, the one who says every year when winter ends. I'm wrong more often than right, and I'm tired of making excuses. I bought a notebook and I'm going to learn to forecast properly. Let's start at the bakery: how many loaves to bake **tomorrow**, Monday?"),
    L("Uma **série temporal** é uma lista de medidas em ordem de data. A ordem importa: trocar dois dias de lugar muda a história.\nA previsão mais barata que existe é **repetir**. A pergunta é: repetir o quê?\n- o dia de ontem;\n- a média de tudo;\n- o mesmo dia da semana passada.",
      "A **time series** is a list of measurements in date order. The order matters: swap two days and the story changes.\nThe cheapest forecast there is is to **repeat**. The question is: repeat what?\n- yesterday;\n- the average of everything;\n- the same day last week."),
    [termo(L("Série temporal", "Time series"), L("Medidas da mesma coisa, em ordem de data: vendas por dia, chuva por mês.", "Measurements of the same thing in date order: sales per day, rain per month.")),
     termo(L("Previsão", "Forecast"), L("Um valor dito antes de acontecer, para ser comparado depois com o que aconteceu.", "A value stated before it happens, to be compared later with what happened."))],
    [escolha(L("Hoje é domingo. Quantos pães você prevê para **segunda**?", "Today is Sunday. How many loaves do you forecast for **Monday**?"),
        [(L("152, igual a ontem, que é a informação mais nova", "152, same as today, which is the newest information"), False, L("Domingo vende muito mais que segunda. Na segunda saíram 105: você erraria por 47.", "Sunday sells far more than Monday. Monday sold 105: you'd be off by 47.")),
         (L("126, a média da semana inteira, para não arriscar", "126, the average of the whole week, to be safe"), False, L("A média mistura sábado com segunda. Na segunda saíram 105: você erraria por 21.", "The average mixes Saturday with Monday. Monday sold 105: you'd be off by 21.")),
         (L("100, igual à segunda-feira passada", "100, same as last Monday"), True, L("Saíram 105. Você errou por 5, só olhando para o dia certo do caderno.", "It sold 105. You were off by 5, just by looking at the right day in the notebook."))],
        L("Você acabou de fazer uma previsão que funciona bem, sem conta nenhuma. Ela tem nome: **ingênua sazonal**. Muito modelo caro perde para ela, e por isso ela vai nos acompanhar até o fim.",
          "You just made a forecast that works well, with no sums at all. It has a name: **seasonal naive**. Plenty of expensive models lose to it, so it'll stay with us to the end."),
        [L("Olhe o desenho: o que as segundas têm em comum?", "Look at the chart: what do the Mondays have in common?"), L("Ache a segunda-feira passada no gráfico e leia o valor dela.", "Find last Monday on the chart and read its value.")],
        contexto=grafico("pao", L("As duas últimas semanas da padaria", "The bakery's last two weeks"), ultimos=14, ate=175)),
     desenhar(L("Agora a semana inteira. Desenhe a sua previsão e abra a cortina. Erre no máximo **12 pães por dia**, em média", "Now the whole week. Draw your forecast and open the curtain. Be off by at most **12 loaves a day**, on average"), "pao", 7, 12,
        L("Quem repete o desenho da semana passada erra uns 5 pães por dia. O que sobra é o imprevisto, que ninguém desenha.", "Whoever repeats last week's shape is off by about 5 loaves a day. What's left is the unexpected, which nobody can draw."),
        [L("O passado está à esquerda da cortina. Que forma se repete a cada sete dias?", "The past is left of the curtain. Which shape repeats every seven days?"), L("Copie a última semana, dia por dia: baixo de segunda a quinta, alto de sexta a domingo.", "Copy the last week, day by day: low from Monday to Thursday, high from Friday to Sunday.")])],
    escolha(L("Uma sorveteria anota o total vendido por **mês**. Estamos no fim de junho, começo do frio. Qual é o palpite mais simples para **julho**?", "An ice cream shop logs total sales per **month**. It's the end of June and winter is starting where it is, in southern Brazil. What's the simplest guess for **July**?"),
        [(L("Repetir o total de junho, que acabou de sair", "Repeat June's total, which just came in"), False, L("Junho ainda teve dias quentes. Quem manda aqui é o mês do ano.", "June still had warm days. Here the month of the year is in charge.")),
         (L("Repetir o total de julho do ano passado", "Repeat July's total from last year"), True, L("A mesma ideia da padaria, com outro relógio: lá o ciclo tem 7 dias, aqui tem 12 meses.", "Same idea as the bakery, on another clock: there the cycle is 7 days, here it's 12 months.")),
         (L("Repetir a média dos últimos doze meses", "Repeat the average of the last twelve months"), False, L("Ela carrega o verão inteiro e vai sobrar muito sorvete.", "It carries the whole summer, and a lot of ice cream will be left over."))],
        L("Antes de repetir, pergunte qual é o ciclo: a semana, o mês ou o ano.", "Before repeating, ask which cycle applies: week, month or year."),
        [L("Julho se parece com qual mês que já passou?", "Which past month does July look like?"), L("Com a mesma época do ano.", "The same time of year.")]),
    L("O primeiro palpite é repetir o mesmo ponto do último ciclo. Qualquer modelo tem de fazer melhor que isso.", "The first guess is to repeat the same point of the last cycle. Any model has to do better than that."),
    [escolha(L("Uma academia enche às segundas e esvazia aos domingos. Para prever a próxima quarta, qual é o palpite simples?", "A gym fills up on Mondays and empties on Sundays. To forecast next Wednesday, what's the simple guess?"),
        [(L("O movimento de terça", "Tuesday's turnout"), False, L("Terça é outro dia do ciclo.", "Tuesday is another point of the cycle.")), (L("O movimento da quarta passada", "Last Wednesday's turnout"), True, L("Mesmo ponto do ciclo de sete dias.", "Same point of the seven-day cycle.")), (L("A média do mês inteiro", "The whole month's average"), False, L("Mistura segunda cheia com domingo vazio.", "It mixes full Mondays with empty Sundays."))],
        L("Mesmo dia do ciclo anterior.", "Same day of the previous cycle."), [L("Qual é o ciclo?", "What's the cycle?"), L("Sete dias.", "Seven days.")])]))

M.append(missao("m01b", L("O caderno molhado", "The wet notebook"), "groundhog",
    L("Caiu neve derretida no caderno da padaria. Um dia sumiu, outro foi anotado duas vezes e a ordem ficou trocada. A Sombra já chegou: “preenche com qualquer coisa, ninguém vai notar”. Eu vou notar.",
      "Melted snow got on the bakery's notebook. One day is gone, another was written down twice and the order is scrambled. The Shadow has already turned up: “fill it in with anything, nobody will notice”. I will."),
    L("Quase todo método espera uma série **regular**: um valor por período, em ordem, sem pular data. Para chegar lá:\n1. pôr em ordem de data;\n2. resolver as **repetições** com uma regra escrita;\n3. criar a linha das datas que faltam e deixar o valor **vazio**.\nVazio não é zero. Zero quer dizer “abriu e não vendeu”. Vazio quer dizer “não sei”.",
      "Almost every method expects a **regular** series: one value per period, in order, with no date skipped. To get there:\n1. sort by date;\n2. settle **duplicates** with a written rule;\n3. create a row for each missing date and leave its value **empty**.\nEmpty isn't zero. Zero means “open and sold nothing”. Empty means “I don't know”."),
    [termo(L("Frequência", "Frequency"), L("De quanto em quanto tempo se mede: por hora, dia, semana, mês.", "How often you measure: hourly, daily, weekly, monthly.")),
     termo(L("Buraco", "Gap"), L("Uma data que devia existir e não tem valor. Em Python costuma virar `None` ou `nan`.", "A date that should exist and has no value. In Python it usually becomes `None` or `nan`."))],
    [classificar(L("O que fazer com cada achado do caderno?", "What should be done with each find in the notebook?"),
        [("vazio", L("Deixar vazio e marcar", "Leave empty and mark")), ("zero", L("Anotar zero", "Write zero")), ("um", L("Ficar com uma só", "Keep just one"))],
        [(L("A página de quinta rasgou", "Thursday's page was torn off"), "vazio"), (L("Na terça a padaria abriu e ninguém comprou pão doce", "On Tuesday the bakery opened and nobody bought sweet bread"), "zero"),
         (L("Duas linhas de sábado, com a mesma hora e o mesmo total", "Two Saturday rows, with the same time and the same total"), "um"), (L("A balança quebrou e ninguém anotou a segunda", "The till broke and nobody logged Monday"), "vazio")],
        L("Página rasgada e balança quebrada são “não sei”. Loja aberta sem venda é zero de verdade. Linha idêntica, mesma hora e mesmo total, é a mesma venda escrita duas vezes.", "A torn page and a broken till are “I don't know”. An open shop with no sales is a real zero. An identical row, same time and same total, is the same sale written twice."),
        [L("Alguém sabe quanto vendeu naquele dia?", "Does anyone know how much was sold that day?"), L("Se sabe que foi nada, é zero. Se não sabe, é vazio.", "If you know it was nothing, it's zero. If you don't know, it's empty.")]),
     python(L("Escreva `arrumar`: uma linha por dia, em ordem, com `None` onde falta. Se um dia aparece duas vezes, vale a **última** anotação", "Write `tidy`: one row per day, in order, with `None` where it's missing. If a day shows up twice, the **last** entry counts"), "arrumar.py", """
def arrumar(linhas):
    «# linhas: lista de (dia, vendas), com o dia em número: 1, 2, 3...|# rows: list of (day, sales), with the day as a number: 1, 2, 3...»
    valor = {}
    for dia, vendas in linhas:
        valor[dia] = vendas
    return sorted(valor.items())
""", [caso(L("Põe em ordem de data", "Sorts by date"), "def test_ordem():\n    assert arrumar([(2, 88), (1, 92), (3, 95)]) == [(1, 92), (2, 88), (3, 95)]"),
      caso(L("O dia que falta aparece, vazio", "The missing day shows up, empty"), "def test_buraco():\n    assert arrumar([(1, 92), (2, 88), (4, 101)]) == [(1, 92), (2, 88), (3, None), (4, 101)]", porque=L("O dia 3 não está no caderno, mas existiu. Percorra do primeiro ao último dia, e não só os que têm valor.", "Day 3 isn't in the notebook, but it happened. Go from the first to the last day, not just over those with a value.")),
      caso(L("Dois dias seguidos sumidos, e uma repetição", "Two days missing in a row, and a duplicate"), "def test_tudo():\n    assert arrumar([(5, 128), (2, 80), (2, 88)]) == [(2, 88), (3, None), (4, None), (5, 128)]"),
      caso(L("Zero continua zero", "Zero stays zero"), "def test_zero():\n    assert arrumar([(1, 0), (3, 4)]) == [(1, 0), (2, None), (3, 4)]")],
      """
def arrumar(linhas):
    valor = {}
    for dia, vendas in linhas:
        valor[dia] = vendas
    return [(dia, valor.get(dia)) for dia in range(min(valor), max(valor) + 1)]
""", L("Com `valor.get(dia)`, quem não existe volta `None`. No pandas, o mesmo passo se chama `serie.asfreq('D')`: ele cria as datas que faltam e deixa `NaN`.", "With `valor.get(dia)`, whatever doesn't exist comes back as `None`. In pandas the same step is `serie.asfreq('D')`: it creates the missing dates and leaves `NaN`."),
      [L("Você precisa de um laço que passe por todos os dias, inclusive o que ninguém anotou.", "You need a loop over every day, including the one nobody logged."), L("`range(min(valor), max(valor) + 1)` dá todos os dias. `valor.get(dia)` devolve `None` quando falta.", "`range(min(valor), max(valor) + 1)` gives every day. `valor.get(dia)` returns `None` when it's missing.")])],
    escolha(L("Uma farmácia quer prever a venda de soro. Faltam 3 dias no registro, e o sistema trocou o vazio por **0**. O que acontece com a média da semana?", "A pharmacy wants to forecast saline sales. 3 days are missing from the log, and the system replaced empty with **0**. What happens to the week's average?"),
        [(L("Nada: zero não muda uma soma, então a média fica igual", "Nothing: zero doesn't change a sum, so the average is the same"), False, L("A soma não muda, mas a divisão passa a contar 7 dias em vez de 4.", "The sum doesn't change, but the division now counts 7 days instead of 4.")),
         (L("Ela sobe, porque os dias vazios puxam os outros para cima", "It goes up, because empty days pull the others up"), False, L("Zero só puxa para baixo.", "Zero only pulls down.")),
         (L("Ela cai, e a farmácia vai comprar menos do que precisa", "It falls, and the pharmacy will buy less than it needs"), True, L("Três dias de “não sei” viraram três dias de “ninguém quis”.", "Three days of “I don't know” became three days of “nobody wanted any”."))],
        L("Com 40 caixas por dia, a média de 4 dias conhecidos é 40. Com três zeros inventados, cai para 23.", "At 40 boxes a day, the average of the 4 known days is 40. With three made-up zeros it drops to 23."),
        [L("Faça a conta com 40 por dia: 4 dias conhecidos e 3 zeros.", "Do the sum with 40 a day: 4 known days and 3 zeros."), "160 ÷ 7."]),
    L("Uma linha por período, em ordem. O que falta fica marcado como vazio, e nunca vira zero.", "One row per period, in order. What's missing stays marked as empty, and never becomes zero."),
    [escolha(L("No registro de um termômetro, o dia 12 não existe. O que entra na série?", "In a thermometer's log, day 12 doesn't exist. What goes into the series?"),
        [(L("O dia 12, com valor vazio", "Day 12, with an empty value"), True, L("A data existiu; a medida, não.", "The date happened; the measurement didn't.")), (L("O dia 12, com valor zero", "Day 12, with a zero value"), False, L("Zero grau é uma medida, e ninguém mediu.", "Zero degrees is a measurement, and nobody measured it.")), (L("Nada: do 11 vai ao 13", "Nothing: 11 goes straight to 13"), False, L("Aí o dia 13 parece ser o dia seguinte ao 11.", "Then day 13 looks like the day after 11."))],
        L("Marcar o buraco deixa a decisão para depois, às claras.", "Marking the gap leaves the decision for later, in the open."), [L("A data existiu?", "Did the date happen?"), L("Sim. Quem faltou foi a medida.", "Yes. What's missing is the measurement.")])]))

M.append(missao("m01c", L("A semana que não acabou", "The week that wasn't over"), "raposa",
    L("Eu, Prefeita Raposa, exijo explicações. Este gráfico diz que a venda de pão **despencou** na última semana! Quero um culpado até o almoço.",
      "I, Mayor Fox, demand an explanation. This chart says bread sales **plummeted** last week! I want someone to blame by lunchtime."),
    L("Somar dias em semanas ou meses deixa a série mais calma. Mas a soma engana quando:\n- o último período ainda **não terminou**;\n- os períodos têm tamanhos diferentes (fevereiro tem 28 dias, março tem 31);\n- a data foi gravada em **outro fuso**. 22 h de sábado em São Paulo já é domingo no horário universal, o UTC.",
      "Adding days into weeks or months calms the series down. But totals mislead when:\n- the last period **isn't over** yet;\n- periods have different sizes (February has 28 days, March has 31);\n- the date was saved in **another time zone**. 10 pm on Saturday in São Paulo is already Sunday in universal time, UTC."),
    [termo(L("Agregar", "Aggregate"), L("Juntar medidas de um período numa só: somar as vendas do mês, tirar a média da temperatura do dia.", "Turn a period's measurements into one: add up the month's sales, average the day's temperature.")),
     termo("UTC", L("O horário de referência do mundo. Brasília fica três horas atrás dele.", "The world's reference time. Brasília is three hours behind it."))],
    [escolha(L("Hoje é quarta-feira à noite. Por que a última semana parece ter caído?", "It's Wednesday night. Why does the last week look like a fall?"),
        [(L("Ela só tem três dias, e os que mais vendem ainda vêm", "Only three days are in, and not the best ones"), True, L("Segunda a quarta somam perto de 300. Falta a semana inteira do sábado.", "Monday to Wednesday add up to about 300. The weekend is still missing.")),
         (L("A padaria perdeu clientes, como o gráfico mostra com clareza", "The bakery lost customers, as the chart clearly shows"), False, L("O gráfico compara sete dias com três.", "The chart compares seven days with three.")),
         (L("Somar por semana sempre derruba o último valor, é normal", "Weekly totals always bring the last value down, it's normal"), False, L("Só derruba quando a semana está incompleta.", "Only when the week is incomplete."))],
        L("Período incompleto sai do gráfico ou aparece marcado como parcial. Muita reunião de crise nasce de uma semana que não acabou.", "An incomplete period comes off the chart or is marked as partial. Many crisis meetings are born from a week that wasn't over."),
        [L("Conte quantos dias cada barra tem.", "Count how many days each bar has."), L("Da segunda até a quarta são três.", "From Monday to Wednesday is three.")],
        contexto=desenho([839, 841, 857, 868, 303], L("Pães por semana, como a Prefeita recebeu", "Loaves per week, as the Mayor got them"), PAES, "2026-06-01", "S")),
     python(L("Escreva `semanal`: some a cada 7 dias e **descarte** a semana incompleta do fim", "Write `weekly`: add up every 7 days and **drop** the incomplete week at the end"), "semanal.py", """
def semanal(vendas):
    «# vendas: um número por dia, começando numa segunda-feira|# sales: one number per day, starting on a Monday»
    return [sum(vendas[i:i + 7]) for i in range(0, len(vendas), 7)]
""", [caso(L("Duas semanas completas", "Two full weeks"), "def test_duas():\n    assert semanal([1] * 7 + [2] * 7) == [7, 14]"),
      caso(L("Três dias sobrando não viram semana", "Three spare days don't make a week"), "def test_sobra():\n    assert semanal([10] * 17) == [70, 70]", porque=L("Com 17 dias há duas semanas completas e três dias sobrando. O laço está abrindo uma terceira semana.", "17 days hold two full weeks and three spare days. The loop is opening a third week.")),
      caso(L("Menos de sete dias dá lista vazia", "Fewer than seven days gives an empty list"), "def test_curta():\n    assert semanal([5, 5, 5]) == []")],
      """
def semanal(vendas):
    completas = len(vendas) // 7
    return [sum(vendas[7 * i:7 * i + 7]) for i in range(completas)]
""".replace("completas", "inteiro"), L("`len(vendas) // 7` conta só as semanas inteiras. Em pandas, `serie.resample('W').sum()` soma por semana, mas não avisa que a última está incompleta: essa conferência é sua.", "`len(vendas) // 7` counts only whole weeks. In pandas, `serie.resample('W').sum()` adds up by week, but it won't warn you that the last one is incomplete: that check is yours."),
      [L("Quantas semanas inteiras cabem em 17 dias?", "How many whole weeks fit in 17 days?"), L("`17 // 7` dá 2. Faça o laço andar só até aí.", "`17 // 7` gives 2. Make the loop stop there.")])],
    numero(L("Um aplicativo grava os pedidos em UTC. Um pedido saiu às **22 h de sábado, dia 10**, em São Paulo (três horas atrás do UTC). Em que **dia do mês** ele foi gravado?", "An app saves orders in UTC. An order was placed at **10 pm on Saturday the 10th**, in São Paulo (three hours behind UTC). On which **day of the month** was it saved?"), 11,
        L("22 h + 3 h = 1 h do dia 11, domingo. Somando por dia em UTC, toda noite de sábado vai parar no domingo. Converta para o fuso do negócio **antes** de somar.", "10 pm + 3 h = 1 am on the 11th, Sunday. Adding up by day in UTC, every Saturday night lands on Sunday. Convert to the business's time zone **before** adding up."),
        [L("O UTC está três horas à frente.", "UTC is three hours ahead."), L("22 + 3 = 25, ou seja, 1 h da manhã do dia seguinte.", "22 + 3 = 25, that is, 1 am the next day.")], tolerancia=0, rotulo=L("Dia gravado", "Day saved")),
    L("Antes de acusar uma queda, confira: o período terminou? Tem o mesmo tamanho? Está no fuso certo?", "Before calling it a fall, check: is the period over? Is it the same size? Is it in the right time zone?"),
    [escolha(L("Fevereiro vendeu 2.800 e março vendeu 3.100. A padaria abre todos os dias, e o ano não é bissexto. Março foi melhor?", "February sold 2,800 and March sold 3,100. The bakery opens every day, and it's not a leap year. Was March better?"),
        [(L("Sim, porque vendeu 300 pães a mais", "Yes, because it sold 300 more loaves"), False, L("Março também teve três dias a mais.", "March also had three more days.")), (L("Não: os dois venderam 100 por dia", "No: both sold 100 a day"), True, L("2.800 ÷ 28 e 3.100 ÷ 31.", "2,800 ÷ 28 and 3,100 ÷ 31.")), (L("Não dá para saber sem o ano passado", "You can't tell without last year"), False, L("Dá: divida pelo número de dias.", "You can: divide by the number of days."))],
        L("Meses têm tamanhos diferentes. Compare por dia.", "Months have different sizes. Compare per day."), [L("Quantos dias tem cada mês?", "How many days does each month have?"), L("Divida.", "Divide.")])]))

# ================= 02 Estações =================
M.append(missao("m02a", L("O disco que gira", "The spinning disc"), "groundhog",
    L("Neste mundo o livro tem um disco de papel preso com um ilhós. A gente gira até a série cair em cima dela mesma. Quando encaixa, achamos de quantos em quantos dias ela se repete. Nem tudo o que girou uma vez vai girar de novo, mas é um bom começo.",
      "In this world the book has a paper disc held by an eyelet. We turn it until the series falls on top of itself. When it fits, we've found how often it repeats. Not everything that turned once will turn again, but it's a good start."),
    L("Uma série costuma ser a mistura de quatro partes:\n- **tendência:** para onde ela vai com calma;\n- **sazonalidade:** o que se repete com calendário fixo, como a semana ou o ano;\n- **calendário móvel:** feriado que muda de data, promoção;\n- **resto:** o que sobra, sem padrão.\nHá também o **ciclo**: sobe e desce sem prazo certo. Um ciclo não dá para marcar na agenda.",
      "A series is usually a mix of four parts:\n- **trend:** where it's calmly heading;\n- **seasonality:** what repeats on a fixed calendar, such as the week or the year;\n- **moving calendar:** holidays that change date, sales days;\n- **remainder:** what's left, with no pattern.\nThere's also the **cycle**: it goes up and down with no fixed schedule. You can't put a cycle in your diary."),
    [termo(L("Sazonalidade", "Seasonality"), L("Padrão que volta em intervalo fixo e conhecido: 7 dias, 12 meses.", "A pattern that comes back at a fixed, known interval: 7 days, 12 months.")),
     termo(L("Período (m)", "Period (m)"), L("Quantas medidas cabem em uma volta do ciclo sazonal.", "How many measurements fit in one turn of the seasonal cycle."))],
    [disco(L("Gire o disco até as vendas de pão encaixarem. De quantos em quantos **dias** elas se repetem?", "Turn the disc until the bread sales fit. Every how many **days** do they repeat?"), "pao", 7,
        L("Sete dias: a semana. O encaixe passa de 90%, e em 6 ou 8 quase some. Com 14 também encaixa, porque 14 são duas semanas. Fique sempre com o menor.", "Seven days: the week. The fit is above 90%, and at 6 or 8 it nearly vanishes. 14 fits too, because 14 is two weeks. Always keep the smallest."),
        [L("Pense no que muda a vida de uma padaria: que dia é hoje?", "Think about what rules a bakery's life: what day is it?"), L("Experimente 6, 7 e 8 e compare o encaixe.", "Try 6, 7 and 8 and compare the fit.")]),
     classificar(L("Que parte da série explica cada frase?", "Which part of the series explains each sentence?"),
        [("tend", L("Tendência", "Trend")), ("saz", L("Sazonalidade", "Seasonality")), ("cal", L("Calendário móvel", "Moving calendar")), ("resto", L("Resto", "Remainder"))],
        [(L("A venda de ovos de chocolate mudou de abril para março", "Chocolate egg sales moved from April to March"), "cal"), (L("Toda sexta a fila dobra de tamanho", "Every Friday the queue doubles in size"), "saz"),
         (L("Há três anos a venda sobe um pouco a cada mês", "For three years sales have risen a little each month"), "tend"), (L("Um ônibus quebrou na porta e trinta pessoas entraram", "A bus broke down at the door and thirty people came in"), "resto")],
        L("A Páscoa anda no calendário: em 2024 caiu em 31 de março, em 2025 em 20 de abril. O ônibus quebrado não volta no mesmo dia da semana que vem.", "Easter moves around the calendar: 31 March in 2024, 20 April in 2025. The broken-down bus won't be back on the same day next week."),
        [L("Pergunte se dá para marcar na agenda do ano que vem.", "Ask whether you could mark it in next year's diary."), L("Data fixa é sazonal. Data que muda, mas é conhecida, é calendário móvel. Sem data nenhuma é resto.", "Fixed date: seasonal. A date that moves but is known: moving calendar. No date at all: remainder.")])],
    escolha(L("As manchas do Sol sobem e descem há séculos. Entre um pico e outro já passaram de 9 a 14 anos. Isto é sazonalidade?", "Sunspots have gone up and down for centuries. Between one peak and the next, anywhere from 9 to 14 years have passed. Is this seasonality?"),
        [(L("Sim: sobe e desce várias vezes, então é sazonal", "Yes: it goes up and down many times, so it's seasonal"), False, L("Falta o intervalo fixo. Um pico pode atrasar cinco anos.", "The fixed interval is missing. A peak can be five years late.")),
         (L("Não: é só resto, sem nada que ajude a prever", "No: it's just remainder, with nothing that helps forecasting"), False, L("Há um padrão claro. Só que ele não tem data marcada.", "There's a clear pattern. It just has no set date.")),
         (L("Não: é um ciclo, porque o intervalo varia", "No: it's a cycle, because the interval varies"), True, L("Girando o disco, nenhum tamanho encaixa bem.", "Turning the disc, no size fits well."))],
        L("Com 7 dias o pão encaixou mais de 90%. Nas manchas solares, o melhor disco fica abaixo de 50%. É a diferença entre estação e ciclo, medida.", "At 7 days the bread fit by over 90%. For sunspots, the best disc stays under 50%. That's the difference between season and cycle, measured."),
        [L("O intervalo é sempre igual?", "Is the interval always the same?"), L("Entre 9 e 14 anos não dá para marcar na agenda.", "Between 9 and 14 years can't go in a diary.")],
        contexto=grafico("manchas", L("Manchas solares por ano, de 1900 a 2008 (dados reais)", "Sunspots per year, 1900 to 2008 (real data)"))),
    L("Sazonalidade tem intervalo fixo e dá para marcar na agenda. Ciclo sobe e desce sem prazo.", "Seasonality has a fixed interval and can go in the diary. A cycle goes up and down with no schedule."),
    [escolha(L("Você gira o disco de uma série por hora e ela encaixa em 24, 48 e 72. Qual é o período?", "You turn the disc on an hourly series and it fits at 24, 48 and 72. What's the period?"),
        [("24", True, L("O menor que encaixa. Os outros são dois e três dias juntos.", "The smallest that fits. The others are two and three days together.")), ("48", False, L("São duas voltas de 24.", "That's two turns of 24.")), ("72", False, L("São três voltas de 24.", "That's three turns of 24."))],
        L("Múltiplos também encaixam. Fique com o menor.", "Multiples fit too. Keep the smallest."), [L("48 é quantas vezes 24?", "How many times does 24 go into 48?"), L("Duas.", "Twice.")])]))

M.append(missao("m02b", L("Cresceu ou era dezembro?", "Growth, or just December?"), "raposa",
    L("Vitória! A feira cresceu **80%** em um mês, e vou anunciar no palanque que foi obra minha. Groundhog, escreva aí: “crescimento histórico”.",
      "Victory! The fair grew **80%** in one month, and I'll announce from the podium that it was my doing. Groundhog, write this down: “historic growth”."),
    L("De novembro para dezembro a feira sempre salta. Para saber se ela **cresceu**, é preciso tirar a estação da frente:\n- comparar com o **mesmo mês** do ano passado; ou\n- alisar com uma média que cubra um **ciclo inteiro**. Em doze meses entra um de cada, e o efeito de dezembro se dilui igual em todo ponto.\nA média de um ciclo inteiro, centrada em cada data, é a **tendência** da decomposição clássica.",
      "From November to December the fair always jumps. To know whether it **grew**, you need to get the season out of the way:\n- compare with the **same month** last year; or\n- smooth with an average covering a **whole cycle**. Twelve months hold one of each, so December's effect spreads evenly over every point.\nThe average of a whole cycle, centred on each date, is the **trend** in classical decomposition."),
    [termo(L("Média móvel", "Moving average"), L("A média de uma janela que anda pela série. Com janela do tamanho do ciclo, a estação some.", "The average of a window that slides along the series. With a window the size of the cycle, the season vanishes.")),
     termo(L("Comparação anual", "Year-on-year"), L("Este dezembro contra o dezembro anterior, e não contra novembro.", "This December against last December, not against November."))],
    [numero(L("Em dezembro de 2025 a feira teve **803** visitantes. Em dezembro de 2024, **828**. Qual foi a variação de um ano para o outro, em %?", "In December 2025 the fair had **803** visitors. In December 2024, **828**. What was the year-on-year change, in %?"), -3.0,
        L("803 ÷ 828 − 1 = −3%. O mês “histórico” da Prefeita foi um pouco **menor** que o dezembro anterior. Os 78% de alta sobre novembro (451) acontecem todo ano.", "803 ÷ 828 − 1 = −3%. The Mayor's “historic” month was slightly **smaller** than the previous December. The 78% rise over November (451) happens every year."),
        [L("Divida o novo pelo antigo e tire 1.", "Divide the new by the old and subtract 1."), L("803 ÷ 828 = 0,97. Falta quanto para 1?", "803 ÷ 828 = 0.97. How far is that from 1?")], unidade="%", tolerancia=0.15, rotulo=L("Variação", "Change"), dica_erro=L("Confira o sinal: 803 é menor que 828.", "Check the sign: 803 is smaller than 828."),
        contexto=grafico("feira", L("Visitantes da feira, de 2020 a 2025", "Fair visitors, 2020 to 2025"))),
     python(L("Escreva a tendência: a **média móvel centrada** de 12 meses. Como 12 é par, os dois meses das pontas entram com **metade** do peso", "Write the trend: the **centred moving average** over 12 months. Since 12 is even, the two months at the ends count **half**"), "tendencia.py", """
import numpy as np

def tendencia(serie):
    «# devolve só os pontos que têm seis meses de cada lado|# return only the points that have six months on each side»
    resultado = []
    for i in range(6, len(serie) - 6):
        janela = serie[i - 6:i + 7]
        resultado.append(np.mean(janela))
    return np.array(resultado)
""", [caso(L("Série que só sobe um por mês: a tendência é ela mesma", "A series rising by one a month: the trend is the series itself"), "import numpy as np\ndef test_reta():\n    assert np.allclose(tendencia(np.arange(30.0)), np.arange(6.0, 24.0))"),
      caso(L("A estação some por inteiro", "The season vanishes entirely"), "import numpy as np\ndef test_estacao():\n    um_ano = np.array([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 120.0])\n    assert np.allclose(tendencia(np.tile(um_ano, 4)), 10)", porque=L("Treze meses com peso igual contam dezembro duas vezes em alguns pontos. Dê peso 0,5 ao primeiro e ao último e divida por 12.", "Thirteen months with equal weight count December twice at some points. Give the first and last a weight of 0.5 and divide by 12."))],
      """
import numpy as np

def tendencia(serie):
    pesos = np.ones(13)
    pesos[0] = pesos[-1] = 0.5
    resultado = []
    for i in range(6, len(serie) - 6):
        janela = serie[i - 6:i + 7]
        resultado.append(np.dot(janela, pesos) / 12)
    return np.array(resultado)
""", L("Na feira, essa linha sai de uns 425 visitantes por mês e chega a uns 450 em cinco anos. Cresceu, sim: pouco mais de 1% ao ano. Bem menos que 80%.", "At the fair, that line goes from about 425 visitors a month to about 450 in five years. It did grow: a little over 1% a year. A lot less than 80%."),
      [L("Some os 13 meses, mas os dois das pontas são o mesmo mês do ano.", "Add up the 13 months, but the two at the ends are the same month of the year."), L("Crie `pesos = np.ones(13)`, ponha 0,5 nas pontas e use `np.dot(janela, pesos) / 12`.", "Create `pesos = np.ones(13)`, put 0.5 at the ends and use `np.dot(janela, pesos) / 12`.")])],
    escolha(L("Uma loja de brinquedos festeja: “outubro vendeu o dobro de setembro, a nova vitrine funcionou”. O que você pede antes de concordar?", "A toy shop celebrates: “October sold twice as much as September, the new window display worked”. What do you ask for before agreeing?"),
        [(L("As vendas de novembro, para ver se a alta continua", "November's sales, to see if the rise goes on"), False, L("Novembro já tem a própria estação: vem o Natal.", "November has its own season: Christmas is coming.")),
         (L("Quanto outubro costuma subir nos outros anos", "How much October usually rises in other years"), True, L("No Brasil, 12 de outubro é Dia das Crianças. Todo outubro dobra.", "In Brazil, 12 October is Children's Day. Every October doubles.")),
         (L("A opinião dos clientes sobre a nova vitrine", "Customers' opinion of the new display"), False, L("Pode ajudar, mas não separa a vitrine do feriado.", "It may help, but it doesn't separate the display from the holiday."))],
        L("Se outubro costuma dobrar e dobrou, a vitrine não mudou nada que se veja.", "If October usually doubles and it doubled, the display changed nothing you can see."),
        [L("O que há de especial em outubro para quem vende brinquedo no Brasil?", "What's special about October for a toy seller in Brazil?"), L("Compare com outros outubros.", "Compare with other Octobers.")]),
    L("Para falar em crescimento, compare com o mesmo período do ano anterior ou olhe a tendência sem a estação.", "To talk about growth, compare with the same period last year or look at the trend without the season."),
    [escolha(L("Uma média móvel de 7 dias numa série diária com semana marcada serve para…", "A 7-day moving average on a daily series with a strong week is for…"),
        [(L("acentuar o pico do sábado", "sharpening Saturday's peak"), False, L("Ela faz o contrário: dilui.", "It does the opposite: it spreads it out.")), (L("apagar a semana e mostrar a tendência", "erasing the week and showing the trend"), True, L("Cada janela tem um dia de cada tipo.", "Every window holds one day of each kind.")), (L("prever o sábado que vem", "forecasting next Saturday"), False, L("Ela nem sabe que sábado existe.", "It doesn't even know Saturday exists."))],
        L("Janela do tamanho do ciclo apaga o ciclo.", "A window the size of the cycle erases the cycle."), [L("Quantos sábados há em cada janela?", "How many Saturdays are in each window?"), L("Sempre um.", "Always one.")])]))

M.append(missao("m02c", L("Separar as camadas", "Peeling the layers apart"), "alce",
    L("No meu armazém a lenha tem inverno e verão. Só que o inverno de hoje vende muito mais que o inverno de oito anos atrás. Somo um tanto em janeiro ou multiplico? Não quero chute, quero ver as camadas separadas na mesa.",
      "At my warehouse, firewood has its winter and its summer. But winter today sells far more than winter eight years ago. Do I add a fixed amount in January, or multiply? I don't want a hunch, I want the layers laid out on the table."),
    L("Decompor é separar a série em camadas de papel: tendência, estação e resto.\n- **Soma:** a estação tem sempre o mesmo tamanho. Janeiro vende +60 caixas.\n- **Multiplicação:** a estação cresce junto com a série. Janeiro vende +28%.\nA conta clássica usa média móvel. A **STL** faz isso em voltas: a estação pode mudar devagar com os anos, e a opção `robust=True` impede que um acidente entorte tudo.\nO **resto** é a prova: se ainda há desenho nele, a separação ficou pela metade.",
      "Decomposing means peeling the series into layers of paper: trend, season and remainder.\n- **Additive:** the season always has the same size. January sells +60 crates.\n- **Multiplicative:** the season grows with the series. January sells +28%.\nThe classical method uses a moving average. **STL** does it in rounds: the season may change slowly over the years, and `robust=True` stops one accident from bending everything.\nThe **remainder** is the proof: if there's still a shape in it, the job is half done."),
    [termo("STL", L("Decomposição em estação e tendência por curvas locais (Seasonal-Trend decomposition using LOESS). Está em `statsmodels.tsa.seasonal`.", "Seasonal-Trend decomposition using LOESS, fitting local curves. It lives in `statsmodels.tsa.seasonal`.")),
     termo(L("Resto", "Remainder"), L("O que sobra depois de tirar tendência e estação. O ideal é não ter forma.", "What's left after removing trend and season. Ideally it has no shape."))],
    [bancada(L("A estação da lenha **soma** ou **multiplica**? Rode os dois jeitos e fique com o que deixa o menor resto", "Does the firewood season **add** or **multiply**? Run both and keep the one that leaves the smallest remainder"), "separar",
        [param("vezes", L("Como a estação entra", "How the season comes in"), [op(False, "Soma (+ caixas)", "Adds (+ crates)"), op(True, "Multiplica (+ %)", "Multiplies (+ %)")], curto=L("Estação", "Season"))], ["resto", "cresce"],
        [{"vezes": False}, {"vezes": True}],
        L("Somando, o resto fica em 13 caixas e é 36% maior nos anos recentes. Multiplicando, cai para 8 e para de crescer. A estação da lenha acompanha o tamanho da venda.", "Adding, the remainder is 13 crates and 36% larger in recent years. Multiplying, it drops to 8 and stops growing. The firewood season keeps pace with the size of sales."),
        [L("Olhe no gráfico a distância entre o pico e o vale de cada ano.", "On the chart, look at the distance between each year's peak and trough."), L("Rode “Multiplica” por último: o resto é menor.", "Run “Multiplies” last: the remainder is smaller.")],
        metas=[meta(L("Resto abaixo de 10 caixas", "Remainder under 10 crates"), "resto", "<=", 10)], cobrir={"vezes": [False, True]}, cobrirTx=L("Rodar os dois jeitos", "Run both ways"),
        prever=prever(L("no jeito errado, o que você espera ver no resto?", "done the wrong way, what do you expect to see in the remainder?"), [L("Resto do mesmo tamanho em todos os anos", "A remainder of the same size every year"), L("Resto que aumenta com os anos", "A remainder that grows over the years"), L("Resto igual a zero", "A remainder equal to zero")], 1, L("A parte da estação que a soma não alcança vai parar no resto, e cresce junto com a venda.", "The part of the season that adding can't reach ends up in the remainder, and grows along with sales.")),
        fixos={"serie": "armazem"}, contexto=grafico("armazem", L("Caixas de lenha por mês, de 2018 a 2025", "Crates of firewood per month, 2018 to 2025"))),
     cacar(L("Este código decompõe a lenha com STL. Marque a linha que **joga fora** a estação do ano", "This code decomposes firewood with STL. Mark the line that **throws away** the yearly season"), "camadas.py", """
import numpy as np
from statsmodels.tsa.seasonal import STL

«# a estação multiplica: no logaritmo, ela passa a somar|# the season multiplies: in logs, it becomes additive»
y = np.log(serie)
ajuste = STL(y, period=7, robust=True).fit()
tendencia = np.exp(ajuste.trend)
estacao = np.exp(ajuste.seasonal)
resto = np.exp(ajuste.resid)
""", ["period=7"],
        L("A série é mensal: o período do ano é `period=12`. Com 7, o STL procura uma semana de sete meses, não acha, e dezembro vai parar no resto.", "The series is monthly: the yearly period is `period=12`. With 7, STL looks for a seven-month week, doesn't find it, and December ends up in the remainder."),
        [L("Quantas medidas cabem em um ano desta série?", "How many measurements fit in one year of this series?"), L("Doze. Onde está escrito outro número?", "Twelve. Where is another number written?")],
        porques={"np.log": L("O logaritmo está certo: ele transforma “vezes 1,28” em uma soma fixa. Por isso o `np.exp` na volta.", "The log is right: it turns “times 1.28” into a fixed addition. Hence the `np.exp` on the way back."), "ajuste.resid": L("O resto sai daqui mesmo.", "The remainder does come from here.")})],
    escolha(L("Depois de separar as camadas do consumo diário de energia de um hotel, o resto mostra **todo fim de julho alto**. O que isso diz?", "After peeling apart a hotel's daily electricity use, the remainder shows **every late July high**. What does that tell you?"),
        [(L("Que o hotel teve azar em julho, pois resto é sempre acaso", "The hotel had bad luck in July, since a remainder is always chance"), False, L("Acaso não escolhe a mesma quinzena todo ano.", "Chance doesn't pick the same fortnight every year.")),
         (L("Que ficou padrão no resto: falta tratar as férias", "The remainder still has a pattern: the holidays"), True, L("Se dá para prever o resto, ele ainda não é resto.", "If you can predict the remainder, it isn't a remainder yet.")),
         (L("Que a tendência do consumo está subindo sem parar", "The bill's trend is rising non-stop"), False, L("Isso apareceria na camada da tendência.", "That would show up in the trend layer."))],
        L("Férias escolares são um efeito de calendário. Dê a ele uma camada própria.", "School holidays are a calendar effect. Give them a layer of their own."),
        [L("O resto deveria ter forma?", "Should a remainder have a shape?"), L("Não. Se tem, falta uma camada.", "No. If it does, a layer is missing.")]),
    L("Separe as camadas e olhe o resto. Se ele ainda tem desenho, falta uma camada.", "Peel the layers apart and look at the remainder. If it still has a shape, a layer is missing."),
    [escolha(L("As vendas dobraram em cinco anos, e o salto de dezembro também dobrou. A estação…", "Sales doubled in five years, and the December jump doubled too. The season…"),
        [(L("soma um valor fixo", "adds a fixed amount"), False, L("Aí o salto seria igual todo ano.", "Then the jump would be the same every year.")), (L("multiplica a série", "multiplies the series"), True, L("O salto cresce junto com o nível.", "The jump grows with the level.")), (L("virou tendência", "became a trend"), False, L("Ela continua voltando em dezembro.", "It still comes back every December."))],
        L("Salto proporcional ao nível: multiplicativa.", "A jump proportional to the level: multiplicative."), [L("O salto ficou do mesmo tamanho?", "Did the jump stay the same size?"), L("Não, dobrou junto.", "No, it doubled too.")])]))

# ================= 03 Cortina =================
M.append(missao("m03a", L("O palpite que todos têm de vencer", "The guess everyone has to beat"), "raposa",
    L("Um consultor muito bem vestido me vendeu um modelo que erra **só 9 pães**, em média. Nove! Já assinei o contrato. Quer dizer, quase. Você pode conferir antes do almoço?",
      "A very well-dressed consultant sold me a model that's off by **only 9 loaves**, on average. Nine! I've already signed the contract. Well, nearly. Could you check it before lunch?"),
    L("Nove é pouco comparado a quê? Um erro só faz sentido ao lado do erro de uma **referência**, a previsão mais simples que já existe:\n- **ingênua:** repete o último valor;\n- **ingênua sazonal:** repete o mesmo ponto do ciclo passado;\n- **média:** repete a média de tudo;\n- **deriva:** segue a reta do primeiro ao último ponto.\nCada série tem a sua referência certa. Escolher uma fraca é o truque mais velho para um modelo parecer bom.",
      "Nine is small compared with what? An error only means something next to the error of a **baseline**, the simplest forecast around:\n- **naive:** repeats the last value;\n- **seasonal naive:** repeats the same point of the last cycle;\n- **mean:** repeats the average of everything;\n- **drift:** follows the line from the first to the last point.\nEach series has its right baseline. Picking a weak one is the oldest trick for making a model look good."),
    [termo(L("Referência", "Baseline"), L("A previsão simples que um modelo precisa vencer para valer o trabalho.", "The simple forecast a model has to beat to be worth the effort.")),
     termo(L("Erro médio", "Average error"), L("A média das distâncias entre previsto e real, sem o sinal. Em inglês, MAE.", "The average distance between forecast and actual, ignoring the sign. Known as MAE."))],
    [numero(L("Calcule o erro médio de quem só **repete o ano anterior**", "Work out the average error of someone who just **repeats last year**"), 4.75,
        L("Os erros são 4, 5, 4 e 6. A soma é 19, e a média, **4,75**. O modelo do consultor erra 9: quase o dobro de uma conta que cabe num guardanapo.", "The errors are 4, 5, 4 and 6. They add up to 19, and the average is **4.75**. The consultant's model is off by 9: almost twice a sum that fits on a napkin."),
        [L("Compare coluna por coluna: 108 com 112, 130 com 135…", "Compare column by column: 108 with 112, 130 with 135…"), L("4 + 5 + 4 + 6 = 19. Divida por 4.", "4 + 5 + 4 + 6 = 19. Divide by 4.")], unidade=PAES, tolerancia=0.01, rotulo=L("Erro médio", "Average error"),
        contexto=tabela([L("Vendas", "Sales"), L("Inverno", "Winter"), L("Primavera", "Spring"), L("Verão", "Summer"), L("Outono", "Fall")], [[L("Ano passado", "Last year"), 108, 130, 98, 172], [L("Este ano", "This year"), 112, 135, 102, 178]], L("Pães por dia, em média, em cada estação", "Loaves per day, on average, in each season"))),
     multipla(L("O relatório do consultor compara o modelo dele (erro 9) com a **média dos três anos** (erro 24,75). O que há de errado?", "The consultant's report compares the model (error 9) with the **three-year average** (error 24.75). What's wrong?"),
        [(L("A série tem estação, e a média ignora a estação", "The series has a season, and the average ignores it"), True), (L("Com a referência certa (4,75), o modelo perde", "With the right baseline (4.75), the model loses"), True), (L("A média de três anos foi calculada errado", "The three-year average was worked out wrong"), False, L("A conta está certa. O problema é a escolha: ela mistura mês cheio com mês vazio.", "The sum is right. The trouble is the choice: it mixes busy months with quiet ones.")), (L("Um erro de 9 pães é sempre ruim para uma padaria", "An error of 9 loaves is always bad for a bakery"), False, L("Nenhum erro é bom ou ruim sozinho: 9 é muito quando a referência erra 4,75, e pouco quando ela erra 24,75.", "No error is good or bad on its own: 9 is a lot when the baseline misses by 4.75, and little when it misses by 24.75."))],
        L("A conta da média está certa; a comparação é que não. O consultor escolheu o adversário mais fraco da sala. E 9 pode ser ótimo ou péssimo: depende do que a conta simples faria.", "The average is correct; the comparison isn't. The consultant picked the weakest opponent in the room. And 9 may be great or awful: it depends on what the simple sum would do."),
        [L("Qual referência serve para uma série com estação?", "Which baseline suits a series with a season?"), L("Aquela que você calculou: a que repete o ano anterior.", "The one you worked out: the one repeating last year.")])],
    escolha(L("O palpite sazonal ficou **abaixo** do real nas quatro estações: −4, −5, −4, −6. Qual é o próximo passo mais promissor?", "The seasonal guess came in **below** actual in all four seasons: −4, −5, −4, −6. What's the most promising next step?"),
        [(L("Trocar por uma rede neural, que erra para os dois lados", "Switch to a neural network, which errs both ways"), False, L("Errar para os dois lados não é mérito. E há algo mais simples à vista.", "Erring both ways isn't a merit. And there's something simpler in sight.")),
         (L("Somar ao palpite o crescimento de um ano para o outro", "Add the year-on-year growth to the guess"), True, L("Quatro erros do mesmo lado apontam o que falta: a venda cresce, e o palpite não sabe.", "Four errors on the same side point to what's missing: sales are growing, and the guess doesn't know.")),
         (L("Usar o último valor, 172, que é o mais recente", "Use the last value, 172, which is the most recent"), False, L("Ele é do outono. Daria erro médio de 43,25.", "It's from the fall. It would give an average error of 43.25."))],
        L("Erro sempre do mesmo lado se chama **viés**, e costuma ter conserto barato.", "An error always on the same side is called **bias**, and it usually has a cheap fix."),
        [L("Os erros têm algo em comum. O quê?", "The errors have something in common. What?"), L("Todos para baixo: falta crescimento.", "All on the low side: growth is missing.")]),
    L("Erro só tem sentido ao lado da referência certa. Com estação, a referência é repetir o último ciclo.", "An error only makes sense next to the right baseline. With a season, the baseline is repeating the last cycle."),
    [escolha(L("Um modelo de vendas mensais de sorvete vence com folga quem “repete o mês passado”. Isso impressiona?", "A model for monthly ice cream sales easily beats “repeat last month”. Is that impressive?"),
        [(L("Sim, porque o mês passado é a informação mais recente", "Yes, because last month is the most recent information"), False, L("Recente, mas de outra época do ano.", "Recent, but from another time of year.")), (L("Pouco: falta vencer quem repete o mesmo mês do ano passado", "Not much: it still has to beat repeating the same month last year"), True, L("Sorvete tem estação, então a referência também precisa ter.", "Ice cream has a season, so the baseline needs one too.")), (L("Não: modelo nenhum vence uma referência simples", "No: no model beats a simple baseline"), False, L("Vence, sim, quando há algo a aprender.", "They do, when there's something to learn."))],
        L("Referência fraca faz qualquer modelo brilhar.", "A weak baseline makes any model shine."), [L("A série tem estação?", "Does the series have a season?"), L("Tem. E a referência usada, não.", "It does. The baseline used doesn't.")])]))

M.append(missao("m03b", L("Uma cortina, muitas datas", "One curtain, many dates"), "groundhog",
    L("Em 2 de fevereiro eu acertei. A cidade me carregou nos ombros. Ninguém perguntou dos outros anos. Uma data boa não prova nada: é preciso mover a cortina e testar de novo, e de novo.",
      "On 2 February I got it right. The town carried me on its shoulders. Nobody asked about the other years. One good date proves nothing: you have to move the curtain and test again, and again."),
    L("Para testar sem esperar o futuro, finja que hoje é uma data do passado:\n1. feche a **cortina** naquela data;\n2. preveja usando só o que está à esquerda;\n3. abra e anote o erro;\n4. leve a cortina para a data seguinte e repita.\nIsso se chama **validação com origem móvel**. A média de várias datas vale mais que um acerto de sorte. E todos os métodos precisam passar pelas **mesmas** datas.",
      "To test without waiting for the future, pretend today is a date in the past:\n1. close the **curtain** on that date;\n2. forecast using only what's on the left;\n3. open it and write down the error;\n4. move the curtain to the next date and repeat.\nThis is called **rolling-origin validation**. The average over several dates is worth more than one lucky hit. And every method must go through the **same** dates."),
    [termo(L("Origem móvel", "Rolling origin"), L("Testar o mesmo método em várias datas de corte, sempre treinando só com o que vem antes.", "Testing the same method at several cut dates, always training only on what comes before.")),
     termo(L("Horizonte (h)", "Horizon (h)"), L("Quantos períodos à frente a previsão vai. O teste deve usar o horizonte da decisão.", "How many periods ahead the forecast goes. The test must use the decision's horizon."))],
    [cortina(L("Energia da usina: **repetir a semana passada** ou **repetir ontem**? Abra a cortina em seis datas antes de decidir", "Power plant output: **repeat last week** or **repeat yesterday**? Open the curtain at six dates before deciding"), "usina", 7, [("sazonal", L("Repetir a semana", "Repeat the week")), ("ultimo", L("Repetir ontem", "Repeat yesterday"))], 0,
        L("Repetir a semana erra menos de 40% do que erra quem repete ontem. A cortina fecha sempre num domingo, quando a usina quase para: “ontem” é um péssimo retrato da semana inteira.", "Repeating the week is off by less than 40% of what repeating yesterday is. The curtain always closes on a Sunday, when the plant slows right down: “yesterday” is a terrible picture of the whole week."),
        [L("Cada passo da cortina acrescenta uma linha à tabela. Abra todas.", "Each step of the curtain adds a row to the table. Open them all."), L("A linha da média fica no fim da tabela.", "The average row is at the end of the table.")], cortes=6),
     python(L("Complete `avaliar`: devolva o erro de cada corte, treinando **só** com o passado", "Complete `evaluate`: return the error at each cut, training **only** on the past"), "origens.py", """
import numpy as np

def avaliar(serie, prever, h, quantos):
    «# prever(passado, h) devolve h valores|# forecast_with(past, h) returns h values»
    erros = []
    for i in range(quantos):
        corte = len(serie) - h * (quantos - i)
        passado = serie
        real = serie[corte:corte + h]
        erros.append(np.mean(np.abs(prever(passado, h) - real)))
    return erros
""", [caso(L("Quem prevê nunca recebe o futuro", "The forecaster never gets the future"), "import numpy as np\ndef test_cortina():\n    visto = []\n    def prever(passado, h):\n        visto.append(len(passado))\n        return np.zeros(h)\n    avaliar(np.arange(30.0), prever, 5, 3)\n    assert visto == [15, 20, 25]".replace("visto", "conta"), porque=L("O método está recebendo a série inteira, com o futuro dentro. Corte em `corte`.", "The method is being handed the whole series, future included. Cut it at `cut`.")),
      caso(L("O erro bate com a conta à mão", "The error matches the sum by hand"), "import numpy as np\ndef test_erro():\n    ultimo = lambda passado, h: np.full(h, passado[-1])\n    assert avaliar(np.arange(10.0), ultimo, 2, 2) == [1.5, 1.5]")],
      """
import numpy as np

def avaliar(serie, prever, h, quantos):
    erros = []
    for i in range(quantos):
        corte = len(serie) - h * (quantos - i)
        passado = serie[:corte]
        real = serie[corte:corte + h]
        erros.append(np.mean(np.abs(prever(passado, h) - real)))
    return erros
""", L("Um `[:corte]` faz toda a diferença. Esta função de dez linhas vai julgar todos os modelos do curso. No scikit-learn, `TimeSeriesSplit` faz os cortes do mesmo jeito.", "One `[:cut]` makes all the difference. This ten-line function will judge every model in the course. In scikit-learn, `TimeSeriesSplit` makes its cuts the same way."),
      [L("O que `passado` contém agora?", "What does `past` contain right now?"), L("Troque `serie` por `serie[:corte]`.", "Swap `serie` for `serie[:corte]`.")])],
    escolha(L("Um mercado repõe o estoque **a cada 14 dias**. O modelo foi testado prevendo só o **dia seguinte**, e foi muito bem. Pode usar?", "A market restocks **every 14 days**. The model was tested forecasting only the **next day**, and did very well. Can it be used?"),
        [(L("Sim: se acerta o dia seguinte, acerta os outros em cadeia", "Yes: if it gets the next day right, it gets the rest in turn"), False, L("O erro se acumula. Um dia à frente é a parte fácil.", "Errors pile up. One day ahead is the easy part.")),
         (L("Não: modelos nunca servem para mais de sete dias", "No: models are never any good beyond seven days"), False, L("Depende da série. Só testando se sabe.", "It depends on the series. Only testing will tell.")),
         (L("Ainda não: falta testar com 14 dias de horizonte", "Not yet: it has to be tested with a 14-day horizon"), True, L("O teste precisa imitar a decisão que será tomada.", "The test has to mimic the decision that will be made."))],
        L("Horizonte do teste igual ao horizonte da decisão. Longe é mais difícil que perto.", "Test horizon equal to decision horizon. Far is harder than near."),
        [L("Quantos dias à frente a compra precisa enxergar?", "How many days ahead does the order need to see?"), L("Catorze. E quantos foram testados?", "Fourteen. And how many were tested?")]),
    L("Teste em várias datas, com o horizonte da decisão, e compare todos nas mesmas datas.", "Test at several dates, with the decision's horizon, and compare everyone on the same dates."),
    [escolha(L("O método A foi testado em janeiro; o B, em julho. A errou menos. Conclusão?", "Method A was tested in January; B, in July. A had the smaller error. Conclusion?"),
        [(L("A é melhor, porque o erro foi menor", "A is better, because its error was smaller"), False, L("Janeiro pode ser só um mês mais fácil.", "January may just be an easier month.")), (L("Nenhuma: as datas são diferentes", "None: the dates are different"), True, L("Compare os dois nas mesmas cortinas.", "Compare both at the same curtains.")), (L("B é melhor, porque julho é mais difícil", "B is better, because July is harder"), False, L("Também não dá para saber.", "You can't tell that either."))],
        L("Mesmas datas para todos, ou não é comparação.", "Same dates for everyone, or it isn't a comparison."), [L("O que mudou além do método?", "What changed besides the method?"), L("A data.", "The date.")])]))

M.append(missao("m03c", L("Quem puxou a aba?", "Who pulled the flap?"), "groundhog",
    L("O livro tem uma abinha que deixa ver a página seguinte. É uma beleza, e é proibida. A Sombra puxa sempre: depois diz que “já sabia”. Alguém entregou um modelo com erro quase zero. Meu focinho coça.",
      "The book has a little flap that shows the next page. It's lovely, and it's forbidden. The Shadow always pulls it, then says it “knew all along”. Someone handed in a model with almost zero error. My snout is itching."),
    L("**Vazamento** é usar, na hora de prever, algo que só se saberia depois. Ele entra disfarçado:\n- embaralhar os dias antes de separar treino e teste;\n- calcular média ou escala com a série **inteira**;\n- preencher buracos olhando para o dia seguinte;\n- usar uma coluna que só é preenchida no fim do dia.\nO sinal é sempre parecido: teste bom demais, vida real ruim. A pergunta que resolve: **na data da previsão, eu teria este número?**",
      "**Leakage** is using, when forecasting, something you'd only know later. It slips in disguised:\n- shuffling the days before splitting train and test;\n- computing a mean or a scale on the **whole** series;\n- filling gaps by looking at the next day;\n- using a column that's only filled in at the end of the day.\nThe sign is always similar: test too good, real life bad. The question that settles it: **on the forecast date, would I have this number?**"),
    [termo(L("Vazamento", "Leakage"), L("Informação do futuro dentro do treino ou das colunas. Deixa o teste mentiroso.", "Information from the future inside the training data or the columns. It makes the test lie.")),
     termo(L("Embaralhar", "Shuffle"), L("Misturar as linhas antes de separar. Em muitos problemas é certo; em série temporal, é vazamento.", "Mixing the rows before splitting. In many problems it's right; in time series, it's leakage."))],
    [bancada(L("O mesmo método, dois testes. Separe os dias de teste **por sorteio** e depois **pelo tempo**. Qual teste conta a verdade sobre a vida real?", "Same method, two tests. Pick the test days **at random**, then **by time**. Which test tells the truth about real life?"), "validacao",
        [param("corte", L("Como escolher os dias de teste", "How to pick the test days"), [op("sorteio", "Sorteados no meio do passado", "Drawn at random from the past"), op("tempo", "Só os que vêm depois", "Only those that come after")], curto=L("Teste", "Test"))], ["prometido", "vida"],
        [{"corte": "sorteio"}, {"corte": "tempo"}],
        L("No sorteio, o método prometeu errar 15 MWh: para adivinhar uma terça, ele olhou a segunda e a **quarta**. Na vida real, em 12 blocos de dias que vieram depois, errou 26. Separando pelo tempo, o teste já dizia 25. Quase a verdade, e sem mentira nenhuma.", "With the draw, the method promised to be off by 15 MWh: to guess a Tuesday, it looked at Monday and **Wednesday**. In real life, over 12 blocks of days that came later, it was off by 26. Splitting by time, the test already said 25. Almost the truth, and no lie at all."),
        [L("Compare as duas colunas de cada rodada.", "Compare the two columns of each run."), L("Rode os dois jeitos. O mais perto da vida real é o do tempo.", "Run both. The closest to real life is the split by time.")],
        cobrir={"corte": ["sorteio", "tempo"]}, cobrirTx=L("Rodar os dois testes", "Run both tests"),
        prever=prever(L("qual teste vai **prometer** o erro menor?", "which test will **promise** the smaller error?"), [L("O sorteado, porque espia os dias vizinhos", "The random one, because it peeks at neighbouring days"), L("O do tempo, porque treina com mais dias", "The one by time, because it trains on more days"), L("Os dois vão prometer o mesmo", "Both will promise the same")], 0, L("Dia sorteado tem vizinhos dos dois lados. No futuro, só existe o lado de cá.", "A randomly drawn day has neighbours on both sides. In the future, only this side exists.")),
        fixos={"serie": "usina"}),
     cacar(L("Marque as **duas** linhas por onde o futuro entrou", "Mark the **two** lines where the future got in"), "vendas.py", """
import pandas as pd
from sklearn.model_selection import train_test_split

vendas = pd.read_csv("«vendas|sales».csv", parse_dates=["«data|date»"])
vendas = vendas.sort_values("«data|date»")
vendas["«semana_passada|last_week»"] = vendas["«total|total»"].shift(7)
vendas["«media|average»"] = vendas["«total|total»"].shift(1).rolling(7, center=True).mean()
treino, teste = train_test_split(vendas, test_size=0.2, shuffle=True)
""", ["center=True", "shuffle=True"],
        L("`center=True` centra a janela, e a média passa a incluir o próprio dia que se quer prever e os dois seguintes. O certo é `shift(1).rolling(7).mean()`: os sete dias **anteriores**. Sem o `shift(1)`, até o `rolling(7)` comum inclui o dia de hoje. E `shuffle=True` espalha o futuro pelo treino.", "`center=True` centres the window, so the average includes the very day you want to forecast and the two after it. The right way is `shift(1).rolling(7).mean()`: the seven days **before**. Without `shift(1)`, even a plain `rolling(7)` includes today. And `shuffle=True` scatters the future through the training data."),
        [L("Uma delas mistura as linhas. A outra calcula algo com dias dos dois lados.", "One of them mixes the rows. The other computes something with days on both sides."), L("Procure `True` nas duas.", "Look for `True` in both.")],
        porques={"shift(7)": L("`shift(7)` traz o valor de sete dias atrás. Na data da previsão ele já existe.", "`shift(7)` brings the value from seven days ago. On the forecast date it already exists."), "sort_values": L("Pôr em ordem de data é o certo.", "Sorting by date is the right thing.")})],
    multipla(L("Um hospital quer prever, **à meia-noite**, quantos pacientes chegam no dia seguinte. Quais colunas podem entrar?", "A hospital wants to forecast, **at midnight**, how many patients arrive the next day. Which columns can go in?"),
        [(L("Quantos chegaram há sete dias", "How many arrived seven days ago"), True), (L("Se o dia seguinte é feriado", "Whether the next day is a holiday"), True), (L("A temperatura medida ao meio-dia do dia seguinte", "The temperature measured at noon the next day"), False, L("À meia-noite, ninguém mediu o meio-dia de amanhã. Use a previsão do tempo.", "At midnight, nobody has measured tomorrow's noon. Use the weather forecast.")), (L("A previsão do tempo publicada às 22 h de hoje", "The weather forecast published at 10 pm today"), True), (L("O total de receitas emitidas no dia seguinte", "Total prescriptions written the next day"), False, L("As receitas de amanhã são escritas junto com as visitas que você quer prever.", "Tomorrow's prescriptions get written alongside the very visits you want to forecast."))],
        L("Feriado é futuro conhecido. Previsão do tempo de hoje à noite também já existe, com o erro dela. Temperatura medida amanhã e receitas de amanhã, não.", "A holiday is a known future. Tonight's weather forecast also exists already, error included. Tomorrow's measured temperature and prescriptions don't."),
        [L("À meia-noite, você conseguiria ler este número?", "At midnight, could you read this number?"), L("Cuidado com a diferença entre temperatura **medida** e **prevista**.", "Mind the difference between a **measured** and a **forecast** temperature.")]),
    L("Para cada coluna e cada passo: na data da previsão, eu já teria este número?", "For every column and every step: on the forecast date, would I already have this number?"),
    [escolha(L("Para preencher um buraco na quinta, alguém usou a média entre quarta e **sexta**. Onde isso é problema?", "To fill a gap on Thursday, someone used the average of Wednesday and **Friday**. Where is that a problem?"),
        [(L("Em lugar nenhum: a média é uma boa estimativa", "Nowhere: the average is a good estimate"), False, L("Para um relatório do passado, talvez. Para testar previsão, não.", "For a report on the past, maybe. For testing a forecast, no.")), (L("Num teste cuja cortina fecha na quinta", "In a test that closes on Thursday"), True, L("A sexta ainda não existia.", "Friday didn't exist yet.")), (L("Só quando a sexta é feriado", "Only when Friday is a holiday"), False, L("Feriado ou não, sexta é futuro.", "Holiday or not, Friday is the future."))],
        L("Preencher olhando para a frente vaza.", "Filling by looking ahead leaks."), [L("Na quinta, alguém sabia da sexta?", "On Thursday, did anyone know about Friday?"), L("Não.", "No.")])], desafio=True))

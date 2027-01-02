"""Gera as páginas do Groundhog.cast a partir do conteúdo: index.html (a casca do jogo), ementa/, aulas/ e 404.html.
As páginas estáticas trazem português e inglês (data-l); js/pagina.js mostra o idioma escolhido. Sem JavaScript, fica o português.
Uso: python3 ferramentas/gerar_paginas.py [--conferir]"""
import html, json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
S = json.loads((RAIZ / "conteudo/site.json").read_text(encoding="utf-8"))["mundos"]
V = 3  # versão do CSS: suba ao mudar css/
URL = "https://yucavalcante.com/groundhog-cast/"
HORAS = 16
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(str(s), quote=False)
def neg(s): return re.sub(r"`(.+?)`", r"<code>\1</code>", re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])", r"<em>\1</em>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s)))).replace("R$ ", "R$\u00a0")
def rico(s):
    sai, lista, tipo = [], [], "ul"
    for l in s.split("\n") + [""]:
        if l.startswith("- ") or re.match(r"\d\. ", l): tipo = "ul" if l[0] == "-" else 'ol class="lista-passos"'; lista.append(f"<li>{neg(l.split(' ', 1)[1])}</li>"); continue
        if lista: sai.append(f"<{tipo}>" + "".join(lista) + f"</{tipo[:2]}>"); lista = []
        if l.strip(): sai.append(f"<p>{neg(l)}</p>")
    return "".join(sai)
def duas(tag, pt, en, cls="", f=neg):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="pt">{f(pt)}</{tag}><{tag}{c} data-l="en" lang="en" hidden>{f(en)}</{tag}>'
def d(tag, o, cls="", f=neg):
    if isinstance(o, str): return f"<{tag}>{f(o)}</{tag}>"
    return duas(tag, o["pt"], o["en"], cls, f)
vai = lambda pt, en: f'<span data-l="pt">{neg(pt)}</span><span data-l="en" lang="en" hidden>{neg(en)}</span>'
QUEM = {"groundhog": ("Groundhog", "Groundhog"), "raposa": ("Prefeita Raposa", "Mayor Fox"), "alce": ("Seu Alce", "Mr Moose")}
ATO = [(a["nome"]["pt"], a["nome"]["en"], a["frase"]["pt"], a["frase"]["en"]) for a in C["atos"]]
img = lambda r, nome, w, h, cls="", extra=' loading="lazy"': f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{r}img/{nome}" alt="" width="{w}" height="{h}"{extra}>'
PROV = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}

def cabeca(r, cam, titulo, desc, ld, tipo="website", jogo=False):
    assert len(titulo) <= 60 and len(desc) <= 155, (titulo, len(titulo), len(desc))
    u = URL + cam
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#eef1ec">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="pt-BR" href="{u}">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="{r}fontes/fraunces-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/base.css?v={V}">
<link rel="stylesheet" href="{r}css/{"jogo" if jogo else "paginas"}.css?v={V}">
{"".join(f'<link rel="preload" href="img/{i}.webp" as="image">' for i in ("logo", "vila", "groundhog")) if jogo else ""}{f'<link rel="modulepreload" href="{r}js/jogo/app.js">' if jogo else f'<script src="{r}js/pagina.js" type="module"></script>'}
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
'''
def topo(r):
    return f'''<body>
<a class="pular" href="#conteudo">{vai("Pular para o conteúdo", "Skip to content")}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Code Fauna"><span aria-hidden="true">‹</span><span class="vt">Code Fauna</span></a>
  <a class="marca" href="{r}">Groundhog.cast</a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="pt" aria-pressed="true" aria-label="PT, português">PT</button><button type="button" data-lang="en" aria-pressed="false" aria-label="EN, English">EN</button></div>
</div></header>
<main id="conteudo" tabindex="-1">
'''
def pe(r):
    return f'''</main>
<footer class="rodape">
  <p>{vai("Groundhog.cast faz parte da Code Fauna: jogos educacionais gratuitos e de código aberto, por Yury Cavalcante.", "Groundhog.cast is part of Code Fauna: free, open source educational games by Yury Cavalcante.")}</p>
  <p class="links"><a href="{r}">{vai("Jogar", "Play")}</a><a href="{r}ementa/">{vai("Ementa", "Syllabus")}</a><a href="{r}aulas/">{vai("Aulas para ler", "Lessons to read")}</a><a href="/code-fauna/">{vai("Todos os jogos", "All games")}</a><a href="https://github.com/YUCAVALCANTE/groundhog-cast">GitHub</a><a href="/code-fauna/privacidade/">{vai("Privacidade", "Privacy")}</a><a href="/code-fauna/termos/">{vai("Termos", "Terms")}</a></p>
</footer>
</body>
</html>
'''
def curso(u):
    return {"@context": "https://schema.org", "@type": "Course", "name": "Groundhog.cast · Curso de previsão de séries temporais", "url": u, "image": URL + "img/og.jpg",
      "description": "Como prever vendas, estoque e demanda com séries temporais, e dizer o tamanho do erro: palpite simples, validação em várias datas, suavização exponencial e Holt-Winters, ARIMA e SARIMA, Prophet, LightGBM, faixas de previsão e monitoramento.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "educationalLevel": "Intermediário", "coursePrerequisites": "Python básico: variáveis, listas e funções. Média e leitura de gráfico.",
      "teaches": ["previsão de séries temporais", "validação temporal", "MAE, MAPE e MASE", "suavização exponencial e Holt-Winters", "ARIMA e SARIMA", "Prophet", "LightGBM para séries", "previsão de demanda", "intervalos de previsão", "detecção de anomalias"],
      "provider": PROV, "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS}H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {S[m['numero'] - 1]['nome_pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
NM, NQ = len(C["mundos"]), len(C["ordem"])
saida = {}
# ---------- o jogo
lista = "\n".join(f'      <li><a href="aulas/{m["numero"]:02d}/">{e(S[m["numero"] - 1]["nome_pt"])}: {e(m["tema"]["pt"])}</a> ' + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
saida["index.html"] = cabeca("", "", "Curso grátis de séries temporais em Python · Groundhog.cast", "Aprenda a prever vendas e demanda com Python: Holt-Winters, ARIMA, Prophet e LightGBM, medindo o erro. Jogo gratuito, em português e inglês.", curso(URL), jogo=True) + f'''<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Groundhog.cast: curso gratuito de previsão de séries temporais</h1>
    <p>Uma série temporal é uma medida repetida no tempo: vendas por dia, passageiros por mês, energia por hora. Com a Groundhog, uma marmota de papel, você aprende a prever o que vem, a comparar com o palpite mais simples e a dizer a chance de estar errado. São {NM} mundos, {NQ} missões, um projeto final e certificado gratuito, em português e inglês, sem instalar nada.</p>
    <p>Abrindo o livro…</p>
    <ol>
{lista}
    </ol>
    <p><a href="ementa/">Ver a ementa completa</a></p>
  </div>
</main>
<noscript><p class="carregando">O jogo precisa de JavaScript. As <a href="aulas/">aulas para ler</a> funcionam sem ele.</p></noscript>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
# ---------- a ementa: o livro, com as doze cenas de pé
def trecho(m):
    n = m["numero"]; w = S[n - 1]
    itens = "".join(f"<li>{d('span', C['missoes'][i]['titulo'])}</li>" for i in m["missoes"])
    return f'''<li class="trecho-em" id="mundo-{n}">
  <div class="te-arte">{img("../", f"cena-{n:02d}-pronto.webp", 620, 446)}</div>
  <article><h3>{vai(f"{n:02d}. " + w["nome_pt"], f"{n:02d}. " + w["nome"])}</h3>
    {duas("p", m["tema"]["pt"], m["tema"]["en"], "te-tema")}
    <ul class="te-missoes">{itens}</ul>
    <p class="te-sabe"><b>{vai("Você sai sabendo", "You'll be able to")}</b> {d("span", m["sabe"])}</p>
    <a class="te-aula" href="../aulas/{n:02d}/">{vai(f"Ler a aula de {w['nome_pt']}", f"Read the {w['nome']} lesson")}</a>
  </article></li>'''
partes = ""
for a in range(1, len(ATO) + 1):
    ms = [m for m in C["mundos"] if m["ato"] == a]; x = ATO[a - 1]
    partes += f'<section class="parte" aria-labelledby="parte-{a}"><h2 id="parte-{a}">{vai(f"Parte {a}: {x[0]}", f"Part {a}: {x[1]}")}</h2>{duas("p", x[2], x[3], "parte-frase")}<ol start="{ms[0]["numero"]}">{"".join(trecho(m) for m in ms)}</ol></section>'
gente = [("groundhog", 440, 480, "Groundhog", "Groundhog", "Marmota e guia. Todo ano adivinhava o fim do inverno, e errava. Cansou, e foi aprender a medir o próprio erro.", "A groundhog and your guide. Every year she guessed the end of winter, and missed. She got tired of it and went to learn to measure her own error."),
 ("raposa", 360, 480, "Prefeita Raposa", "Mayor Fox", "Quer um número só, e para hoje. Com ela você aprende a entregar a faixa e a defender o que não sabe.", "She wants one single number, today. With her you learn to hand over a range and to defend what you don't know."),
 ("alce", 460, 480, "Seu Alce", "Mr Moose", "Dono do armazém. Sobra custa, falta custa mais: ele paga a conta de cada previsão.", "He owns the warehouse. Leftovers cost money, running out costs more: he pays the bill for every forecast.")]
cast = "".join(f'<li>{img("../", f"{g[0]}.webp", g[1], g[2])}<div><h3>{vai(g[3], g[4])}</h3>{duas("p", g[5], g[6])}</div></li>' for g in gente)
perg = [("Preciso saber programar?", "Do I need to know how to program?", "Um pouco de Python: variáveis, listas e funções. Se ainda não tem, comece pelo Coral.py, também gratuito. Uma base de estatística ajuda, e há o Finch.stat.", "A little Python: variables, lists and functions. If you're not there yet, start with Coral.py, also free. Some statistics helps, and there's Finch.stat."),
 ("Preciso de matemática avançada?", "Do I need advanced maths?", "Não. Média, diferença e porcentagem resolvem as contas à mão. O resto o Python faz, e o jogo explica o que o número quer dizer.", "No. Averages, differences and percentages cover the sums done by hand. Python does the rest, and the game explains what the number means."),
 ("Só ensina o básico?", "Is it only the basics?", "Não. Começa na primeira data e vai até validação com várias datas de corte, SARIMA com variável externa, Prophet, LightGBM com defasagens, faixas calibradas e alerta de modelo que envelheceu. O projeto final é um caso inteiro, com teste guardado e uma decisão para defender.", "No. It starts at the first date and goes up to validation with several cut dates, SARIMA with an outside variable, Prophet, LightGBM with lags, calibrated ranges and an alert for a model that has aged. The final project is a full case, with a held-back test and a decision to defend."),
 ("Preciso instalar ou pagar alguma coisa?", "Do I have to install or pay for anything?", "Não. O Python roda no navegador. Prophet e Chronos, que não cabem nele, têm cadernos opcionais do Google Colab. Na oficina livre você pode usar a sua própria série, e ela não sai do aparelho.", "No. Python runs in your browser. Prophet and Chronos, which don't fit in it, have optional Google Colab notebooks. In the open workshop you can use your own series, and it never leaves your device."),
 ("Tem certificado?", "Is there a certificate?", f"Tem, gratuito, de {HORAS} horas, depois das {NQ} missões e do projeto final. Com a sua conta, ele ganha um código de verificação.", f"Yes, a free {HORAS}-hour one, after the {NQ} missions and the final project. With your account it gets a verification code.")]
bruto = lambda s: s
LINHAS = [("a", "Em 85% dos anos", "In 85% of the years", "Essa é a nota de Chuck, a marmota de Staten Island, a primeira da lista. Com várias marmotas e vinte anos, alguma sempre parece boa.", "That's the score of Chuck, the Staten Island groundhog, first on the list. With several groundhogs and twenty years, one will always look good."),
 ("b", "Em metade dos anos", "In half of the years", "Seria o esperado de uma moeda. Phil ficou abaixo disso: 35%. Uma previsão pior que o palpite mais simples não serve, por mais famosa que seja.", "That's what you'd expect from a coin. Phil did worse: 35%. A forecast that loses to the simplest guess is no use, however famous it is."),
 ("c", "Em 35% dos anos", "In 35% of the years", "Isso mesmo: menos que uma moeda. O curso começa daqui. Antes de confiar em qualquer previsão, compare com o palpite mais simples, e em muitas datas.", "That's right: worse than a coin. The course starts here. Before trusting any forecast, compare it with the simplest guess, on many dates.")]
linhas = "".join(f'<label><input type="radio" name="linha" value="{v}">{vai(p, i)}</label>' for v, p, i, _, _ in LINHAS)
porques = "".join(f'<p data-porque="{v}" data-l="pt" hidden>{neg(p)}</p><p data-porque="{v}" data-l="en" lang="en" hidden>{neg(i)}</p>' for v, _, _, p, i in LINHAS)
saida["ementa/index.html"] = cabeca("../", "ementa/", "Ementa: previsão de séries temporais · Groundhog.cast", "Os 12 mundos do Groundhog.cast: decomposição, validação temporal, Holt-Winters, ARIMA, Prophet, LightGBM, faixas de previsão e anomalias.", curso(URL + "ementa/")) + topo("../") + f'''<section class="capa">
  <img class="capa-vila" src="../img/vila.webp" alt="" width="1500" height="900">
  <div class="capa-tx">
    <h1>{img("../", "logo.webp", 1100, 260, "capa-logo", "")}<span class="visualmente-oculto">Groundhog.cast: </span><span class="capa-h1">{vai("Previsão de séries temporais, com o erro à mostra", "Time series forecasting, with the error in plain sight")}</span></h1>
    {duas("p", "Olhe para trás. Olhe adiante. Assuma o erro.", "Look back. Look ahead. Own the error.", "slogan")}
    {duas("p", "Quantos pães assar amanhã? Quanta lenha comprar para o inverno? Em 12 mundos, você separa tendência e estação, testa cada método em datas que ele nunca viu e entrega a previsão com a chance de estar errada.", "How many loaves to bake tomorrow? How much firewood to buy for winter? Across 12 worlds, you split trend from season, test each method on dates it has never seen and hand over the forecast with its chance of being wrong.", "lead")}
    <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="#livro">{vai("Ver os 12 mundos", "See the 12 worlds")}</a></p>
    <ul class="fatos"><li><b>{NQ}</b> {vai("missões", "missions")}</li><li><b>{HORAS} h</b> {vai("de curso", "of course")}</li><li><b>PT · EN</b> {vai("nos dois idiomas", "in both languages")}</li><li><b>R$ 0</b> {vai("com certificado", "certificate included")}</li></ul>
  </div>
  {img("../", "groundhog-feliz.webp", 440, 480, "capa-bicho", "")}
</section>
<section class="papel prova" aria-labelledby="prova-t">
  <h2 id="prova-t">{vai("Experimente: a marmota acerta?", "Try it: does the groundhog get it right?")}</h2>
  {duas("p", "Todo dia 2 de fevereiro, Phil, a marmota mais famosa dos Estados Unidos, prevê se o inverno vai acabar cedo. Em quantos dos anos de 2006 a 2025 acertou?", "Every 2 February, Phil, the most famous groundhog in the United States, predicts whether winter will end early. In how many of the years from 2006 to 2025 was the forecast right?")}
  <div data-prova><fieldset class="linhas"><legend class="visualmente-oculto">{vai("Escolha uma resposta", "Choose an answer")}</legend>{linhas}</fieldset><div class="porques" aria-live="polite">{duas("p", "Toque em uma resposta para conferir.", "Tap an answer to check it.", "toque")}{porques}</div></div>
  <p class="fonte">{vai("Fonte:", "Source:")} <a href="https://www.noaa.gov/heritage/stories/grading-groundhogs" rel="noopener">NOAA, Grading the Groundhogs</a></p>
</section>
<div id="livro" class="livro">{partes}</div>
<section class="papel projeto-em"><div>
  <p class="kicker">{vai("Projeto final", "Final project")}</p><h2>{d("span", C["projeto"]["titulo"])}</h2>
  {duas("p", "Os voos domésticos do Brasil, mês a mês, com dados públicos da ANAC, e treze passos sem dica: arrumar as datas, achar o vazamento, comparar os métodos nas mesmas datas, calibrar a faixa e escolher o tamanho da equipe. No meio, abril de 2020 derruba qualquer modelo, e você precisa dizer o que fazer. No fim, a última cortina abre seis meses que ninguém viu.", "Brazil's domestic flights, month by month, from public ANAC data, and thirteen steps with no hints: fix the dates, find the leak, compare the methods on the same dates, calibrate the range and choose the size of the crew. Halfway through, April 2020 breaks every model, and you have to say what to do. At the end, the last curtain opens six months nobody has seen.")}
  {duas("p", "Com **75 pontos** e os quatro passos essenciais certos, o certificado é seu.", "With **75 points** and the four essential steps right, the certificate is yours.")}</div>
  {img("../", "selos/projeto.webp", 240, 240)}
</section>
<section class="turma" aria-labelledby="turma-t"><h2 id="turma-t">{vai("Quem mora em Seis Semanas", "Who lives in Six Weeks")}</h2><ul>{cast}</ul></section>
<section class="papel perguntas"><h2>{vai("Perguntas antes de começar", "Questions before you start")}</h2>{"".join(f"<details><summary>{vai(q[0], q[1])}</summary>{duas('p', q[2], q[3], f=bruto)}</details>" for q in perg)}
  <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar pelo mundo 1", "Start with world 1")}</a></p></section>
''' + pe("../")

# ---------- aulas para ler
def pergunta(x):
    """A pergunta de revisão da missão, com as três respostas e a explicação fechada."""
    q = x["revisao"][0]
    return f'''<div class="aula-pergunta"><p class="ap-q">{d("span", q["enunciado"])}</p><ol type="A">{"".join(f"<li>{d('span', o['texto'])}</li>" for o in q["opcoes"])}</ol><details><summary>{vai("Pense antes de abrir a resposta", "Think before opening the answer")}</summary>{"".join(f"<p><strong>{'ABC'[k]}.</strong> {d('span', o['texto'])}</p>" for k, o in enumerate(q["opcoes"]) if o.get("certa"))}{d("div", q["explica"], "", rico)}</details></div>'''
def fundo(x):
    """O aprofundamento da missão, com o código de exemplo quando há."""
    f = x.get("fundo")
    if not f: return ""
    cod = "".join(f'<figure class="quadro q-codigo" data-l="{l}"{"" if l == "pt" else " hidden"}><figcaption><code>{e(f["codigo"]["arquivo"][l])}</code></figcaption><pre class="trecho" tabindex="0"><code>{e(f["codigo"]["codigo"][l])}</code></pre></figure>' for l in ("pt", "en")) if "codigo" in f else ""
    return f'<div class="aula-fundo"><h3>{vai("Para ir mais fundo", "Going deeper")}: {d("span", f["titulo"])}</h3>{d("div", f["texto"], "", rico)}{cod}</div>'
def aula(m):
    n = m["numero"]; w = S[n - 1]; nome = w["nome_pt"]; corpo = ""
    for k, i in enumerate(m["missoes"], 1):
        x = C["missoes"][i]; q = x["quem"]
        termos = "".join(f'<dt>{d("span", t["t"])}</dt><dd>{d("span", t["d"])}</dd>' for t in x["termos"])
        corpo += f'''<section class="papel aula-parte" id="{i}">
  <p class="kicker">{vai(f"Parte {k} de {len(m['missoes'])}", f"Part {k} of {len(m['missoes'])}")}</p><h2>{d("span", x["titulo"])}</h2>
  <div class="fala"><img class="fala-ret" src="../../img/retrato-{q}.webp" alt="" width="200" height="200" loading="lazy"><div class="fala-papel"><p class="fala-quem">{vai(*QUEM[q])}</p>{d("div", x["abertura"], "", rico)}</div></div>
  {d("div", x["ideia"], "aula-ideia", rico)}
  {pergunta(x)}
  <div class="aula-termos"><h3>{vai("Palavras novas", "New words")}</h3><dl>{termos}</dl></div>
  {fundo(x)}<p class="aula-regra"><b>{vai("Para o caderno", "For the notebook")}</b> {d("span", x["regra"])}</p>
  <p><a class="btn vazado mini" href="../../#/missao/{i}">{vai("Praticar no jogo", "Practise in the game")}</a></p>
</section>'''
    ant = f'<a class="btn vazado" href="../{n-1:02d}/">{vai("‹ " + S[n-2]["nome_pt"], "‹ " + S[n-2]["nome"])}</a>' if n > 1 else ""
    prox = f'<a class="btn tinta" href="../{n+1:02d}/">{vai(S[n]["nome_pt"] + " ›", S[n]["nome"] + " ›")}</a>' if n < NM else f'<a class="btn tinta" href="../../">{vai("Começar a jogar", "Start playing")}</a>'
    u = f"aulas/{n:02d}/"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f"{nome}: {m['tema']['pt']}", "url": URL + u, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "learningResourceType": "Aula", "teaches": m["tema"]["pt"], "image": URL + "img/og.jpg",
          "isPartOf": {"@type": "Course", "name": "Groundhog.cast · Curso de previsão de séries temporais", "url": URL, "description": "Curso gratuito de previsão de séries temporais.", "provider": PROV}, "provider": PROV}
    tit = f"{nome}: {m['tema']['pt'].rstrip('.')} · Groundhog.cast"
    if len(tit) > 60: tit = f"{nome} · Séries temporais · Groundhog.cast"
    desc = f"Aula grátis, {n} de 12: previsão de séries temporais. " + w["missao"]["pt"].replace("**", "")
    saida[u + "index.html"] = cabeca("../../", u, tit, desc[:155], ld, "article") + topo("../../") + f'''<div class="pagina larga">
  <a class="voltar" href="../">{vai("‹ Todas as aulas", "‹ All lessons")}</a>
  <header class="aula-capa papel"><div><p class="kicker">{vai(f"Aula {n} de {NM}", f"Lesson {n} of {NM}")}</p><h1>{vai(nome, w["nome"])}</h1>{duas("p", m["tema"]["pt"], m["tema"]["en"], "lead")}{d("p", w["missao"])}</div>{img("../../", f"cena-{n:02d}-pronto.webp", 620, 446, "", "")}</header>
{corpo}
  <p class="acoes aula-nav">{ant}{prox}</p>
</div>''' + pe("../../")
for m in C["mundos"]: aula(m)
indice = "".join(f'<li><a href="{m["numero"]:02d}/">{img("../", f"cena-{m['numero']:02d}-pronto.webp", 620, 446)}<b>{m["numero"]}. {vai(S[m["numero"]-1]["nome_pt"], S[m["numero"]-1]["nome"])}</b>{duas("small", m["tema"]["pt"], m["tema"]["en"])}</a></li>' for m in C["mundos"])
saida["aulas/index.html"] = cabeca("../", "aulas/", "Aulas para ler: séries temporais · Groundhog.cast", "As 12 aulas do Groundhog.cast em texto: decomposição, validação temporal, Holt-Winters, ARIMA, Prophet, LightGBM e faixas de previsão.",
    {"@context": "https://schema.org", "@type": "ItemList", "name": "Aulas do Groundhog.cast", "itemListElement": [{"@type": "ListItem", "position": m["numero"], "name": S[m["numero"]-1]["nome_pt"], "url": f"{URL}aulas/{m['numero']:02d}/"} for m in C["mundos"]]}) + topo("../") + f'''<div class="pagina larga"><header class="papel"><h1>{vai("O almanaque para ler", "The reading almanac")}</h1>{duas("p", "As mesmas lições do jogo, para ler com calma ou imprimir. A prática, com as bancadas, a cortina e o Python, fica no jogo.", "The same lessons as the game, to read at your own pace or print. The practice, with the benches, the curtain and Python, is in the game.", "lead")}<p class="acoes"><a class="btn tinta" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="../ementa/">{vai("Ver a ementa", "See the syllabus")}</a></p></header>
<ol class="indice">{indice}</ol></div>''' + pe("../")
# ---------- 404 (caminhos absolutos: ela aparece em qualquer endereço)
B = "/groundhog-cast/"
saida["404.html"] = cabeca(B, "404.html", "Página não encontrada · Groundhog.cast", "Esta página não existe.", {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}).replace('<link rel="canonical" href="' + URL + '404.html">', '<meta name="robots" content="noindex">') + topo(B) + f'''<div class="pagina"><section class="papel perdida">{img(B, "groundhog-preocupa.webp", 440, 480, "", "")}<div><p class="kicker">404</p><h1>{vai("Esta página não levantou", "This page didn't pop up")}</h1>{duas("p", "O endereço pode ter um erro de digitação. O Groundhog folheou o livro inteiro.", "There may be a typo in the address. Groundhog leafed through the whole book.")}<p class="acoes"><a class="btn tinta" href="{B}">{vai("Voltar ao livro", "Back to the book")}</a><a class="btn vazado" href="{B}aulas/">{vai("Ver as aulas", "See the lessons")}</a></p></div></section></div>''' + pe(B)

errado = []
for cam, txt in saida.items():
    f = RAIZ / cam
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: errado.append(cam)
    else:
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt, encoding="utf-8")
if errado: sys.exit("fora de dia (rode python3 ferramentas/gerar_paginas.py): " + ", ".join(errado))
print(f"{len(saida)} páginas " + ("em dia" if "--conferir" in sys.argv else "geradas"))

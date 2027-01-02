"""Groundhog.cast: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json.

O código das missões é escrito uma vez, com nomes em português, dentro de cod(...). A versão em inglês sai do
glossário abaixo, palavra por palavra (distancia_exata vira distance_exact). Comentários e frases vão entre «português|inglês».
ferramentas/conferir_codigo.py roda os dois idiomas."""
import keyword, re, builtins

GLOSS = dict(x.split("=") for x in """
serie=series series=series_list vendas=sales venda=sale dia=day dias=days mes=month meses=months semana=week semanas=weeks ano=year anos=years data=date datas=dates valor=value valores=values passado=past futuro=future real=actual reais=actuals
previsto=forecast previsao=forecast prever=forecast_with previstos=forecasts previsoes=forecasts erro=error erros=errors medio=mean media=mean medias=means soma=total_sum total=total contagem=count buraco=gap buracos=gaps falta=missing faltas=missing repetido=duplicate repetidos=duplicates
arrumar=tidy completar=complete semanal=weekly diario=daily diaria=daily horario=hourly estacao=season estacoes=seasons sazonal=seasonal ingenuo=naive ingenua=naive tendencia=trend resto=remainder separar=split_parts centrada=centred movel=moving janela=window ciclo=cycle
corte=cut cortes=cuts origem=origin origens=origins passo=step horizonte=horizon tamanho=size inicio=start fim=end primeiro=first ultimo=last ultimos=last ultima=last referencia=baseline modelo=model modelos=models treino=train teste=test validar=validate avaliar=evaluate
medir=measure medida=measure unidade=unit vies=bias custo=cost custos=costs sobra=left sobrar=left_over faltar=run_out pedido=order pedidos=orders estoque=stock quantidade=quantity melhor=best pior=worst menor=lowest maior=highest
suavizar=smooth nivel=level nivel_novo=new_level inclinacao=slope alfa=alpha beta=beta gama=gamma amortecer=damp fator=factor fatores=factors indice=index indices=indexes peso=weight pesos=weights novo=new nova=new antigo=old anterior=previous
autocorrelacao=autocorrelation atraso=lag atrasos=lags diferenca=difference diferencas=differences desfazer=undo pegada=footprint pegadas=footprints limite=limit acaso=chance passeio=walk residuo=residual residuos=residuals
neve=snow informada=reported prevista=predicted visitantes=visitors pista=slope_visitors ordem=order feriado=holiday feriados=holidays pascoa=easter carnaval=carnival promocao=sale_day quebra=break_point quebras=break_points curva=curve seno=sine cosseno=cosine
item=item itens=items demanda=demand intervalo=interval intervalos=intervals tabela=table coluna=column colunas=columns linha=row linhas=rows alvo=target grupo=group grupos=groups raro=rare raros=rare venda_zero=zero_sale zeros=zeros defasagens=lag_table
faixa=band faixas=bands margem=margin cobertura=coverage largura=width quantil=quantile quantis=quantiles calibrar=calibrate calibragem=calibration baixo=low alto=high dentro=inside fora=outside cenario=scenario
alerta=alert alertas=alerts limiar=threshold seguidos=in_a_row regra=rule mudanca=change mudou=changed antes=before depois=after novos=new velho=old velhos=old robusto=robust mediana=median desvio=deviation comum=usual anomalia=anomaly anomalias=anomalies
lojas=shops loja=shop cidade=town soma_lojas=shop_sum ajustar=adjust ajustado=adjusted parte=share partes=shares proporcao=proportion proporcoes=proportions
resultado=result resultados=results lista=items posicao=position quantos=how_many quantas=how_many de=of da=of do=of dos=of das=of em=in no=in na=in por=per com=with sem=without e=and ou=or ate=until todos=all_of cada=each outro=other outra=other mesmo=same mesma=same igual=equal
um=one dois=two tres=three uma=one duas=two zero=zero vazio=empty reta=line marca=marks guarda=keeps conta=counts usa=uses aprende=learns repete=repeats volta=returns cresce=grows cai=falls sobe=rises some=vanishes ignora=ignores espera=expects nao=not so=only mais=more menos=less dobro=double metade=half curto=short longo=long
texto=text caderno=notebook padaria=bakery feira=fair pao=bread lenha=firewood cafe=coffee farmacia=pharmacy mercado=market usina=plant ajuste=fit ajustes=fits simples=simple dupla=double_one sombra=shadow hoje=today amanha=tomorrow sabado=saturday domingo=sunday segunda=monday
vence=beats ganho=gain semente=seed sorteio=rng amostra=sample conjunto=set_of chave=key nome=name inteiro=integer perto=near longe=far aprovado=approved curvas=curves primeira=first bom=good doze=twelve mao=hand meio=middle rampa=ramp reguas=rulers ruido=noise calendario=calendar camadas=layers etapas=stages tudo=everything curta=short cortina=curtain chegada=arrival aviso=notice regiao=region produto=product produtos=products parecido=similar parecidos=similar
botao=button janelas=windows juntar=combine ponto=point rastreio=tracking testes=tests escolher=choose fechar=close_sum geada=frost conformal=conformal leque=fan perda=quantile_loss reconciliar=reconcile sino=bell tamanhos=sizes comparar=compare registros=records metodo=method metodos=methods
""".split())
# palavras que já valem nos dois idiomas
IGUAIS = set(keyword.kwlist) | set(dir(builtins)) | set("""
True False None self test tests py json csv ipynb np numpy pd pandas array dot sqrt argsort argmin argmax mean sum abs max min round astype float64 int64 zeros ones full where arange isclose allclose shape clip log log2 exp T linspace random default_rng normal
stack vstack column_stack concatenate cumsum diff std var median quantile sort unique nan isnan nanmean axis poisson binomial copy tolist size lstsq linalg rcond eye cos sin pi tile repeat append extend items keys values get setdefault pop sorted reversed enumerate zip range len
q x y z i j k n m d r s v p b c w u t g h f a o l X W C A B Q R P Z e math import from as def return for in if else elif while assert print DataFrame Series date_range to_datetime read_csv asfreq resample groupby reindex freq D W M MS H periods index loc iloc ffill interpolate dt dayofweek month year drop_duplicates
statsmodels api sm tsa holtwinters ExponentialSmoothing SimpleExpSmoothing Holt statespace sarimax SARIMAX STL seasonal seasonal_periods trend damped_trend add mul fit forecast resid aic bic exog order seasonal_order period robust stats diagnostic acorr_ljungbox lags lb_pvalue disp maxiter stattools adfuller acf pacf nlags
prophet Prophet ds yhat yhat_lower yhat_upper holidays holiday lower_window upper_window changepoint_prior_scale seasonality_mode interval_width predict make_future_dataframe multiplicative additive lightgbm lgb LGBMRegressor HIST PISTA croston days maximum holt parse_dates center test_size dates dtype sklearn linear_model LinearRegression ensemble HistGradientBoostingRegressor train_test_split shuffle TimeSeriesSplit n_splits split model_selection cross_val_score
params objective train Dataset statsforecast AutoARIMA season_length stepwise CrostonSBA TSB alpha_d alpha_p MSTL max_train_size kpss arima auto models wape n_estimators learning_rate num_leaves verbose iso timedelta datetime date isoformat fromisoformat strip split join lower upper replace startswith endswith format int float str list dict set tuple bool inf ddof method linear left right inner merge on how level sigma alpha beta gamma phi damped smoothing_level smoothing_trend smoothing_seasonal optimized
chronos Chronos BaseChronosPipeline from_pretrained predict_quantiles quantile_levels prediction_length context torch tensor amazon bolt timesfm shift rolling dropna fillna reset_index rename head tail describe isna any all voos ceil hw ses key pinball UTC tz_convert tz_localize America Sao_Paulo hour h_ sd mae rmse mape mase ok total base normal item data valor_ ignore warnings filterwarnings MAE MASE
""".split())
_ID = re.compile(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_0-9]*")
FALTAM = set()

def _palavra(w):

    if w in GLOSS: return GLOSS[w]
    if w.lower() in GLOSS: g = GLOSS[w.lower()]; return g.upper() if w.isupper() and len(w) > 1 else g[0].upper() + g[1:] if w[0].isupper() else g
    return None

def _nome(m, avisa=True):
    w = m.group(0)
    if w in IGUAIS: return w
    t = _palavra(w)
    if t: return t
    sai = []
    for p in re.split(r"(_|\d+)", w):
        if not p or p == "_" or p.isdigit(): sai.append(p); continue
        t = _palavra(p) if p not in ("test",) else p
        if t is None:
            if avisa and p not in IGUAIS and p.lower() not in IGUAIS: FALTAM.add(p)
            t = p
        sai.append(t)
    return "".join(sai)

def traduz(src, avisa=True):
    """Só o código; o que está em «pt|en» já vem escrito nos dois idiomas."""
    partes = re.split(r"(«[^»]*»)", src)
    return "".join(p[1:-1].split("|")[1] if p.startswith("«") else _ID.sub(lambda m: _nome(m, avisa), p) for p in partes)

def cod(src):
    if isinstance(src, dict): return src
    src = src.strip("\n")
    return {"pt": re.sub(r"«([^|»]*)\|[^»]*»", r"\1", src), "en": traduz(src)}

def L(pt, en):
    """Texto nos dois idiomas. Dentro de `crases`, o código pode ficar em português nos dois: o inglês é traduzido pelo glossário."""
    return {"pt": pt, "en": re.sub(r"`([^`]+)`", lambda m: "`" + traduz(m.group(1), False) + "`", en)}

def dois(s):
    """Conta ou código solto, sem frase: o inglês sai do glossário e a vírgula decimal vira ponto. Com palavra fora das `crases`, pede L()."""
    if not isinstance(s, str): return s
    fora = re.sub(r"`[^`]*`", "", s)
    if re.search(r"[A-Za-zÀ-ÿ]{2,}", fora): raise ValueError(f"texto num idioma só: {s!r}. Use L(pt, en)")
    troca = lambda m: m.group(0).translate(str.maketrans(",.", ".,"))
    return L(s, "".join(p if p.startswith("`") else re.sub(r"\d+(?:[.,]\d+)+", troca, p) for p in re.split(r"(`[^`]*`)", s)))

# ---------- contextos ----------
def codigo(arquivo, src): return {"tipo": "codigo", "arquivo": cod(arquivo), "codigo": cod(src)}
def saida(pt, en=None, titulo=None): return {"tipo": "saida", "texto": L(pt, en) if en else cod(pt), **({"titulo": titulo} if titulo else {})}
def tabela(colunas, linhas, legenda=None): return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None): return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": dois(explica), "pistas": [dois(p) for p in pistas]}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": dois(p)} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)] para as certas e (texto, False, porque) para as erradas: o porquê aparece quando a pessoa marca por engano."""
    assert any(o[1] for o in opcoes) and not all(o[1] for o in opcoes) and all(o[1] or len(o) == 3 for o in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c, **({"porque": dois(p[0])} if p else {})} for t, c, *p in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)


def cacar(enunciado, arquivo, src, alvos, explica, pistas, porques=None, contexto=None):
    """Marcar linhas do código. alvos = trechos (em português) que identificam cada linha certa; porques = {trecho: por que não é essa}."""
    c = cod(src); pt, en = c["pt"].split("\n"), c["en"].split("\n"); assert len(pt) == len(en)
    def onde(t):
        q = [i for i, l in enumerate(pt) if t in l]; assert len(q) == 1, (t, q); return q[0]
    return _base("cacar", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), linhas=[a if a == b else {"pt": a, "en": b} for a, b in zip(pt, en)], alvos=sorted(onde(a) for a in alvos),
                 porques={str(onde(k)): v for k, v in (porques or {}).items()} or None)

def desenhar(enunciado, serie, h, max, explica, pistas, cortes=4, passo=None, hist=21, m=None, ref=None, contexto=None):
    """A pessoa desenha a previsão à mão e abre a cortina. max = maior erro médio aceito."""
    return _base("desenhar", enunciado, explica, pistas, contexto, serie=serie, h=h, max=max, cortes=cortes, passo=passo or h, hist=hist, m=m, ref=ref)

def cortina(enunciado, serie, h, metodos, certa, explica, pistas, cortes=5, passo=None, hist=28, m=None, pula=None, porque=None, contexto=None):
    """metodos = [(id do método em series.js, nome, parâmetros)]; certa = posição de quem tem a menor média. O jogo confere."""
    return _base("cortina", enunciado, explica, pistas, contexto, serie=serie, h=h, metodos=[{"metodo": a, "nome": n, **(x[0] if x else {})} for a, n, *x in metodos], certa=certa, cortes=cortes, passo=passo or h, hist=hist, m=m, pula=pula, porque=porque)

def disco(enunciado, serie, certo, explica, pistas, min=2, max=14, ini=4, pontos=84, rotulo=None, contexto=None):
    return _base("disco", enunciado, explica, pistas, contexto, serie=serie, certo=certo, min=min, max=max, ini=ini, pontos=pontos, rotulo=rotulo)

def op(v, pt, en=None): return {"v": v, "t": L(pt, en or pt)}
def param(id, rot, ops, ini=None, nota=None, curto=None):
    d = {"id": id, "rot": rot, "ops": ops}
    if ini is not None: d["ini"] = ini
    if nota: d["nota"] = nota
    if curto: d["curto"] = curto
    return d
def meta(texto, m, op, x, porque=None): return {"t": texto, "m": m, "op": op, "x": x, **({"porque": porque} if porque else {})}
def prever(q, ops, certa, fim): return {"q": q, "ops": ops, "certa": certa, "fim": fim}
def bancada(enunciado, lab, campos, colunas, solucao, explica, pistas, metas=None, cobrir=None, cobrirTx=None, prever=None, graf=None, fixos=None, contexto=None):
    """solucao = lista de configurações para rodar, na ordem; a última precisa cumprir todas as metas."""
    assert metas or cobrir; assert not cobrir or cobrirTx
    return _base("bancada", enunciado, explica, pistas, contexto, lab=lab, campos=campos, colunas=colunas, solucao=solucao, metas=metas or [], cobrir=cobrir, cobrirTx=cobrirTx, prever=prever, graf=graf, fixos=fixos or {})

def grafico(serie, titulo=None, ultimos=None, ate=None, marcas=None, extra=None, nomes=None):
    """Série do jogo desenhada na folha lisa. marcas = [(posição, texto)]; extra = {"prev": [...], "ref": [...]} depois do corte."""
    return {"tipo": "grafico", "serie": serie, **{k: v for k, v in dict(titulo=titulo, ultimos=ultimos, ate=ate, extra=extra, nomes=nomes).items() if v is not None}, **({"marcas": [{"i": i, "t": t} for i, t in marcas]} if marcas else {})}
def desenho(y, titulo=None, un=None, ini=None, freq="D", extra=None, nomes=None, nome=None):
    """Uma série curta escrita na própria missão (fictícia)."""
    return {"tipo": "grafico", "dados": {"y": y, "ini": ini, "freq": freq, "nome": nome or titulo or L("Série", "Series"), "un": un or L("vendas", "sales")}, **{k: v for k, v in dict(titulo=titulo, extra=extra, nomes=nomes).items() if v is not None}}

def caso(nome, depois="", antes="", espera="passa", porque=None):
    return {"nome": nome, "antes": cod(antes), "depois": cod(depois), "espera": espera, **({"porque": porque} if porque else {})}

def python(enunciado, arquivo, inicial, casos, solucao, explica, pistas, fixo=None, contexto=None, pacotes=None):
    """A pessoa escreve Python de verdade. fixo = (arquivo, código) só para ler; se o caso precisar dele, vai em `antes`."""
    return _base("codigo", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), inicial=cod(inicial), casos=casos, solucao=cod(solucao),
                 fixo={"arquivo": cod(fixo[0]), "codigo": cod(fixo[1])} if fixo else None, pacotes=pacotes)

def termo(t, d): return {"t": t, "d": d}

def missao(id, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, desafio=False):
    assert quem in ("groundhog", "raposa", "alce")
    assert len(etapas) in (2, 3) and all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": int(id[1:3]), "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if desafio: d["desafio"] = True
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Inverno", "Winter"), "frase": L("Olhar o passado e não espiar o futuro.", "Look at the past without peeking at the future.")},
    {"nome": L("Primavera", "Spring"), "frase": L("Medir o erro e prever com o simples.", "Measure the error and forecast with simple methods.")},
    {"nome": L("Verão", "Summer"), "frase": L("Os modelos conhecidos, contra a mesma referência.", "The well-known models, against the same baseline.")},
    {"nome": L("Outono", "Fall"), "frase": L("Dizer a chance de errar, vigiar e entregar.", "State the chance of being wrong, keep watch and deliver.")},
]
MUNDOS = [
    (1, "First Fold", L("Datas, buracos, repetições e soma por período", "Dates, gaps, duplicates and totals per period")),
    (2, "Seasons", L("Tendência, estação, feriado e resto", "Trend, season, holidays and remainder")),
    (3, "Curtain", L("Palpite simples, corte no tempo e vazamento", "Simple guesses, time cuts and leakage")),
    (4, "Scales", L("MAE, RMSE, MAPE, MASE, viés e custo", "MAE, RMSE, MAPE, MASE, bias and cost")),
    (5, "Snowball", L("Suavização exponencial, Holt e Holt-Winters", "Exponential smoothing, Holt and Holt-Winters")),
    (6, "Footprints", L("Autocorrelação, diferença e passeio aleatório", "Autocorrelation, differencing and random walks")),
    (7, "ARIMA Lodge", L("ARIMA, SARIMA e SARIMAX, com resíduos conferidos", "ARIMA, SARIMA and SARIMAX, with residuals checked")),
    (8, "Prophet Hall", L("Prophet: quebras, estações e feriados", "Prophet: breaks, seasons and holidays")),
    (9, "Many Shelves", L("Muitas séries, LightGBM, Croston e produto novo", "Many series, LightGBM, Croston and new products")),
    (10, "Fan", L("Faixa de previsão, cobertura e previsão conformal", "Prediction ranges, coverage and conformal prediction")),
    (11, "Frost", L("Anomalia, mudança de regime e quando refazer", "Anomalies, regime change and when to rebuild")),
    (12, "Almanac", L("Hierarquia, modelos prontos e a entrega", "Hierarchies, ready-made models and delivering")),
]

def caderno(arquivo, titulo, texto):
    """Caderno do Google Colab: complemento, nunca obrigatório. O jogo avisa que o serviço é de outra empresa."""
    return {"tipo": "caderno", "arquivo": arquivo, "titulo": titulo, "texto": texto}

# Groundhog.cast

**Olhe para trás. Olhe adiante. Assuma o erro.** · *Look back. Look ahead. Own the error.*

Jogo gratuito e bilíngue (PT/EN) para aprender **previsão de séries temporais**: separar tendência e estação, testar em datas que o método nunca viu, comparar com o palpite mais simples e entregar a previsão com a chance de estar errada. Passa por Holt-Winters, ARIMA, Prophet, LightGBM, faixas de previsão e alerta. É o 51º jogo da [Code Fauna](https://yucavalcante.com/code-fauna/).

- Jogar: https://yucavalcante.com/groundhog-cast/
- Ementa: https://yucavalcante.com/groundhog-cast/ementa/
- Aulas para ler, sem JavaScript: https://yucavalcante.com/groundhog-cast/aulas/

## O que tem

- 12 mundos, 36 missões, um caso novo em cada uma e um projeto final com nota. Cerca de 16 horas.
- **Desenhar**: a pessoa puxa a linha do futuro, abre a cortina e vê o erro ao lado do palpite simples.
- **Cortina**: o mesmo teste repetido em várias datas de corte, antes de escolher o método.
- **Disco**: girar até os ciclos se encaixarem e descobrir o tamanho da estação.
- **Bancada**: prever, escolher a configuração, rodar e ler o caderno. As contas são feitas na hora, no navegador.
- **Python** rodando no navegador (Pyodide, com NumPy e, quando preciso, statsmodels).
- **Oficina livre**: a pessoa traz a própria série, nove métodos disputam nas mesmas datas, e a previsão sai em CSV ou em código.
- Dois cadernos opcionais do Google Colab, com o Prophet e o Chronos (`cadernos/`).
- Certificado, revisão espaçada, "Já sei um pouco" e conta.

## De onde vêm os dados

- **Reais**: passageiros domésticos pagos no Brasil (ANAC, somados por mês em `ferramentas/dados/voos.csv`), CO₂ em Mauna Loa, vazão do Nilo e manchas solares (os três últimos vêm com o statsmodels).
- **Fictícios**, com semente fixa: a padaria, a feira, o armazém, a pista, a usina, a farmácia e o mercado de Seis Semanas. O jogo diz na tela qual é o caso.
- ARIMA, Prophet e LightGBM rodaram antes, com as bibliotecas de verdade (`ferramentas/gerar_series.py`), e o jogo mostra a tabela guardada com a versão usada.

## Como mexer

Site estático, sem etapa de build. Para abrir: `python3 -m http.server 8765` na raiz.

| Onde | O quê |
| --- | --- |
| `ferramentas/ato1.py` a `ato4.py`, `projeto_final.py` | missões e projeto, nos dois idiomas |
| `ferramentas/gerar_conteudo.py`, `gerar_paginas.py`, `gerar_cadernos.py` | escrevem `conteudo/jogo.json`, as páginas e os cadernos |
| `ferramentas/gerar_series.py` | refaz as séries e as tabelas dos modelos pesados |
| `ferramentas/arte/` | desenha cenas, personagens e molduras de papel cortado |
| `js/jogo/series.js` | métodos de previsão, medidas, autocorrelação, decomposição e as bancadas |
| `js/jogo/cortina.js`, `bancada.js`, `grafico.js`, `oficina.js`, `leitura.js` | os exercícios, os gráficos, a oficina livre e a leitura dos números colados |

## Testes

```sh
python3 ferramentas/gerar_conteudo.py --conferir && python3 ferramentas/gerar_paginas.py --conferir && python3 ferramentas/gerar_cadernos.py --conferir
python3 ferramentas/conferir_respostas.py && python3 ferramentas/conferir_codigo.py && node ferramentas/conferir_bancadas.mjs
mkdir -p code-fauna/js && echo "// vazio" > code-fauna/js/medicao.js
npm install --no-save playwright axe-core && python3 -m http.server 8765 &
node testes/leitura.mjs && node testes/jogo.mjs && node testes/conta.mjs && node testes/acessibilidade.mjs
```

`PARTE=2/4 node testes/jogo.mjs` joga só um quarto das missões, para rodar em paralelo.

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Fontes tipográficas sob SIL OFL (`fontes/`). Nome e logo seguem a política de marca da Code Fauna.

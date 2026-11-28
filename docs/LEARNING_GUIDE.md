# Guia de aprendizado — Valorant Performance Analyzer

## Fluxo e arquivos

O Streamlit executa `app.py` novamente quando um widget muda. A fonte é escolhida entre CSV fictício, upload e formulário manual. O formulário guarda dicionários em `st.session_state` apenas durante a sessão. `app.py` chama `validate`, aplica filtros, chama `summary` e `grouped`, exibe tabelas e gráficos e oferece downloads. `src/analysis.py` separa regras da interface; `data/sample_matches.csv` contém dados inventados; `tests/test_analysis.py` verifica cálculos e entradas; `requirements.txt` lista dependências; `.streamlit/config.toml` define o tema.

## Funções e decisões

`validate` confere colunas, datas, resultado e números, devolvendo uma cópia normalizada ou lançando `ValueError`. Não elimina linhas inválidas. `summary` soma abates, mortes e assistências antes de dividir: K/D = soma de abates / soma de mortes; KDA = (soma de abates + soma de assistências) / soma de mortes. Isso difere da média de razões por partida. Uma divisão por zero retorna `None` e aparece como travessão. A taxa de vitória divide vitórias por todas as partidas, inclusive empates. `grouped` usa `groupby` e `agg` para contar e calcular médias por mapa ou agente. O destaque usa ACS máximo e mínimo, inclusive empates; ACS não mede tudo que acontece numa partida.

Pandas representa tabelas com `DataFrame`, filtra com máscaras booleanas e lê ou grava CSV. Streamlit oferece widgets, formulário, gráficos e estado de sessão. Pytest verifica resultados com `assert` e erros com `pytest.raises`. `pathlib` encontra a amostra. JSON armazena o relatório em formato legível por programas. `try/except` mostra erros sem encerrar a interface de forma inesperada.

## Alterar e praticar

Para adicionar uma métrica, defina a fórmula em `summary`, mostre-a em `app.py` e escreva um teste com resultado calculado à mão. Para adicionar um campo, atualize `COLUMNS`, validação, formulário, CSV e documentação. Rode `python -m pytest` no ambiente virtual.

Perguntas para entrevista: por que dividir somas em vez de tirar média dos K/D? Como tratar zero mortes? Por que validar antes de filtrar? Qual a diferença entre `session_state` e persistência em disco? Por que uma média com poucas partidas exige cuidado? O que ACS deixa de representar?

Exercícios sem IA: (1) calcule os indicadores de duas partidas à mão e compare; (2) crie um teste para resultado inválido; (3) adicione média de assistências; (4) crie CSV com datas inválidas e confira a mensagem; (5) explique o percurso do arquivo até o relatório.

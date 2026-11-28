# Valorant Performance Analyzer

Painel local e independente em Streamlit para analisar partidas de Valorant registradas pelo jogador. O projeto não é afiliado à Riot Games e não usa API, credenciais ou serviços pagos.


![Dashboard](assets/dashboard.jpg)

## Recursos

Base fictícia, importação CSV, cadastro manual na sessão, filtros por período/mapa/agente, K/D e KDA agregados, taxa de vitória, ACS médio, desempenho por agente e mapa, evolução do ACS, destaques por maior e menor ACS, exportação CSV e relatório JSON. O critério dos destaques é apenas ACS, não uma avaliação completa da contribuição do jogador. Empates entram no total usado na taxa de vitória; com zero mortes, as razões são indefinidas.

## Instalação no Windows

Instale Python 3.12 ou superior e execute no PowerShell dentro desta pasta:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Para testar: `.\.venv\Scripts\python.exe -m pytest`.

## Uso e exemplo

Selecione a amostra simulada ou importe um CSV UTF-8, separado por vírgulas, com `date,map,agent,result,kills,deaths,assists,acs`. Datas usam `AAAA-MM-DD`, resultado aceita `win`, `loss` ou `draw`, e as métricas são inteiros não negativos. Baixe o modelo na barra lateral. Linhas inválidas são rejeitadas, sem descarte silencioso. A amostra contém 8 partidas fictícias: 4 vitórias, 1 empate e 3 derrotas; taxa de vitória de 50% e ACS médio de 222,9. Filtre agentes, mapas e datas para recalcular os indicadores.

## Limitações

O cadastro manual existe somente na sessão: exporte o CSV antes de fechar ou recarregar a página. Seu download contém todas as partidas cadastradas; nas demais fontes, contém as filtradas. O relatório JSON descreve os filtros atuais. O gráfico mostra média diária de ACS. Não há sincronização automática, edição de registros ou banco persistente. Arquivos são carregados em memória; nomes diferenciam maiúsculas e minúsculas e os resultados dependem dos dados informados. Planilhas podem interpretar células iniciadas por `=`, `+`, `-` ou `@` como fórmulas; inspecione arquivos não confiáveis antes de abri-los.

## Estrutura e aprendizado

`app.py` contém a interface; `src/analysis.py` valida e calcula os resultados; `data/` contém amostra fictícia; `tests/` verifica cálculos e validação; `docs/LEARNING_GUIDE.md` explica o funcionamento.

## Melhorias futuras

Armazenamento local persistente, edição de partidas e estatísticas por rodada.

## Licença

Nenhuma licença está atualmente disponível. Entre em contato com o responsável pelo repositório para obter permissão de reutilização do código.

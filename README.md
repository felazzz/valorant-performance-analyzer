# Valorant Performance Analyzer

[Português](README.pt-BR.md)

An independent local Streamlit dashboard for reviewing manually recorded Valorant match performance. It helps a player compare their own matches without APIs, credentials or paid services. It is not affiliated with Riot Games.


![Dashboard](assets/dashboard.jpg)

## Features

Fictional sample data, CSV import, session-only manual entry, filters by dates/map/agent, total K/D and KDA, win rate, average ACS, breakdowns by agent and map, ACS over time, highest/lowest ACS matches, CSV export and JSON report. Ratios use sums over selected matches; zero total deaths makes ratios undefined. Draws are included in the win-rate denominator. Highest/lowest performance is explicitly defined here as ACS, not a complete judgment of player contribution.

## Setup on Windows

Install Python 3.12 or later. In PowerShell inside this folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Run tests with `.\.venv\Scripts\python.exe -m pytest`.

## Input and example

Select the fictional sample or upload a UTF-8 comma-separated CSV with headers `date,map,agent,result,kills,deaths,assists,acs`. Use ISO dates `YYYY-MM-DD`, `win`, `loss` or `draw`, and nonnegative integers for numeric values. The sidebar downloads a sample template. The app rejects invalid input without silently dropping rows. The sample has 8 fictional matches, 4 wins, 1 draw and 3 losses: win rate 50%, mean ACS 222.9. Filter maps or agents to recalculate all indicators.

Manual entries live only in the active session: export CSV before closing/reloading. Its export contains all session matches; other sources export the filtered matches. The JSON report describes current filters and aggregate statistics. ACS over time is a daily average. No automatic synchronization, editing or persistent database is provided. Large files are loaded into memory. Names are case-sensitive, and the metrics depend on the accuracy of user-provided data. CSV opened in spreadsheet software may interpret cells starting with `=`, `+`, `-` or `@` as formulas; inspect untrusted files before opening.

## Structure and learning

`app.py` implements the interface; `src/analysis.py` validates and computes results; `data/` holds fictional sample data; `tests/` checks calculations and validation; `docs/LEARNING_GUIDE.md` explains the code in Portuguese.

## Future improvements

Persistent local storage, editing entries and more detailed round-level statistics.

## License

No license is currently provided. Contact the repository owner for permission to reuse the code.

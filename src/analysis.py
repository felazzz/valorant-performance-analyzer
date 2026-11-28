"""Validation and calculations for player-entered match data."""
import pandas as pd

COLUMNS = ['date', 'map', 'agent', 'result', 'kills', 'deaths', 'assists', 'acs']

def validate(data: pd.DataFrame) -> pd.DataFrame:
    """Validate an entire table and return a normalized copy, never drop rows."""
    missing = [c for c in COLUMNS if c not in data.columns]
    if missing:
        raise ValueError('Colunas obrigatórias ausentes: ' + ', '.join(missing))
    df = data[COLUMNS].copy()
    if df.empty:
        raise ValueError('A tabela não contém partidas.')
    dates = pd.to_datetime(df['date'], format='%Y-%m-%d', errors='coerce')
    if dates.isna().any():
        raise ValueError('Datas devem usar AAAA-MM-DD e ser válidas.')
    df['date'] = dates
    for col in ['map', 'agent', 'result']:
        df[col] = df[col].astype('string').str.strip()
        if df[col].isna().any() or df[col].eq('').any():
            raise ValueError(f'{col}: não pode ficar vazio.')
    df['result'] = df['result'].str.lower()
    if not df['result'].isin(['win','loss','draw']).all():
        raise ValueError('result aceita apenas win, loss ou draw.')
    for col in ['kills','deaths','assists','acs']:
        values = pd.to_numeric(df[col], errors='coerce')
        if values.isna().any() or (~values.map(lambda x: float(x).is_integer())).any() or (values < 0).any():
            raise ValueError(f'{col}: informe números inteiros não negativos.')
        df[col] = values.astype('int64')
    return df

def summary(df: pd.DataFrame) -> dict:
    """Aggregate ratios use total kills, assists and deaths; zero deaths is undefined."""
    if df.empty:
        raise ValueError('Não há partidas no filtro.')
    deaths = int(df.deaths.sum())
    return {'matches':len(df), 'wins':int(df.result.eq('win').sum()),
            'win_rate':float(df.result.eq('win').mean()*100),
            'kd':float(df.kills.sum()/deaths) if deaths else None,
            'kda':float((df.kills.sum()+df.assists.sum())/deaths) if deaths else None,
            'mean_acs':float(df.acs.mean())}

def grouped(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Return sample sizes, win rates and ACS by agent or map."""
    if column not in ['agent','map']:
        raise ValueError('Agrupamento inválido.')
    return df.assign(win=df.result.eq('win')).groupby(column).agg(partidas=('result','size'), vitorias=('win','sum'), taxa_vitoria=('win','mean'), acs_medio=('acs','mean')).assign(taxa_vitoria=lambda x:x.taxa_vitoria*100).round(2).sort_values('partidas',ascending=False)

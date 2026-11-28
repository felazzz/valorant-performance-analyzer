"""Interactive local dashboard; data stays in the current session until exported."""
from pathlib import Path
import json
import pandas as pd
import streamlit as st
from src.analysis import COLUMNS, validate, summary, grouped

st.set_page_config(page_title='Valorant Performance Analyzer', page_icon='🎯', layout='wide')
st.title('🎯 Valorant Performance Analyzer')
st.caption('Acompanhe partidas registradas por você. Uma ferramenta independente, sem conexão com a Riot Games.')
with st.sidebar:
    st.header('Fonte das partidas')
    source = st.radio('Escolha a base', ['Demonstração fictícia', 'Importar CSV', 'Cadastro manual'])
    if source == 'Importar CSV':
        uploaded = st.file_uploader('CSV UTF-8 com cabeçalhos do modelo', type=['csv'])
    st.download_button('Baixar CSV modelo fictício', Path('data/sample_matches.csv').read_bytes(), 'modelo_partidas.csv', 'text/csv')
if source == 'Cadastro manual':
    st.info('Cadastros ficam na sessão atual. Exporte o CSV para salvá-los antes de fechar ou recarregar a página.')
    if 'manual' not in st.session_state:
        st.session_state.manual = []
    with st.form('match', clear_on_submit=True):
        st.subheader('Cadastrar partida')
        c1,c2,c3,c4 = st.columns(4)
        date = c1.date_input('Data')
        map_name = c2.text_input('Mapa')
        agent = c3.text_input('Agente')
        result = c4.selectbox('Resultado', ['win','loss','draw'], format_func=lambda x:{'win':'Vitória','loss':'Derrota','draw':'Empate'}[x])
        a,b,c,d = st.columns(4)
        kills = a.number_input('Abates', min_value=0, step=1)
        deaths = b.number_input('Mortes', min_value=0, step=1)
        assists = c.number_input('Assistências', min_value=0, step=1)
        acs = d.number_input('ACS', min_value=0, step=1)
        submitted = st.form_submit_button('Adicionar partida')
    if submitted:
        row = {'date':str(date),'map':map_name,'agent':agent,'result':result,'kills':kills,'deaths':deaths,'assists':assists,'acs':acs}
        try:
            validate(pd.DataFrame([row]))
            st.session_state.manual.append(row)
            st.success('Partida adicionada à sessão.')
        except ValueError as e: st.error(str(e))
    raw = pd.DataFrame(st.session_state.manual, columns=COLUMNS)
    if raw.empty:
        st.info('Cadastre a primeira partida para visualizar o painel.')
        st.stop()
elif source == 'Importar CSV':
    if not uploaded:
        st.info('Envie um CSV ou baixe o modelo na barra lateral.')
        st.stop()
    try:
        raw = pd.read_csv(uploaded, encoding='utf-8-sig')
    except (UnicodeError, pd.errors.ParserError, pd.errors.EmptyDataError) as e:
        st.error(f'Não foi possível ler o CSV: {e}')
        st.stop()
else:
    st.info('Base simulada: partidas e resultados fictícios, usados apenas para demonstrar o painel.')
    raw = pd.read_csv(Path(__file__).parent / 'data/sample_matches.csv')
try:
    df = validate(raw)
except (ValueError, OverflowError) as e:
    st.error(f'Confira o arquivo: {e}')
    st.stop()
with st.sidebar:
    st.header('Filtros')
    period = st.date_input('Período', value=(df.date.min().date(), df.date.max().date()), min_value=df.date.min().date(), max_value=df.date.max().date())
    maps = st.multiselect('Mapas', sorted(df['map'].unique()), default=sorted(df['map'].unique()))
    agents = st.multiselect('Agentes', sorted(df.agent.unique()), default=sorted(df.agent.unique()))
if len(period) != 2:
    st.info('Selecione as duas datas do período.')
    st.stop()
start, end = period
filtered = df[(df.date.dt.date >= start) & (df.date.dt.date <= end) & df['map'].isin(maps) & df.agent.isin(agents)].sort_values('date')
if filtered.empty:
    st.warning('Nenhuma partida corresponde aos filtros.')
    st.stop()
s = summary(filtered)
st.subheader('Visão geral')
cols=st.columns(5)
cols[0].metric('Partidas', s['matches'])
cols[1].metric('Vitórias', f"{s['win_rate']:.1f}%")
cols[2].metric('K/D', f"{s['kd']:.2f}" if s['kd'] is not None else '—')
cols[3].metric('KDA', f"{s['kda']:.2f}" if s['kda'] is not None else '—')
cols[4].metric('ACS médio', f"{s['mean_acs']:.1f}")
st.caption('K/D = abates ÷ mortes; KDA = (abates + assistências) ÷ mortes. Com zero mortes, a razão é indefinida. Empates contam no total de partidas.')
a,b=st.columns(2)
with a:
    st.subheader('Por agente')
    st.dataframe(grouped(filtered,'agent'), width='stretch')
with b:
    st.subheader('Por mapa')
    st.dataframe(grouped(filtered,'map'), width='stretch')
st.subheader('Evolução do ACS')
st.caption('Cada ponto representa a média das partidas naquela data.')
st.line_chart(filtered.groupby('date')['acs'].mean(), color='#ff4655')
st.subheader('Destaques por ACS')
max_acs, min_acs = filtered.acs.max(), filtered.acs.min()
st.write(f'Maior ACS: {max_acs} · Menor ACS: {min_acs}. Empates são exibidos abaixo.')
st.dataframe(filtered[(filtered.acs == max_acs) | (filtered.acs == min_acs)], hide_index=True, width='stretch')
st.subheader('Partidas filtradas')
st.dataframe(filtered, hide_index=True, width='stretch')
report={'periodo':{'inicio':str(start),'fim':str(end)}, 'mapas':maps, 'agentes':agents, 'resumo':s, 'criterio_destaques':'ACS', 'maior_acs':int(max_acs), 'menor_acs':int(min_acs)}
st.download_button('Baixar relatório JSON', json.dumps(report,ensure_ascii=False,indent=2).encode(), 'relatorio.json','application/json')
export = df.copy() if source == 'Cadastro manual' else filtered.copy()
export['date'] = export.date.dt.strftime('%Y-%m-%d')
st.download_button('Baixar partidas em CSV', export.to_csv(index=False).encode('utf-8-sig'), 'partidas.csv','text/csv')
st.caption('No cadastro manual, o CSV contém todas as partidas da sessão; nas outras fontes, contém as partidas filtradas.')

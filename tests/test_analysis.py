import pandas as pd
import pytest
from src.analysis import validate, summary, grouped

def sample():
    return pd.DataFrame([{'date':'2026-01-01','map':'Ascent','agent':'Jett','result':'win','kills':20,'deaths':10,'assists':5,'acs':250}, {'date':'2026-01-02','map':'Ascent','agent':'Sage','result':'draw','kills':10,'deaths':5,'assists':10,'acs':150}])

def test_aggregate_metrics_and_draw():
    s = summary(validate(sample()))
    assert s['kd'] == 2 and s['kda'] == 3
    assert s['win_rate'] == 50 and s['mean_acs'] == 200

def test_zero_deaths_is_undefined():
    df=sample(); df['deaths']=0
    assert summary(validate(df))['kd'] is None

def test_grouping():
    result=grouped(validate(sample()),'map')
    assert result.loc['Ascent','partidas']==2
    assert result.loc['Ascent','taxa_vitoria']==50

@pytest.mark.parametrize('column,value', [('date','not-date'), ('result','maybe'), ('kills',-1), ('acs',1.5), ('map',' ')])
def test_invalid_rows_are_rejected(column,value):
    df=sample(); df[column]=value
    with pytest.raises(ValueError): validate(df)

def test_missing_columns_and_empty():
    with pytest.raises(ValueError): validate(pd.DataFrame({'date':['2026-01-01']}))
    with pytest.raises(ValueError): summary(pd.DataFrame())

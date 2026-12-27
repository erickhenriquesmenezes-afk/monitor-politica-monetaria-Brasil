import pandas as pd
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# Correção de caracteres especiais
senha = quote_plus("sua_senha_aqui")

# Ajustes da senha e do nome do BD no SQL
engine= create_engine(f"postgresql+psycopg2://postgres:{senha}@localhost:5432/postgres")

# Remove a views vazias que podem travar o banco
with engine.begin() as conn:
    conn.execute(text("DROP VIEW IF EXISTS vw_politica_financeira CASCADE;"))

# Lê os dados brutos que já estão no PostgreSQL
df_selic = pd.read_sql("SELECT * FROM stg_selic",engine)
df_ipca = pd.read_sql("SELECT * FROM stg_ipca",engine)

# Limpa datas e valores (sem filtro rígido)
df_selic['mes_referencia']=pd.to_datetime(df_selic['data_texto'], dayfirst=True, errors='coerce').dt.to_period('M').dt.to_timestamp()
df_selic['selic_meta_aa']=pd.to_numeric(df_selic['valor_texto'].astype(str).str.replace(',','.'),errors='coerce')
selic_mensal = df_selic.dropna(subset=['mes_referencia']).groupby('mes_referencia', as_index=False)['selic_meta_aa'].mean().round(2)

df_ipca['mes_referencia'] = pd.to_datetime(df_ipca['data_texto'], dayfirst=True, errors='coerce').dt.to_period('M').dt.to_timestamp()
df_ipca['ipca_mensal_pct'] = pd.to_numeric(df_ipca['valor_texto'].astype(str).str.replace(',','.'),errors='coerce')
ipca_mensal = df_ipca.dropna(subset=['mes_referencia'])[['mes_referencia','ipca_mensal_pct']]

# Criando a Tabela Final
df_final = pd.merge(selic_mensal, ipca_mensal, on='mes_referencia', how='left').sort_values('mes_referencia')
df_final.to_sql('tb_politica_financeira', engine, if_exists='replace', index=False)

print(f"Total de meses carregados: {len(df_final)}")
print(df_final.tail())
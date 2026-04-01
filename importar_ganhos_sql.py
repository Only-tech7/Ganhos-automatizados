import win32com.client
import pandas as pd
from sqlalchemy import create_engine

arquivo = r"C:\Users\Só Multas\OneDrive\Área de Trabalho\Nova pasta\OneDrive\Documentos\automaçãosql\GANHOS AGENDOR.xlsx"

print("📖 Lendo planilha pelo Excel...")

excel = win32com.client.Dispatch("Excel.Application")
excel.Visible = False

wb = excel.Workbooks.Open(arquivo)
ws = wb.Worksheets(1)

# pega o número de linhas e colunas usadas
ultima_linha = ws.Cells(ws.Rows.Count, 1).End(-4162).Row
ultima_coluna = ws.Cells(1, ws.Columns.Count).End(-4159).Column

dados = ws.Range(ws.Cells(1,1), ws.Cells(ultima_linha, ultima_coluna)).Value

wb.Close(False)
excel.Quit()

df = pd.DataFrame(list(dados))

# primeira linha vira cabeçalho
df.columns = df.iloc[0]
df = df[1:]

print("Linhas encontradas:", len(df))

server = "localhost"
database = "Automacao_excel"

engine = create_engine(
    f"mssql+pyodbc://@{server}/{database}?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

df.to_sql("ganhos_agendor", engine, if_exists="replace", index=False)

print("✅ Dados atualizados no SQL com sucesso!")
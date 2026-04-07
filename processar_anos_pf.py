import pandas as pd
import unicodedata
import re
import os

def limpar_texto(texto):
    texto = str(texto).strip().lower()
    texto = unicodedata.normalize('NFKD', texto)
    texto = texto.encode('ascii', 'ignore').decode('utf-8')
    texto = re.sub(r'[^a-z0-9\s]', '', texto)
    texto = texto.replace(" ", "_")
    texto = re.sub(r'_+', '_', texto)
    return texto

anos = ["2024", "2025", "2026"]

os.makedirs("dados_tratados", exist_ok=True)

for ano in anos:
    caminho = f"dados_crime/{ano}.xlsx"

    df = pd.read_excel(caminho, sheet_name=ano, header=None)

    linha_header = None
    for i, linha in df.iterrows():
        if linha.astype(str).str.contains("Municípios", case=False, na=False).any():
            linha_header = i
            break

    if linha_header is None:
        print(f"Header não encontrado em {ano}")
        continue

    df.columns = df.iloc[linha_header]
    df = df[(linha_header + 1):]

    df.columns = [limpar_texto(col) for col in df.columns]

    df = df[df["municipios"] != "municipios"]

    df_pf = df[df["municipios"].str.contains("passo fundo", case=False, na=False)]

    df_pf = df_pf.dropna().drop_duplicates()

    df_pf.to_csv(f"dados_tratados/passo_fundo_{ano}.csv", index=False)

    print(f"{ano} processado com sucesso")
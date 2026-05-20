import pandas as pd

# -----------------------------
# ETAPA 1 — EXTRAÇÃO
# -----------------------------
def extrair_dados(caminho_csv):
    try:
        df = pd.read_csv(caminho_csv)
        print("Extração concluída com sucesso.")
        return df
    except Exception as e:
        print("Erro ao extrair dados:", e)


# -----------------------------
# ETAPA 2 — TRANSFORMAÇÃO
# -----------------------------
def gerar_mensagem(nome, conta, cartao):
    return (
        f"Olá {nome}, tudo bem? "
        f"Identificamos que sua conta {conta} e seu cartão {cartao} estão ativos. "
        f"Obrigado por fazer parte do Santander!"
    )

def transformar_dados(df):
    df["mensagem"] = df.apply(
        lambda row: gerar_mensagem(row["nome"], row["conta"], row["cartao"]),
        axis=1
    )
    print("Transformação concluída com sucesso.")
    return df


# -----------------------------
# ETAPA 3 — CARREGAMENTO
# -----------------------------
def carregar_dados(df, caminho_saida):
    try:
        df.to_csv(caminho_saida, index=False)
        print("Carregamento concluído. Arquivo gerado:", caminho_saida)
    except Exception as e:
        print("Erro ao carregar dados:", e)


# -----------------------------
# FLUXO PRINCIPAL (ETL)
# -----------------------------
def executar_etl():
    print("Iniciando processo ETL...")

    df_extraido = extrair_dados("clientes.csv")
    df_transformado = transformar_dados(df_extraido)
    carregar_dados(df_transformado, "mensagens_geradas.csv")

    print("Processo ETL finalizado com sucesso!")


# Executa o ETL
if __name__ == "__main__":
    executar_etl()
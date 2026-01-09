import pandas as pd
import numpy as np
import unicodedata
import re
import matplotlib.pyplot as plt
import os


# ---------------------------------------------------------
# 1. Normalizar nomes de colunas
# ---------------------------------------------------------
def normalize_columns(df):
    def norm(x):
        x = x.strip()
        x = unicodedata.normalize("NFKD", x)
        x = "".join([c for c in x if not unicodedata.combining(c)])
        x = x.replace(" ", "_")
        x = x.replace("-", "_")
        return x.lower()

    df.columns = [norm(c) for c in df.columns]
    return df


# ---------------------------------------------------------
# 2. Garantir colunas esperadas
# ---------------------------------------------------------
def ensure_required_columns(df):
    expected = ["Curso", "Disciplina", "Oferta", "Monitoria", "MFA", "Taxa de Aprovação"]
    missing = [c for c in expected if c not in df.columns]

    if missing:
        raise ValueError(
            f"ERRO: As colunas a seguir não foram encontradas: {missing}\n"
            f"Colunas encontradas no arquivo: {list(df.columns)}"
        )

    return df


# ---------------------------------------------------------
# 3. Ler a planilha com segurança
# ---------------------------------------------------------
def load_excel(file):
    """
    Lê um arquivo Excel. Funciona tanto para caminho local (string)
    quanto para arquivo enviado pelo Streamlit (UploadedFile).
    """
    import pandas as pd
    import io

    # Caso seja UploadedFile (upload do Streamlit)
    if hasattr(file, "read"):
        return pd.read_excel(io.BytesIO(file.read()))

    # Caso seja string (caminho local)
    elif isinstance(file, str):
        return pd.read_excel(file)

    else:
        raise ValueError("Tipo de arquivo inválido para load_excel().")



# ---------------------------------------------------------
# 4. Nome seguro para abas no Excel
# ---------------------------------------------------------
def safe_name(name, maxlen=31):
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = re.sub(r"[^A-Za-z0-9 _-]+", "", name)
    return name[:maxlen]


# ---------------------------------------------------------
# 5. Criar diretório caso não exista
# ---------------------------------------------------------
def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)


# ---------------------------------------------------------
# 6. Gerar boxplot (sem corte)
# ---------------------------------------------------------
def generate_boxplot(df, coluna, titulo, path_out):
    plt.figure(figsize=(10, 6))
    df.boxplot(column=coluna, by="Monitoria")
    plt.title(titulo)
    plt.suptitle("")
    plt.xlabel("Monitoria")
    plt.ylabel(coluna)
    plt.tight_layout()
    plt.savefig(path_out, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------
# 7. Gerar gráfico de pizza
# ---------------------------------------------------------
def generate_pie(labels, values, titulo, path_out):
    plt.figure(figsize=(8, 6))
    plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    plt.title(titulo)
    plt.tight_layout()
    plt.savefig(path_out, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------
# 8. Salvar vários dataframes em um único Excel
# ---------------------------------------------------------
def save_dfs_to_excel(dict_dfs, out_path):
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        for name, df in dict_dfs.items():
            df.to_excel(writer, safe_name(name), index=False)

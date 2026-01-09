import streamlit as st
import pandas as pd
from helpers import load_excel, ensure_dir, generate_boxplot
from stats import permutation_test, interpretar_resultado
from comparativos import gerar_comparativos
from pdf_generator import create_pdf_report
import os

st.set_page_config(page_title="Análise de Monitorias", layout="wide")

st.sidebar.title("Menu")
pagina = st.sidebar.radio(
    "Selecione a página:",
    ["Upload dos Dados", "Análises por Disciplina", "Comparativos por Curso", "Gerar Relatório PDF"]
)

if "df_global" not in st.session_state:
    st.session_state.df_global = None


# ---------------------------------------------------------
# Página 1 — Upload
# ---------------------------------------------------------
if pagina == "Upload dos Dados":
    st.header("Upload da planilha de dados")

    uploaded = st.file_uploader("Envie o arquivo Excel", type=["xlsx"])

    if uploaded is not None:
        df = load_excel(uploaded)
        st.session_state.df_global = df
        st.success("Arquivo carregado com sucesso!")



# ---------------------------------------------------------
# Página 2 — Análises por Disciplina
# ---------------------------------------------------------
elif pagina == "Análises por Disciplina":
    if st.session_state.df_global is None:
        st.warning("Faça upload dos dados primeiro.")
    else:
        df = st.session_state.df_global

        cursos = sorted(df["Curso"].unique())
        curso = st.selectbox("Selecione um curso:", cursos)

        df_curso = df[df["Curso"] == curso]
        disciplinas = sorted(df_curso["Disciplina"].unique())

        disciplina = st.selectbox("Selecione uma disciplina:", disciplinas)

        df_disc = df_curso[df_curso["Disciplina"] == disciplina]

        st.subheader(f"Disciplina: {disciplina}")

        group_com = df_disc[df_disc["Monitoria"] == "Com"]
        group_sem = df_disc[df_disc["Monitoria"] == "Sem"]

        # Permutation Test — MFA
        r_mfa = permutation_test(
            group_sem["MFA"].tolist(),
            group_com["MFA"].tolist()
        )

        st.write("### Resultado para MFA")
        st.write(interpretar_resultado(r_mfa))

        # Gerar boxplot
        ensure_dir("imgs")
        box_mfa_path = f"imgs/box_mfa_{curso}_{disciplina}.png"
        generate_boxplot(df_disc, "MFA",
                         f"MFA — {disciplina}",
                         box_mfa_path)
        st.image(box_mfa_path)

        # Permutation Test — Taxa Aprov.
        r_tx = permutation_test(
            group_sem["Taxa de Aprovação"].tolist(),
            group_com["Taxa de Aprovação"].tolist()
        )

        st.write("### Resultado para Taxa de Aprovação")
        st.write(interpretar_resultado(r_tx))

        box_tx_path = f"imgs/box_tx_{curso}_{disciplina}.png"
        generate_boxplot(df_disc, "Taxa de Aprovação",
                         f"Taxa de Aprovação — {disciplina}",
                         box_tx_path)
        st.image(box_tx_path)


# ---------------------------------------------------------
# Página 3 — Comparativos
# ---------------------------------------------------------
elif pagina == "Comparativos por Curso":
    if st.session_state.df_global is None:
        st.warning("Faça upload dos dados primeiro.")
    else:
        gerar_comparativos(st.session_state.df_global)


# ---------------------------------------------------------
# Página 4 — Gerar PDF
# ---------------------------------------------------------
elif pagina == "Gerar Relatório PDF":
    if st.session_state.df_global is None:
        st.warning("Faça upload dos dados primeiro.")
    else:
        st.header("Gerar relatório PDF")

        if st.button("Gerar PDF"):
            df = st.session_state.df_global

            resultados = {}

            ensure_dir("imgs")

            for (curso, disc), grp in df.groupby(["Curso", "Disciplina"]):

                grp_com = grp[grp["Monitoria"] == "Com"]
                grp_sem = grp[grp["Monitoria"] == "Sem"]

                r = permutation_test(
                    grp_sem["MFA"].tolist(),
                    grp_com["MFA"].tolist()
                )
                interpret = interpretar_resultado(r)

                # gerar figuras
                box_mfa = f"imgs/{curso}_{disc}_mfa.png"
                generate_boxplot(grp, "MFA", disc, box_mfa)

                box_tx = f"imgs/{curso}_{disc}_tx.png"
                generate_boxplot(grp, "Taxa de Aprovação", disc, box_tx)

                resultados[f"{curso} — {disc}"] = {
                    "interpretacao": interpret,
                    "boxplot_mfa": box_mfa,
                    "boxplot_tx": box_tx
                }

            output_pdf = "relatorio_monitoria.pdf"
            create_pdf_report(resultados, output_pdf)

            st.success("PDF gerado com sucesso!")
            with open(output_pdf, "rb") as f:
                st.download_button("Baixar Relatório", f, file_name=output_pdf)
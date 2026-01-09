import streamlit as st
import pandas as pd
from helpers import generate_pie


def gerar_comparativos(df):
    st.header("Comparativos por Curso")

    cursos = sorted(df["Curso"].unique())

    curso = st.selectbox("Selecione um curso:", cursos)

    df_curso = df[df["Curso"] == curso]

    st.subheader(f"Disciplinas do curso: {curso}")

    # ---------------------------------------------------------
    # Comparação MFA
    # ---------------------------------------------------------
    df_media = df_curso.groupby(["Disciplina", "Monitoria"])["MFA"].mean().unstack()

    maior_com = df_media[df_media["Com"] > df_media["Sem"]].index.tolist()
    maior_sem = df_media[df_media["Sem"] > df_media["Com"]].index.tolist()

    st.write("### Disciplinas com maior MFA COM monitoria")
    st.write(maior_com)

    st.write("### Disciplinas com maior MFA SEM monitoria")
    st.write(maior_sem)

    # Pizza MFA
    generate_pie(
        ["Maior COM", "Maior SEM"],
        [len(maior_com), len(maior_sem)],
        "Percentual de Disciplinas com Maior MFA",
        "pizza_mfa.png"
    )
    st.image("pizza_mfa.png")

    # ---------------------------------------------------------
    # Comparação Taxa de Aprovação
    # ---------------------------------------------------------
    df_tx = df_curso.groupby(["Disciplina", "Monitoria"])["Taxa de Aprovação"].mean().unstack()

    mtx_com = df_tx[df_tx["Com"] > df_tx["Sem"]].index.tolist()
    mtx_sem = df_tx[df_tx["Sem"] > df_tx["Com"]].index.tolist()

    st.write("### Disciplinas com maior Taxa de Aprovação COM monitoria")
    st.write(mtx_com)

    st.write("### Disciplinas com maior Taxa de Aprovação SEM monitoria")
    st.write(mtx_sem)

    # Pizza
    generate_pie(
        ["Maior COM", "Maior SEM"],
        [len(mtx_com), len(mtx_sem)],
        "Percentual de Disciplinas com Maior Taxa de Aprovação",
        "pizza_tx.png"
    )
    st.image("pizza_tx.png")

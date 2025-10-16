import streamlit as st
from utils_melb import load_raw, imputation_plan, impute_df, missing_table, PALETTE

st.title("3. Imputación de los datos")

df = load_raw("data/melb_data.csv")

st.subheader("3.1 Porcentaje de valores faltantes y plan de imputación")
plan = imputation_plan(df)
st.dataframe(plan)

st.subheader("3.2 Aplicación de imputación")
st.markdown("Se aplican las reglas: 0–5% simple; 5–30% por grupos (Suburb/Regionname); >30% conservar si es clave e imputar por grupos.")
df_imp = impute_df(df)
st.success("Imputación finalizada.")

st.subheader("3.3 Validación inmediata")
st.markdown("Verificación de reducción de nulos post–imputación.")
st.dataframe(missing_table(df_imp).rename(columns={"pct_missing":"pct_missing_post"}))

# Guardado opcional para usar en páginas siguientes
st.session_state["df_imp"] = df_imp

# Streamlit app to simulate coin toss
import random
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Lanzar moneda", page_icon="🪙")

st.title("Simulador de lanzar moneda 🪙")
st.write("Una app simple para simular lanzamientos de una moneda y ver resultados.")

n = st.slider("Número de lanzamientos", min_value=1, max_value=1000, value=10)
if st.button("Lanzar"):
    results = [random.choice(["Cara", "Cruz"]) for _ in range(n)]
    df = pd.DataFrame({"Resultado": results})
    counts = df['Resultado'].value_counts().reindex(["Cara","Cruz"]).fillna(0).astype(int)

    st.subheader("Resultados")
    st.write(df)

    st.subheader("Resumen")
    st.write(f"Total: {n}")
    st.write(f"Cara: {counts.loc['Cara']}\nCruz: {counts.loc['Cruz']}")

    st.bar_chart(counts)

# Also allow a single flip
st.markdown("---")
if st.button("Lanzar una vez"):
    r = random.choice(["Cara", "Cruz"])
    st.write(f"Ha salido: **{r}**")

# Footer
st.caption("Hecho con Streamlit. Dependencias: pandas, scipy, streamlit")

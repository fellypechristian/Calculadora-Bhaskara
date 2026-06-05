import math
from fractions import Fraction
import streamlit as st


def ler_numero(texto):
    texto = texto.strip().replace(",", ".")

    if texto == "":
        raise ValueError("Campo vazio")

    # Aceita frações como 1/3, 2/5, -4/7 e também decimais.
    return float(Fraction(texto))


def calcular_bhaskara(a, b, c):
    if a == 0:
        return "Isso não é uma equação do 2º grau.", None

    delta = (b ** 2) - (4 * a * c)

    if delta < 0:
        return "A equação não possui raízes reais.", delta

    elif delta == 0:
        x = -b / (2 * a)
        return "A equação possui uma raiz real:\nx = " + str(x), delta

    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)

        texto = "A equação possui duas raízes reais:\nx1 = " + str(x1) + "\nx2 = " + str(x2)
        return texto, delta


st.set_page_config(
    page_title="Calculadora de Bhaskara",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Calculadora de Bhaskara")
st.write("Digite os valores de **a**, **b** e **c**. Pode usar frações como `1/3`.")

with st.form("formulario_bhaskara"):
    a_texto = st.text_input("Valor de a", placeholder="Ex: 1 ou 1/3")
    b_texto = st.text_input("Valor de b", placeholder="Ex: -5")
    c_texto = st.text_input("Valor de c", placeholder="Ex: 6")

    calcular = st.form_submit_button("Calcular")

if calcular:
    try:
        a = ler_numero(a_texto)
        b = ler_numero(b_texto)
        c = ler_numero(c_texto)

        resultado, delta = calcular_bhaskara(a, b, c)

        if delta is not None:
            st.info("Valor de Δ: " + str(delta))

        if "não possui" in resultado or "não é" in resultado:
            st.warning(resultado)
        else:
            st.success(resultado)

    except:
        st.error("Digite valores válidos. Exemplos: 2, -5, 1/3, 0.5")

st.divider()

st.caption("Projeto educacional extensionista em Python 3.")

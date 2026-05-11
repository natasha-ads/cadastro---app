import streamlit as st
import re
import json
import os

st.set_page_config(page_title="Sistema de Cadastro", layout="centered")

# 🎨 FUNDO PROFISSIONAL (clean tech)
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
    background-image:
        linear-gradient(rgba(0,0,0,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,0,0,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
}

/* Caixa de inputs estilo sistema */
div[data-testid="stTextInput"] input {
    background-color: white;
    border-radius: 8px;
    border: 1px solid #d1d5db;
    padding: 10px;
}

/* Botão mais bonito */
.stButton > button {
    background-color: #4f46e5;
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    border: none;
}

.stButton > button:hover {
    background-color: #4338ca;
}
</style>
""", unsafe_allow_html=True)

# 📦 banco local
ARQUIVO = "cadastros.json"

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# 🔎 validações
def nome_ok(x): return re.match(r'^[A-Za-zÀ-ÿ\s]+$', x)
def data_ok(x): return re.match(r'^\d{2}/\d{2}/\d{4}$', x)
def email_ok(x): return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', x)
def tel_ok(x): return re.match(r'^\(?\d{2}\)?\s?\d{4,5}-\d{4}$', x)
def end_ok(x): return re.match(r'^[A-Za-zÀ-ÿ0-9\s,.-]+$', x)
def cep_ok(x): return re.match(r'^\d{5}-?\d{3}$', x)


st.title("🧾 Sistema de Cadastro")

st.subheader("📋 Preencha os dados")

# 🧾 formulário
nome = st.text_input("Nome completo")
nascimento = st.text_input("Data de nascimento (dd/mm/aaaa)")
email = st.text_input("E-mail")
telefone = st.text_input("Telefone")
endereco = st.text_input("Endereço")
cep = st.text_input("CEP")


# ▶️ salvar
if st.button("Salvar cadastro"):

    erros = []

    if not nome_ok(nome): erros.append("Nome inválido")
    if not data_ok(nascimento): erros.append("Data inválida")
    if not email_ok(email): erros.append("E-mail inválido")
    if not tel_ok(telefone): erros.append("Telefone inválido")
    if not end_ok(endereco): erros.append("Endereço inválido")
    if not cep_ok(cep): erros.append("CEP inválido")

    if len(erros) == 0:

        dados = carregar()

        novo = {
            "nome": nome,
            "nascimento": nascimento,
            "email": email,
            "telefone": telefone,
            "endereco": endereco,
            "cep": cep
        }

        dados.append(novo)
        salvar(dados)

        st.success("✅ Cadastro salvo com sucesso!")

    else:
        st.error("❌ Corrija os erros:")
        for e in erros:
            st.write(f"- {e}")


# 📊 registros salvos
st.divider()
st.subheader("📊 Cadastros salvos")

dados = carregar()

if len(dados) == 0:
    st.info("Nenhum cadastro ainda.")
else:
    for i, d in enumerate(dados, 1):
        st.markdown(f"### 👤 Pessoa {i}")
        st.write(d)
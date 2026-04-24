# -*- coding: utf-8 -*-
import streamlit as st
import gspread
from oauth2client.service_account import ServiceAccountCredentials

st.set_page_config(
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
    /* Ajusta a largura total da página */
    .main { background-color: #f8f9fa; }
    
    /* Estilo dos campos de entrada */
    div[data-testid="stTextInput"], div[data-testid="stDateInput"], div[data-testid="stTimeInput"] {
        background-color: white;
        border-radius: 8px;
    }
    
    /* Títulos das seções com estilo de 'Formulário' */
    h3 {
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 5px;
        margin-top: 20px !important;
    }
    
    /* Botão de destaque */
    div.stButton > button:first-child {
        background-color: #3498db;
        color: white;
        width: 100%;
        font-weight: bold;
        border: none;
        padding: 10px;
    }
    
    /* Estilização dos containers */
    [data-testid="stVerticalBlock"] {
        gap: 1rem;
    }
   
    html, body, [class*="css"]  {
        background-color: #ffffff !important;
        color: #000000 !important;
    }

    /* Containers */
    [data-testid="stVerticalBlock"] > div {
        background-color: #ffffff;
    }

    /* Inputs */
    div[data-testid="stTextInput"], 
    div[data-testid="stDateInput"], 
    div[data-testid="stTimeInput"] {
        background-color: white;
        border-radius: 8px;
        border: 1px solid #dcdcdc;
    }
    </style>
""", unsafe_allow_html=True)

st.set_page_config(layout="wide")

# 🔁 FUNÇÃO PRINCIPAL
def bloco(i):
    # Container principal com borda (Card)
    with st.container(border=True):
        st.subheader(" Informações da Inspeção")
        c1, c2, c3, c4, c5 = st.columns(5)
        data = c1.date_input("Data", key=f"data_{i}")
        inicio = c2.time_input("Início", key=f"inicio_{i}")
        fim = c3.time_input("Fim", key=f"fim_{i}")
        inspetor = c4.text_input("Inspetor", key=f"inspetor_{i}")
        lote = c5.text_input("Lote", key=f"lote_{i}")

        st.divider()
        
        st.subheader(" Dados do Processo")
        col1, col2, col3 = st.columns(3)
        cor_tinta = col1.text_input("Cor da tinta", key=f"cor_{i}")
        temp_secagem = col2.text_input("Temp. Secagem", key=f"sec_{i}")
        temp_cura = col3.text_input("Temp. Cura", key=f"cura_{i}")

        col4, col5, col6 = st.columns(3)
        velocidade = col4.text_input("Velocidade", key=f"vel_{i}")
        item = col5.text_input("Item", key=f"item_{i}")
        pedido = col6.text_input("Pedido", key=f"pedido_{i}")

        st.divider()

    # 📦 COMPLEMENTAR
    with st.container(border=True):
        st.subheader(" Informações Complementares")
        
        col1, col2 = st.columns(2)
        fornecedor = col1.text_input("Fornecedor", key=f"forn_{i}")
        op = col2.text_input("O.P", key=f"op_{i}")


        # 🔥 COLOCA OS TOGGLES AQUI
        c1, c2, c3 = st.columns(3)

        retoque_bool = c1.toggle("Retoque líquido", key=f"ret_{i}")
        mistura_bool = c2.toggle("Mistura de itens", key=f"mist_{i}")
        retrabalho_bool = c3.toggle("Retrabalho", key=f"retr_{i}")

        # conversão
        retoque = "Com" if retoque_bool else "Sem"
        mistura = "Com" if mistura_bool else "Sem"
        retrabalho = "Com" if retrabalho_bool else "Sem"

        descricao = st.text_area("Descrição de ocorrências", placeholder="Detalhe qualquer anomalia encontrada...")

    with st.container(border=True):
        st.markdown("### Verificação de Camadas")

        camadas = {}

        for posicao in ["Esquerda", "Centro", "Direita"]:
            col1, col2 = st.columns([1,3])

            col1.markdown(f"**{posicao}**")

            escolha = col2.radio(
                "",
                ["Topo", "Meio", "Baixo"],
                horizontal=True,
                key=f"camada_{posicao}_{i}"
            )

            camadas[posicao] = f"{posicao} - {escolha}"

        

       

     
   

    # 🔍 INSPEÇÃO DE QUALIDADE
    with st.container(border=True):
        st.subheader(" Checklist de Inspeção")
        
        # Radio buttons alinhados
        mek = st.radio("Teste de cura (MEK):", ["OK", "NAO OK"], horizontal=True, key=f"mek_{i}")
        aderencia = st.radio("Teste de aderência (grade):", ["OK", "NAO OK"], horizontal=True, key=f"ader_{i}")
        visual = st.radio("Teste visual da barra:", ["OK", "NAO OK"], horizontal=True, key=f"vis_{i}")

    # 📦 RETORNO
    return {
        "data": str(data),
        "inicio": str(inicio),
        "fim": str(fim),
        "inspetor": inspetor,
        "lote": lote,
        "cor_tinta": cor_tinta,
        "temp_secagem": temp_secagem,
        "temp_cura": temp_cura,
        "velocidade": velocidade,
        "item": item,
        "pedido": pedido,
        "fornecedor": fornecedor,
        "op": op,
        "descricao": descricao,
        "retoque": retoque,
        "mistura": mistura,
        "retrabalho": retrabalho,
        "mek": mek,
        "aderencia": aderencia,
        "visual": visual,
        "camadas": camadas,
        "Esquerda": "Meio",
        "Centro": "Topo",
        "Direita": "Baixo"
    }

# 📌 CABEÇALHO
col1, col2, col3 = st.columns([1,2,2])

with col1:
    st.image("Marca-Aguia-Nova.png.webp", width=200)

with col2:
    st.markdown("<h3 style='text-align:center;'>Acompanhamento da Linha de Pintura 3.0</h3>", unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align:center; font-size:14px;">
    Atualização: 29/09/2025<br>
    Revisão: 2<br>
    FI - Pintura<br>
    Autor(a): Evelyn Ruth Silva<br>
    Aprovado por: Melina Favaro<br>
    Setor: Qualidade Industrial<br>
    Programa criado por: Larissa Karl Programadora web.<br>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='background:#6e6e6e;color:white;text-align:center;padding:6px;font-weight:bold;'>INSPEÇÃO DIÁRIA OU HOMOLOGAÇÃO - QUALIDADE INDUSTRIAL</div>", unsafe_allow_html=True)

# 📄 FORMULÁRIO
dados = [bloco(0)]

# 📤 GOOGLE SHEETS
def enviar(dados):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_name("credenciais.json", scope)
    client = gspread.authorize(creds)
    planilha = client.open("Inspecao Industrial").sheet1

    for d in dados:
        planilha.append_row([
            d["data"],
            d["inicio"],
            d["fim"],
            d["inspetor"],
            d["lote"],
            d["cor_tinta"],
            d["temp_secagem"],
            d["temp_cura"],
            d["velocidade"],
            d["item"],
            d["pedido"],
            d["fornecedor"],
            d["op"],
            d["descricao"],
            d["retoque"],
            d["mistura"],
            d["retrabalho"],
            d["mek"],
            d["aderencia"],
            d["visual"],
            d["camadas"]["Esquerda"],
            d["camadas"]["Centro"],
            d["camadas"]["Direita"],
            
        ])

# 🚀 BOTÃO
if st.button("Enviar para Google Sheets"):
    try:
        if not dados[0]["lote"]:
            st.warning("Preencha o lote antes de enviar.")
        else:
            enviar(dados)
            st.success("Enviado com sucesso!")
    except Exception as e:
        st.error(f"Erro ao enviar: {e}")
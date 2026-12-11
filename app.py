from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
TOOLS = [
    ("Contabilidade e património", "pages/validador_snc_ap.py", "🛡️", "Validador SNC-AP", "Validação de ficheiros SNC-AP"),
    ("Contabilidade e património", "pages/Balancete_BA.py", "📊", "Validação do balancete BA", "Conferência de balancetes"),
    ("Contabilidade e património", "pages/Retificar_DTAS.py", "🧩", "Retificação de XML DTAS", "Retificação de ficheiros DTAS"),
    ("Contabilidade e património", "pages/Confere_ATIVOS.py", "🏷️", "Reconciliação contabilística de ativos", "Conferência patrimonial"),
    ("Contabilidade e património", "pages/Converte_CM.py", "📄", "Conversão INFOCB para CM", "Conversão de ficheiros INFOCB"),
    ("Contabilidade e património", "pages/conversor_centros_custo.py", "🧭", "Centros de Custo", "Harmonização de centros de custo"),
    ("Fornecedores e tesouraria", "pages/Certidoes_SS_AT.py", "📋", "Certidões SS e AT", "Em desenvolvimento: Segurança Social e Autoridade Tributária"),
    ("Fornecedores e tesouraria", "pages/Faturas_para_P2.py", "🧾", "Faturas PDF para importação P2", "Preparação de faturas para SICC"),
    ("Farmácia e notas de crédito", "pages/Criar_NC_CSV.py", "📝", "Notas de crédito para importação CSV", "Conversão de notas de crédito"),
    ("Farmácia e notas de crédito", "pages/NC_PDF_Manager-Farmacia.py", "💊", "Notas de crédito de farmácia — PDF", "Tratamento de notas de crédito"),
    ("Farmácia e notas de crédito", "pages/PAYBACK_APIFARMA_NC.py", "💳", "PAYBACK / APIFARMA — conversão", "Tratamento contabilístico de payback"),
    ("Faturação e receita", "pages/converte_FD_migrantes.py", "🌍", "Faturação de migrantes — retificação", "Conversão de ficheiros de faturação"),
    ("Recursos humanos e fiscalidade", "pages/converte_ficheiro_vencimentos_app.py", "👥", "Conversão de ficheiros de vencimentos", "Preparação de mapas de vencimentos"),
    ("Recursos humanos e fiscalidade", "pages/retifica_DMR.py", "🧮", "Retificação da DMR", "Retificação de ficheiros DMR"),
    ("Faturação e receita", "pages/criadorRA.py", "💶", "Receita Alheia", "Criação de ficheiros de receita alheia"),
    ("Tratamento de ficheiros", "pages/Juntar_Excel.py", "📚", "Consolidação de ficheiros Excel", "Consolidação de ficheiros Excel"),
    ("Faturação e receita", "pages/mapeamentos_CCM.py", "🏥", "CCM — conversão e mapeamentos", "Consulta de mapeamentos"),
]

st.set_page_config(page_title="Processos Internos | ULSLA", page_icon="🏥", layout="wide")
st.markdown("""<style>
.block-container {padding-bottom:3rem}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius:14px!important}
[data-testid="stSidebar"] {border-right:1px solid #dce4ed}
.block-container {max-width:1450px;padding-top:1.4rem}
[data-testid="stSidebar"] {border-right:1px solid #dce4ed}
</style>""", unsafe_allow_html=True)

def home():
    logo = ROOT / "logotipo ULSLA.png"
    if logo.exists():
        st.image(str(logo), width=250)
    st.title("Portal de Gestão Financeira e Patrimonial")
    st.caption("ULSLA · Gestão Financeira e Patrimonial · Versão online")
    st.write("Selecione uma área funcional ou pesquise a ferramenta pretendida.")
    query = st.text_input("Pesquisar ferramentas", placeholder="Ex.: DMR, fornecedores, balancete")
    categories = list(dict.fromkeys(t[0] for t in TOOLS))
    category = st.selectbox("Área funcional", ["Todas as áreas"] + categories)
    selected = [t for t in TOOLS if (category == "Todas as áreas" or t[0] == category)
                and query.casefold() in " ".join(t[2:]+(t[0],)).casefold()]
    a, b, d = st.columns(3)
    a.metric("Ferramentas disponíveis", len(TOOLS))
    b.metric("Áreas funcionais", len(categories))
    d.metric("Resultados", len(selected))
    if not selected:
        st.info("Não foram encontradas ferramentas.")
    for group in categories:
        entries = [t for t in selected if t[0] == group]
        if not entries:
            continue
        st.subheader(group)
        for start in range(0, len(entries), 3):
            cols = st.columns(3)
            for col, item in zip(cols, entries[start:start+3]):
                _, path, icon, title, description = item
                with col:
                    with st.container(border=True):
                        st.markdown(f"**{icon} {title}**")
                        st.caption(description)
                        st.page_link(path, label="Abrir ferramenta", icon="➡️", use_container_width=True)
    st.caption("Algumas funcionalidades requerem execução local e não estão disponíveis nesta versão.")

missing = [path for _, path, _, _, _ in TOOLS if not (ROOT / path).is_file()]
if missing:
    st.warning("Ferramentas temporariamente indisponíveis: " + ", ".join(missing))
    TOOLS = [t for t in TOOLS if t[1] not in missing]

navigation = {"Início": [st.Page(home, title="Página inicial", icon="🏠", default=True)]}
for group, path, icon, title, _ in TOOLS:
    navigation.setdefault(group, []).append(st.Page(path, title=title, icon=icon))
st.navigation(navigation, position="sidebar", expanded=True).run()

from __future__ import annotations

from pathlib import Path
from datetime import datetime
import base64

import pandas as pd
import streamlit as st


APP_TITLE = "APP 08_07 - BPlan"
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
PDF_PATH = ASSETS_DIR / "Sintesi_Illustrativa_APP_08_07_BPlan.pdf"


st.set_page_config(
    page_title=APP_TITLE,
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


CSS = """
<style>
:root {
    --fp-blue:#102a43;
    --fp-blue-2:#173b5c;
    --fp-copper:#b87333;
    --fp-bg:#f6f7fb;
    --fp-card:#ffffff;
    --fp-muted:#6b7280;
}
.stApp { background: var(--fp-bg); }
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102a43 0%, #173b5c 100%);
}
section[data-testid="stSidebar"] * { color: #ffffff !important; }
.fp-hero {
    background: linear-gradient(135deg, #102a43 0%, #173b5c 65%, #b87333 100%);
    color: white;
    padding: 28px 32px;
    border-radius: 22px;
    box-shadow: 0 14px 35px rgba(16, 42, 67, .22);
    margin-bottom: 22px;
}
.fp-hero h1 { margin: 0; font-size: 2.35rem; letter-spacing: .3px; }
.fp-hero p { margin: 10px 0 0 0; opacity: .95; font-size: 1.04rem; }
.fp-card {
    background: var(--fp-card);
    padding: 20px 22px;
    border-radius: 18px;
    border: 1px solid rgba(16, 42, 67, .08);
    box-shadow: 0 8px 24px rgba(16, 42, 67, .08);
    min-height: 118px;
}
.fp-card h3 { color: var(--fp-blue); margin-top: 0; }
.fp-pill {
    display: inline-block;
    padding: 6px 11px;
    border-radius: 999px;
    background: rgba(184,115,51,.12);
    color: #7a4315;
    border: 1px solid rgba(184,115,51,.28);
    font-weight: 700;
    font-size: .82rem;
}
.fp-small { color: var(--fp-muted); font-size: .90rem; }
.fp-section-title {
    color: var(--fp-blue);
    border-left: 6px solid var(--fp-copper);
    padding-left: 12px;
    margin-top: 30px;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 15px 17px;
    border-radius: 16px;
    border: 1px solid rgba(16,42,67,.08);
    box-shadow: 0 6px 18px rgba(16,42,67,.06);
}
.stButton>button, .stDownloadButton>button {
    border-radius: 12px;
    border: 1px solid #b87333;
    background: #b87333;
    color: white;
    font-weight: 700;
}
.stButton>button:hover, .stDownloadButton>button:hover {
    border-color: #102a43;
    background: #102a43;
    color: white;
}
</style>
"""


st.markdown(CSS, unsafe_allow_html=True)


def load_csv(name: str) -> pd.DataFrame:
    path = DATA_DIR / name
    if not path.exists():
        st.error(f"File dati mancante: {path}")
        return pd.DataFrame()
    return pd.read_csv(path)


def score_label(value: float) -> str:
    if value >= 9:
        return "Eccellente"
    if value >= 8:
        return "Buono"
    if value >= 7:
        return "Adeguato"
    return "Da potenziare"


def pdf_download_button() -> None:
    if PDF_PATH.exists():
        data = PDF_PATH.read_bytes()
        st.download_button(
            "Scarica guida PDF APP 08_07",
            data=data,
            file_name="Sintesi_Illustrativa_APP_08_07_BPlan.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    else:
        st.warning("PDF non trovato nella cartella assets.")


def show_pdf_preview() -> None:
    if not PDF_PATH.exists():
        st.info("Anteprima PDF non disponibile: file non presente in assets.")
        return
    b64 = base64.b64encode(PDF_PATH.read_bytes()).decode("utf-8")
    html = f"""
    <iframe src="data:application/pdf;base64,{b64}" width="100%" height="680" style="border:1px solid #ddd;border-radius:16px;"></iframe>
    """
    st.components.v1.html(html, height=700)


def home(moduli: pd.DataFrame, confronto: pd.DataFrame) -> None:
    st.markdown(
        """
        <div class="fp-hero">
            <h1>APP 08_07 - BPlan</h1>
            <p>Dashboard sintetica per valutare progetto, file, moduli, funzionalità, completezza e qualità grafica.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    avg_fun = moduli["Funzionalita"].mean()
    avg_com = moduli["Completezza"].mean()
    avg_gra = moduli["Grafica"].mean()
    total_score = (avg_fun + avg_com + avg_gra) / 3

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Funzionalità", f"{avg_fun:.1f}/10", score_label(avg_fun))
    c2.metric("Completezza", f"{avg_com:.1f}/10", score_label(avg_com))
    c3.metric("Grafica", f"{avg_gra:.1f}/10", score_label(avg_gra))
    c4.metric("Valutazione finale", f"{total_score:.1f}/10", score_label(total_score))

    st.markdown("<h2 class='fp-section-title'>Sintesi operativa</h2>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            """
            <div class="fp-card">
            <span class="fp-pill">Obiettivo</span>
            <h3>Business Plan bancario</h3>
            <p>Gestire investimento, piano rateale, bilancio, Centrale Rischi, DSCR e dossier banca.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="fp-card">
            <span class="fp-pill">Uso pratico</span>
            <h3>Cliente 360</h3>
            <p>Unificare documenti, visure, report, bilanci e valutazioni in un unico ambiente ordinato.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            """
            <div class="fp-card">
            <span class="fp-pill">Output</span>
            <h3>PDF e dashboard</h3>
            <p>Produrre sintesi, tabelle comparative e report professionali con grafica FinancePlus.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<h2 class='fp-section-title'>Voti medi per modulo</h2>", unsafe_allow_html=True)
    chart_df = moduli.set_index("Modulo")[["Funzionalita", "Completezza", "Grafica"]]
    st.bar_chart(chart_df)

    st.markdown("<h2 class='fp-section-title'>File principali</h2>", unsafe_allow_html=True)
    st.dataframe(confronto, use_container_width=True, hide_index=True)


def moduli_page(moduli: pd.DataFrame) -> None:
    st.markdown("<h2 class='fp-section-title'>Moduli e funzionalità</h2>", unsafe_allow_html=True)
    filtro = st.multiselect(
        "Filtra per priorità",
        sorted(moduli["Priorita"].unique()),
        default=sorted(moduli["Priorita"].unique()),
    )
    df = moduli[moduli["Priorita"].isin(filtro)] if filtro else moduli
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("<h2 class='fp-section-title'>Classifica moduli</h2>", unsafe_allow_html=True)
    ranked = df.copy()
    ranked["Media"] = ranked[["Funzionalita", "Completezza", "Grafica"]].mean(axis=1).round(2)
    ranked = ranked.sort_values("Media", ascending=False)
    st.dataframe(ranked[["Modulo", "Media", "Funzionalita", "Completezza", "Grafica", "Priorita"]], use_container_width=True, hide_index=True)


def confronto_page(confronto: pd.DataFrame) -> None:
    st.markdown("<h2 class='fp-section-title'>Confronto file della cartella</h2>", unsafe_allow_html=True)
    st.dataframe(confronto, use_container_width=True, hide_index=True)

    numeric_cols = ["Voto funzionalita", "Voto completezza", "Voto grafica"]
    confronto_chart = confronto.set_index("File")[numeric_cols]
    st.bar_chart(confronto_chart)

    best = confronto.assign(Media=confronto[numeric_cols].mean(axis=1)).sort_values("Media", ascending=False).head(1)
    if not best.empty:
        row = best.iloc[0]
        st.success(f"File più forte: {row['File']} - media {row['Media']:.1f}/10. Esito: {row['Esito']}.")


def bplan_page() -> None:
    st.markdown("<h2 class='fp-section-title'>Simulatore rapido Business Plan</h2>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    investimento = c1.number_input("Investimento", min_value=0.0, value=1_000_000.0, step=50_000.0, format="%.2f")
    mezzi_propri = c2.number_input("Mezzi propri", min_value=0.0, value=200_000.0, step=10_000.0, format="%.2f")
    mesi = c3.number_input("Durata mesi", min_value=12, max_value=180, value=60, step=12)
    tasso = c4.number_input("Tasso annuo %", min_value=0.0, max_value=30.0, value=6.5, step=0.1)

    finanziamento = max(investimento - mezzi_propri, 0)
    r = (tasso / 100) / 12
    if r > 0 and mesi > 0:
        rata = finanziamento * (r * (1 + r) ** mesi) / ((1 + r) ** mesi - 1)
    else:
        rata = finanziamento / mesi if mesi else 0
    totale_rate = rata * mesi
    interessi = totale_rate - finanziamento

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Finanziamento", f"€ {finanziamento:,.0f}".replace(",", "."))
    m2.metric("Rata mensile", f"€ {rata:,.0f}".replace(",", "."))
    m3.metric("Interessi stimati", f"€ {interessi:,.0f}".replace(",", "."))
    m4.metric("Totale rimborso", f"€ {totale_rate:,.0f}".replace(",", "."))

    anni = list(range(datetime.now().year, datetime.now().year + 5))
    ricavi_base = st.number_input("Ricavi anno base", min_value=0.0, value=2_000_000.0, step=100_000.0, format="%.2f")
    crescita = st.slider("Crescita ricavi annua %", min_value=-20.0, max_value=50.0, value=8.0, step=0.5)
    ebitda_pct = st.slider("EBITDA margin %", min_value=0.0, max_value=40.0, value=12.0, step=0.5)

    rows = []
    for idx, anno in enumerate(anni):
        ricavi = ricavi_base * ((1 + crescita / 100) ** idx)
        ebitda = ricavi * ebitda_pct / 100
        servizio_debito = rata * 12 if idx > 0 else rata * 6
        dscr = ebitda / servizio_debito if servizio_debito else 0
        rows.append({
            "Anno": anno,
            "Ricavi": round(ricavi, 2),
            "EBITDA": round(ebitda, 2),
            "Servizio debito": round(servizio_debito, 2),
            "DSCR": round(dscr, 2),
        })
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.line_chart(df.set_index("Anno")[["Ricavi", "EBITDA"]])
    st.bar_chart(df.set_index("Anno")[["DSCR"]])


def documenti_page() -> None:
    st.markdown("<h2 class='fp-section-title'>Area documenti cliente</h2>", unsafe_allow_html=True)
    st.info("Questa sezione è pronta per il futuro collegamento a visura, bilancio, Centrale Rischi, preventivi e relazioni di investimento.")
    cliente = st.text_input("Nome cliente / azienda", placeholder="Esempio: BEL GARDEN EUROPE S.R.L.")
    uploaded = st.file_uploader(
        "Carica documenti progetto",
        type=["pdf", "xlsx", "xls", "csv", "docx", "txt", "png", "jpg", "jpeg"],
        accept_multiple_files=True,
    )
    if cliente and uploaded:
        safe_cliente = "".join(ch if ch.isalnum() or ch in "-_ " else "_" for ch in cliente).strip().replace(" ", "_")
        client_dir = BASE_DIR / "clienti" / safe_cliente
        client_dir.mkdir(parents=True, exist_ok=True)
        saved = []
        for file in uploaded:
            target = client_dir / file.name
            target.write_bytes(file.getbuffer())
            saved.append(str(target.relative_to(BASE_DIR)))
        st.success(f"Salvati {len(saved)} file nella cartella cliente {safe_cliente}.")
        st.write(saved)


def guida_page() -> None:
    st.markdown("<h2 class='fp-section-title'>Guida PDF illustrativa</h2>", unsafe_allow_html=True)
    pdf_download_button()
    show_pdf_preview()


moduli_df = load_csv("moduli_app_08_07.csv")
confronto_df = load_csv("confronto_file.csv")

with st.sidebar:
    st.markdown("# FinancePlus")
    st.markdown("**APP 08_07 - BPlan**")
    st.caption("Sintesi, valutazione e struttura Streamlit")
    pagina = st.radio(
        "Menu",
        [
            "Dashboard",
            "Moduli e voti",
            "Confronto file",
            "Simulatore BPlan",
            "Documenti cliente",
            "Guida PDF",
        ],
    )
    st.divider()
    pdf_download_button()

if moduli_df.empty or confronto_df.empty:
    st.stop()

if pagina == "Dashboard":
    home(moduli_df, confronto_df)
elif pagina == "Moduli e voti":
    moduli_page(moduli_df)
elif pagina == "Confronto file":
    confronto_page(confronto_df)
elif pagina == "Simulatore BPlan":
    bplan_page()
elif pagina == "Documenti cliente":
    documenti_page()
elif pagina == "Guida PDF":
    guida_page()

"""
FinancePlus APP 13_07 - Streamlit Cloud Ready
Versione web dimostrativa e operativa per sintesi progetto, confronto moduli,
Centrale Rischi, rate, documenti e guida PDF.

Avvio locale:
    streamlit run streamlit_app.py
Deploy Streamlit Cloud:
    main file path: streamlit_app.py
"""

from __future__ import annotations

import base64
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"
DATA_DIR = APP_DIR / "data"
REPORTS_DIR = APP_DIR / "reports"
PDF_GUIDE = REPORTS_DIR / "Sintesi_Illustrativa_APP_13_07_FinancePlus.pdf"

PRIMARY = "#0B1F3A"
SECONDARY = "#123A63"
COPPER = "#B87333"
LIGHT_BG = "#F5F7FA"
TEXT = "#1E293B"

st.set_page_config(
    page_title="FinancePlus APP 13_07",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_css() -> None:
    st.markdown(
        f"""
        <style>
        :root {{
            --primary: {PRIMARY};
            --secondary: {SECONDARY};
            --copper: {COPPER};
            --light-bg: {LIGHT_BG};
            --text: {TEXT};
        }}
        .stApp {{ background: linear-gradient(180deg, #F7F9FC 0%, #EDF2F7 100%); }}
        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, {PRIMARY} 0%, {SECONDARY} 100%);
        }}
        [data-testid="stSidebar"] * {{ color: white !important; }}
        .main-title {{
            padding: 1.35rem 1.5rem;
            border-radius: 22px;
            background: linear-gradient(135deg, {PRIMARY} 0%, {SECONDARY} 70%, {COPPER} 120%);
            color: white;
            box-shadow: 0 14px 30px rgba(11, 31, 58, 0.20);
            margin-bottom: 1.2rem;
        }}
        .main-title h1 {{ margin: 0; font-size: 2.2rem; letter-spacing: -0.02em; }}
        .main-title p {{ margin: .4rem 0 0 0; opacity: .94; font-size: 1.02rem; }}
        .section-card {{
            background: white;
            border-radius: 18px;
            padding: 1.1rem 1.25rem;
            border: 1px solid #E2E8F0;
            box-shadow: 0 10px 24px rgba(15, 23, 42, 0.08);
            margin-bottom: 1rem;
        }}
        .metric-card {{
            background: white;
            border-radius: 18px;
            padding: 1rem;
            border: 1px solid #E2E8F0;
            border-top: 5px solid {COPPER};
            box-shadow: 0 10px 22px rgba(15, 23, 42, 0.07);
            min-height: 132px;
        }}
        .metric-card small {{ color: #64748B; font-weight: 700; text-transform: uppercase; }}
        .metric-card h2 {{ color: {PRIMARY}; margin: .35rem 0 .1rem 0; font-size: 2rem; }}
        .metric-card p {{ color: #475569; margin: 0; }}
        .badge {{
            display: inline-block;
            padding: .32rem .65rem;
            border-radius: 999px;
            background: rgba(184, 115, 51, .13);
            color: {PRIMARY};
            border: 1px solid rgba(184, 115, 51, .35);
            font-weight: 700;
            font-size: .82rem;
            margin-right: .35rem;
            margin-bottom: .35rem;
        }}
        .download-box {{
            border: 2px dashed rgba(184, 115, 51, .55);
            border-radius: 18px;
            padding: 1.1rem;
            background: #FFFBF7;
        }}
        h1, h2, h3 {{ color: {PRIMARY}; }}
        div[data-testid="stDataFrame"] {{ border-radius: 14px; overflow: hidden; }}
        .stButton > button, .stDownloadButton > button {{
            border-radius: 12px;
            border: 1px solid {COPPER};
            background: {PRIMARY};
            color: white;
            font-weight: 700;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def title_block(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="main-title">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def card(title: str, value: str, detail: str) -> None:
    st.markdown(
        f"""
        <div class="metric-card">
            <small>{title}</small>
            <h2>{value}</h2>
            <p>{detail}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(text: str) -> None:
    st.markdown(f'<div class="section-card">{text}</div>', unsafe_allow_html=True)


@st.cache_data
def load_csv(name: str) -> pd.DataFrame:
    path = DATA_DIR / name
    return pd.read_csv(path)


def download_file(path: Path, label: str, mime: str) -> None:
    if path.exists():
        st.download_button(label=label, data=path.read_bytes(), file_name=path.name, mime=mime)
    else:
        st.warning(f"File non trovato: {path.name}")


def pdf_preview(path: Path) -> None:
    if not path.exists():
        st.info("PDF non disponibile nella cartella reports.")
        return
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    st.markdown(
        f"""
        <iframe src="data:application/pdf;base64,{encoded}" width="100%" height="720" style="border:1px solid #CBD5E1; border-radius:16px;"></iframe>
        """,
        unsafe_allow_html=True,
    )


def score_cr(row: pd.Series) -> tuple[int, str, str]:
    affidato = float(row.get("Affidato", 0) or 0)
    utilizzato = float(row.get("Utilizzato", 0) or 0)
    sconfino = float(row.get("Sconfino", 0) or 0)
    scaduto = float(row.get("Scaduto", 0) or 0)
    ratio = utilizzato / affidato if affidato else 1.0

    score = 100
    if ratio > 0.90:
        score -= 18
    elif ratio > 0.80:
        score -= 10
    elif ratio > 0.65:
        score -= 5
    if sconfino > 0:
        score -= 18
    if scaduto > 0:
        score -= 22
    if sconfino + scaduto > affidato * 0.03:
        score -= 10
    score = max(0, min(100, int(score)))

    if score >= 85:
        return score, "A", "Profilo buono: utilizzi ordinati e anomalie limitate."
    if score >= 70:
        return score, "B", "Profilo discreto: monitorare utilizzo e tensioni occasionali."
    if score >= 55:
        return score, "C", "Profilo da presidiare: presenti elementi di attenzione."
    return score, "D", "Profilo critico: priorità a rientri, rimodulazione e riduzione anomalie."


def render_dashboard() -> None:
    title_block(
        "FinancePlus APP 13_07",
        "Sintesi illustrativa, confronto funzionalità, scoring, Centrale Rischi e guida PDF in un'unica web app Streamlit.",
    )

    modules = load_csv("moduli_app13.csv")
    cr = load_csv("centrale_rischi_demo.csv")
    rates = load_csv("rate_demo.csv")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        card("Moduli mappati", str(len(modules)), "File, aree operative e priorità")
    with c2:
        card("Voto funzionalità", f"{modules['Funzionalita'].mean():.1f}/10", "Media complessiva APP 13_07")
    with c3:
        card("Rata demo mensile", f"€ {rates['Rata mensile'].sum():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."), "Totale rate monitorate")
    with c4:
        last_score, rating, _ = score_cr(cr.iloc[-1])
        card("Score CR", f"{last_score}/100", f"Rating operativo {rating}")

    st.markdown("### Vista programma")
    col_a, col_b = st.columns([1.25, 1])
    with col_a:
        img = ASSETS_DIR / "dashboard_mockup.png"
        if img.exists():
            st.image(str(img), caption="Mockup dashboard APP 13_07", use_container_width=True)
        else:
            st.info("Inserire dashboard_mockup.png nella cartella assets.")
    with col_b:
        section(
            """
            <h3>Obiettivo operativo</h3>
            <p>APP 13_07 consolida le migliori funzionalità dei progetti FinancePlus in una versione web deployabile su Streamlit Cloud.</p>
            <span class="badge">Cliente 360</span>
            <span class="badge">Centrale Rischi</span>
            <span class="badge">Report PDF</span>
            <span class="badge">Archivio documentale</span>
            <span class="badge">Scoring</span>
            <span class="badge">GitHub Ready</span>
            """
        )
        section(
            """
            <h3>File principale</h3>
            <p><b>streamlit_app.py</b> è il file da indicare su Streamlit Cloud. La struttura non usa Tkinter e quindi funziona anche in ambiente web.</p>
            """
        )


def render_comparison() -> None:
    title_block("Confronto file e funzionalità", "Classifica tecnica con voto per funzionalità, completezza e grafica.")
    df = load_csv("moduli_app13.csv")
    df["Media"] = df[["Funzionalita", "Completezza", "Grafica"]].mean(axis=1).round(2)
    df = df.sort_values("Media", ascending=False)

    st.dataframe(df, use_container_width=True, hide_index=True)

    fig = px.bar(
        df,
        x="Modulo",
        y=["Funzionalita", "Completezza", "Grafica"],
        barmode="group",
        title="Voti comparativi per modulo",
    )
    fig.update_layout(height=520, legend_title_text="Parametro", xaxis_tickangle=-35)
    st.plotly_chart(fig, use_container_width=True)

    top = df.iloc[0]
    section(
        f"""
        <h3>Modulo più forte</h3>
        <p><b>{top['Modulo']}</b> risulta il più completo nella classifica corrente, con media <b>{top['Media']}/10</b>.</p>
        <p>Priorità operativa: <b>{top['Priorita']}</b>.</p>
        """
    )


def render_cr() -> None:
    title_block("Centrale Rischi", "Analisi demo di affidato, utilizzato, sconfini, scaduti e score operativo.")
    df = load_csv("centrale_rischi_demo.csv")
    scores = df.apply(score_cr, axis=1, result_type="expand")
    scores.columns = ["Score", "Rating", "Sintesi"]
    full = pd.concat([df, scores], axis=1)

    st.dataframe(full, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df["Mese"], y=df["Affidato"], mode="lines+markers", name="Affidato"))
        fig.add_trace(go.Scatter(x=df["Mese"], y=df["Utilizzato"], mode="lines+markers", name="Utilizzato"))
        fig.update_layout(title="Affidato vs Utilizzato", height=420, yaxis_title="Euro")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.bar(full, x="Mese", y=["Sconfino", "Scaduto"], barmode="group", title="Anomalie CR")
        fig.update_layout(height=420, yaxis_title="Euro")
        st.plotly_chart(fig, use_container_width=True)

    latest = full.iloc[-1]
    c1, c2, c3 = st.columns(3)
    with c1:
        card("Ultimo score", f"{latest['Score']}/100", f"Rating {latest['Rating']}")
    with c2:
        util = latest["Utilizzato"] / latest["Affidato"] * 100
        card("Utilizzo linee", f"{util:.1f}%", "Soglia di attenzione sopra 80%")
    with c3:
        card("Anomalie", f"€ {latest['Sconfino'] + latest['Scaduto']:,.0f}".replace(",", "."), "Sconfini + scaduti")

    st.markdown("### Carica una tua Centrale Rischi CSV")
    uploaded = st.file_uploader("Colonne consigliate: Mese, Affidato, Utilizzato, Sconfino, Scaduto, Garanzie, Intermediari", type=["csv"])
    if uploaded is not None:
        user_df = pd.read_csv(uploaded)
        st.success("File caricato. Anteprima:")
        st.dataframe(user_df, use_container_width=True)


def render_rates() -> None:
    title_block("Calcolo rate e report", "Riepilogo rate mensili, residuo stimato e fine operazioni finanziarie.")
    df = load_csv("rate_demo.csv")
    st.dataframe(df, use_container_width=True, hide_index=True)

    total_rate = float(df["Rata mensile"].sum())
    total_residual = float(df["Capitale residuo stimato"].sum())
    c1, c2, c3 = st.columns(3)
    with c1:
        card("Rata mensile totale", f"€ {total_rate:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."), "Somma finanziamenti demo")
    with c2:
        card("Residuo stimato", f"€ {total_residual:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."), "Capitale residuo indicativo")
    with c3:
        card("Operazioni", str(len(df)), "Finanziamenti monitorati")

    fig = px.pie(df, names="Finanziamento", values="Rata mensile", title="Peso delle rate mensili")
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Inserisci nuova simulazione")
    with st.form("rate_form"):
        importo = st.number_input("Importo finanziamento", min_value=0.0, value=250000.0, step=10000.0)
        mesi = st.number_input("Numero rate mensili", min_value=1, value=60, step=1)
        tan = st.number_input("TAN annuo %", min_value=0.0, value=6.0, step=0.1)
        submitted = st.form_submit_button("Calcola rata")
    if submitted:
        monthly_rate = tan / 100 / 12
        if monthly_rate == 0:
            rata = importo / mesi
        else:
            rata = importo * monthly_rate / (1 - (1 + monthly_rate) ** (-mesi))
        st.success(f"Rata mensile stimata: € {rata:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))


def render_documents() -> None:
    title_block("Archivio documentale e IDP", "Area dimostrativa per caricamento, classificazione, rinomina e archiviazione cliente.")
    st.markdown("### Carica documenti")
    files = st.file_uploader(
        "Carica PDF, Excel, immagini o documenti testuali",
        type=["pdf", "xlsx", "xls", "csv", "txt", "png", "jpg", "jpeg", "docx"],
        accept_multiple_files=True,
    )
    cliente = st.text_input("Cliente / Ragione sociale", value="CLIENTE DEMO S.R.L.")
    tipo = st.selectbox("Tipologia documento", ["Bilancio", "Centrale Rischi", "Visura", "Estratto conto", "Contratto", "Documento identità", "Report", "Altro"])
    mese = st.text_input("Mese cartella", value="07-2026")

    if files:
        rows = []
        safe_cliente = cliente.strip().upper().replace(" ", "_") or "CLIENTE"
        for item in files:
            new_name = f"{safe_cliente}_{tipo.replace(' ', '_')}_{mese}_{item.name}"
            rows.append({"File originale": item.name, "Cliente": cliente, "Tipologia": tipo, "Cartella": f"archivio/{safe_cliente}/{mese}/{tipo}", "Nome suggerito": new_name})
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        st.info("In Streamlit Cloud i file sono gestiti come demo/sessione. Per produzione collegare Google Drive, pCloud, S3 o database documentale.")

    col1, col2 = st.columns(2)
    with col1:
        img = ASSETS_DIR / "workflow.png"
        if img.exists():
            st.image(str(img), caption="Workflow documentale", use_container_width=True)
    with col2:
        section(
            """
            <h3>Logica archivio consigliata</h3>
            <p><b>Cliente → mese → tipologia documento</b>. Il sistema può essere esteso con OCR, estrazione dati, hash anti-duplicati e sintesi intelligente.</p>
            <span class="badge">OCR</span><span class="badge">HTR</span><span class="badge">IDP</span><span class="badge">Anti duplicati</span>
            """
        )


def render_architecture() -> None:
    title_block("Architettura Streamlit", "Struttura tecnica pronta per repository GitHub e deploy cloud.")
    img = ASSETS_DIR / "architecture.png"
    if img.exists():
        st.image(str(img), caption="Architettura APP 13_07", use_container_width=True)

    st.markdown("### Struttura cartella")
    st.code(
        """FinancePlus_APP_13_07_Streamlit/
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── dashboard_mockup.png
│   ├── architecture.png
│   ├── workflow.png
│   └── score_chart.png
├── data/
│   ├── moduli_app13.csv
│   ├── centrale_rischi_demo.csv
│   └── rate_demo.csv
└── reports/
    └── Sintesi_Illustrativa_APP_13_07_FinancePlus.pdf""",
        language="text",
    )
    section(
        """
        <h3>Deploy</h3>
        <p>Caricare tutta la cartella su GitHub. In Streamlit Cloud selezionare <b>streamlit_app.py</b> come file principale.</p>
        """
    )


def render_guide() -> None:
    title_block("Guida PDF APP 13_07", "Anteprima e download del PDF illustrativo già incluso nella cartella stream.")
    st.markdown('<div class="download-box">', unsafe_allow_html=True)
    download_file(PDF_GUIDE, "Scarica PDF illustrativo APP 13_07", "application/pdf")
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("### Anteprima PDF")
    pdf_preview(PDF_GUIDE)


def require_access_password() -> bool:
    try:
        expected = st.secrets.get("ACCESS_PASSWORD", "")
    except Exception:
        expected = ""
    if not expected:
        return True
    if st.session_state.get("_access_ok"):
        return True
    st.title("🔒 Accesso protetto")
    pwd = st.text_input("Password di accesso", type="password")
    if st.button("Entra"):
        if pwd == expected:
            st.session_state["_access_ok"] = True
            st.rerun()
        else:
            st.error("Password errata.")
    return False


def main() -> None:
    if not require_access_password():
        return
    inject_css()

    st.sidebar.markdown("# FinancePlus")
    st.sidebar.markdown("APP 13_07 Stream")
    page = st.sidebar.radio(
        "Menu",
        [
            "Dashboard",
            "Confronto file e voti",
            "Centrale Rischi",
            "Calcolo rate",
            "Documenti e IDP",
            "Architettura",
            "Guida PDF",
        ],
    )
    st.sidebar.markdown("---")
    st.sidebar.caption("File principale per Streamlit Cloud: streamlit_app.py")

    if page == "Dashboard":
        render_dashboard()
    elif page == "Confronto file e voti":
        render_comparison()
    elif page == "Centrale Rischi":
        render_cr()
    elif page == "Calcolo rate":
        render_rates()
    elif page == "Documenti e IDP":
        render_documents()
    elif page == "Architettura":
        render_architecture()
    elif page == "Guida PDF":
        render_guide()


if __name__ == "__main__":
    main()

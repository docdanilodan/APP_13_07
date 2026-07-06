# FinancePlus APP 13_07 - Cartella Streamlit

Cartella pronta per GitHub e Streamlit Cloud. Include una versione web dimostrativa e operativa della sintesi APP 13_07 con dashboard, confronto file, voti, Centrale Rischi, calcolo rate, archivio documentale demo e guida PDF.

## File principale

```text
streamlit_app.py
```

Su Streamlit Cloud indicare questo file come **Main file path**.

## Contenuto cartella

```text
FinancePlus_APP_13_07_Streamlit/
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .streamlit/config.toml
├── assets/
├── data/
├── reports/
├── start_streamlit.sh
└── start_streamlit.bat
```

## Avvio locale

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Oppure:

- Windows: doppio click su `start_streamlit.bat`
- Mac/Linux: `./start_streamlit.sh`

## Funzionalità incluse

- Dashboard FinancePlus APP 13_07
- Tabella comparativa file/moduli
- Voti per funzionalità, completezza e grafica
- Grafico classifica funzionalità
- Centrale Rischi demo con score operativo
- Calcolo rate e simulazione finanziamento
- Area Documenti/IDP con rinomina suggerita
- Architettura consigliata GitHub/Streamlit
- Download e anteprima PDF illustrativo APP 13_07

## Note operative

Questa versione non usa Tkinter ed è quindi compatibile con Streamlit Cloud. Per un uso in produzione si consiglia di collegare database persistente e storage documentale esterno, ad esempio Google Drive, pCloud, S3 o database PostgreSQL.

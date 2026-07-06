# FinancePlus APP 13_07 - Streamlit Cloud OK

Cartella corretta per **GitHub + Streamlit Cloud**.

## Errore corretto

Lo screenshot mostra un errore durante l'installazione dei requisiti perche Streamlit Cloud tenta di installare pacchetti Linux inesistenti da `packages.txt`, ad esempio parole descrittive come `Nessun`, `pacchetto`, `sistema`, `obbligatorio`.

In questa versione:

- non e presente `packages.txt`;
- non ci sono dipendenze di sistema apt;
- `requirements.txt` contiene solo librerie Python valide;
- il file principale e solo Streamlit, senza Tkinter.

## File principale per Streamlit Cloud

```text
streamlit_app.py
```

## Contenuto

```text
FinancePlus_APP_13_07_Streamlit_OK/
├── streamlit_app.py
├── requirements.txt
├── runtime.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── assets/
├── data/
├── docs/
├── reports/
├── start_streamlit.bat
└── start_streamlit.sh
```

## Deploy su GitHub + Streamlit Cloud

1. Crea un nuovo repository GitHub.
2. Carica tutti i file e le cartelle di questa cartella.
3. Su Streamlit Cloud premi **New app**.
4. Seleziona repository e branch.
5. In **Main file path** scrivi:

```text
streamlit_app.py
```

6. Avvia il deploy.

## Avvio locale

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Nota importante

Non rinominare `requirements.txt` e non inserire un file `packages.txt` con frasi descrittive. `packages.txt`, quando presente, deve contenere solo nomi reali di pacchetti Debian/apt, uno per riga.

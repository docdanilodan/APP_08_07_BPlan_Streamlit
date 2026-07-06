# APP 08_07 BPlan - Cartella Streamlit

Questa cartella contiene una versione Streamlit pronta per GitHub e Streamlit Cloud del progetto **APP 08_07 - BPlan**.

## Contenuto

- `app.py` - applicazione principale Streamlit
- `requirements.txt` - librerie Python richieste
- `.streamlit/config.toml` - tema grafico blu/rame
- `data/moduli_app_08_07.csv` - tabella moduli, funzioni e voti
- `data/confronto_file.csv` - confronto dei file della cartella
- `assets/Sintesi_Illustrativa_APP_08_07_BPlan.pdf` - guida PDF del progetto
- `output/` - cartella per report generati
- `clienti/` - cartella per archivi cliente

## Avvio locale

Aprire il terminale nella cartella del progetto ed eseguire:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Pubblicazione su Streamlit Cloud

1. Creare un repository GitHub.
2. Caricare tutti i file di questa cartella nel repository.
3. Entrare su Streamlit Cloud.
4. Collegare il repository.
5. Selezionare `app.py` come file principale.
6. Avviare la web app.

## Obiettivo operativo

La web app serve come base professionale per:

- sintesi del progetto APP 08_07;
- confronto file e funzionalità;
- valutazione grafica, completezza e funzionalità;
- download della guida PDF;
- futura integrazione con business plan, Centrale Rischi, visure, bilanci e report banca.

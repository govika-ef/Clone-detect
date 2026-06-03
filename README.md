# Clone Attack Detection (Random Forest + NLP)

Data-intelligent framework for detecting clone attacks in cyber-physical systems (CPS), based on your abstract:

- **Phase 1:** Summation integrity check + compressed sensing anomaly detection
- **Phase 2:** Random Forest classification + NLP (TF-IDF) on communication logs

## Quick start

```powershell
cd C:\Users\HP\Projects\clone-attack-detection
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open: http://127.0.0.1:5000

## Demo

1. Click **Load legitimate sample** → Run Detection → should show legitimate.
2. Click **Load clone attack sample** → Run Detection → should flag clone attack.

## API

`POST /api/detect`

```json
{
  "sensor_values": [48.2, 51.1, 49.8, 50.5, 52.0, 49.3],
  "reported_sum": 340.0,
  "log_text": "duplicate identity replayed from clone device"
}
```

## Project structure

```
clone-attack-detection/
├── app.py                 # Flask web + API
├── src/
│   ├── phase1_summation_cs.py
│   ├── phase2_rf_nlp.py
│   ├── compressed_sensing.py
│   └── nlp_features.py
├── templates/index.html
└── static/
```

## Portfolio note

Your resume lists PHP/MySQL — this implementation uses **Python + Flask** for the ML stack (Random Forest, NLP). You can present it as the core detection engine and add a PHP front-end later if required.

## Author

Govikadharshini P — B.Sc. Computer Science (2026)

# Brain-Tumor-Detection-CNN
Live demo: https://brain-tumor-detection-cnn-usin5c6fukksavfr69tvgv.streamlit.app/

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Folders
- `app.py`: main screen
- `ui/`: design (`styles.py`) and screen parts (`components.py`)
- `backend/`: prediction, training, model and metrics
- `notebooks/`: Jupyter notebook
- `docs/`: report and presentation

Retrain: `python backend/train_model.py` (set `DATA_DIR` to your dataset path first).

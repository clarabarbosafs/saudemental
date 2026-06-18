import os
import joblib
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'modelo.joblib')

def carregar_modelo():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"O arquivo do modelo não foi encontrado em: {MODEL_PATH}")
    return joblib.load(MODEL_PATH)

modelo = carregar_modelo()

def predizer_risco(nivel_estresse, nivel_ansiedade, nivel_dependencia):
    # Organiza os dados exatamente como sua Regressão Linear (model3) espera
    dados_entrada = np.array([[nivel_estresse, nivel_ansiedade, nivel_dependencia]])
    predicao = modelo.predict(dados_entrada)
    return round(float(predicao[0]), 2)
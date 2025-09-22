import numpy as np
import pandas as pd
def simula_dati_agricoltura(filepath):
    np.random.seed(42)
    giorni = pd.date_range(start="2025-03-01", end="2025-09-30", freq='D')

    temperature = np.random.normal(loc=22, scale=5, size=len(giorni))
    umidita = np.random.normal(loc=60, scale=15, size=len(giorni))
    precipitazioni = np.random.exponential(scale=2.0, size=len(giorni))

    raccolto_mais = np.cumsum(np.random.normal(loc=10, scale=3, size=len(giorni)))
    raccolto_grano = np.cumsum(np.random.normal(loc=8, scale=2.5, size=len(giorni)))

    df = pd.DataFrame({
        "Data": giorni,
        "Temperatura (°C)": np.round(temperature, 1),
        "Umidità (%)": np.clip(np.round(umidita, 1), 0, 100),
        "Precipitazioni (mm)": np.round(precipitazioni, 1),
        "Raccolto Mais (kg)": np.round(raccolto_mais, 1),
        "Raccolto Grano (kg)": np.round(raccolto_grano, 1)
    })

    df.to_csv(filepath, index=False)
    return df

import numpy as np
import pandas as pd

CAPITAL_INICIAL = 10_000
COSTES = [0.0, 0.001, 0.002, 0.005]

datos = pd.read_csv(
    "walk_forward_resultados.csv",
    parse_dates=["Fecha"],
    index_col="Fecha",
)

posicion = datos["Posicion"].astype(float)
rendimiento_spy = datos["Rendimiento_SPY"].astype(float)

operaciones = posicion.diff().abs().fillna(0)
if len(operaciones) > 0:
    operaciones.iloc[0] = abs(posicion.iloc[0])

def calcular_metricas(rendimientos):
    capital = CAPITAL_INICIAL * (1 + rendimientos).cumprod()
    anualizado = (
        (capital.iloc[-1] / CAPITAL_INICIAL)
        ** (252 / len(rendimientos))
        - 1
    )

    curva = np.insert(capital.to_numpy(), 0, CAPITAL_INICIAL)
    peor_caida = (curva / np.maximum.accumulate(curva) - 1).min()

    desviacion = rendimientos.std()
    sharpe = (
        rendimientos.mean() / desviacion * np.sqrt(252)
        if desviacion != 0 else 0
    )

    return capital.iloc[-1], anualizado, peor_caida, sharpe

filas = []

for coste in COSTES:
    rendimiento_estrategia = (
        posicion * rendimiento_spy
        - operaciones * coste
    )

    capital, anualizado, caida, sharpe = calcular_metricas(
        rendimiento_estrategia
    )

    filas.append({
        "Coste por operacion": f"{coste:.2%}",
        "Capital final": round(capital, 2),
        "Rendimiento anualizado": f"{anualizado:.2%}",
        "Peor caida": f"{caida:.2%}",
        "Sharpe simplificado": round(sharpe, 2),
    })

# Referencia: comprar y mantener, con un coste inicial del 0,1 %.
rendimiento_buy_hold = rendimiento_spy.copy()
if len(rendimiento_buy_hold) > 0:
    rendimiento_buy_hold.iloc[0] -= 0.001

capital, anualizado, caida, sharpe = calcular_metricas(rendimiento_buy_hold)
filas.append({
    "Coste por operacion": "Comprar y mantener (0,1 % inicial)",
    "Capital final": round(capital, 2),
    "Rendimiento anualizado": f"{anualizado:.2%}",
    "Peor caida": f"{caida:.2%}",
    "Sharpe simplificado": round(sharpe, 2),
})

resumen = pd.DataFrame(filas)
resumen.to_csv("sensibilidad_costes.csv", index=False)

print(resumen.to_string(index=False))
print("\nResultados guardados en sensibilidad_costes.csv")

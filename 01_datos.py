import yfinance as yf
import pandas as pd

datos = yf.download(
    "SPY",
    period="10y",
    interval="1d",
    auto_adjust=True,
    progress=False,
)

precios = datos[("Close", "SPY")]

media_100 = precios.rolling(window=100).mean()
media_200 = precios.rolling(window=200).mean()

# Señal: 1 si la media de 100 supera a la de 200; 0 si no.
senal = (media_100 > media_200).astype(int)

# La señal de ayer determina la posición de hoy.
posicion = senal.shift(1).fillna(0).astype(int)
cambios_posicion = posicion.diff().fillna(posicion)
eventos = cambios_posicion[cambios_posicion != 0]

print("\nÚltimos cambios de posición:")
print(eventos.tail(10))

# Cambio porcentual entre cada cierre y el cierre anterior.
rendimiento_diario = precios.pct_change().fillna(0)

# Cuenta las entradas y salidas de la posición simulada.
operaciones = posicion.diff().abs().fillna(posicion)

# Coste supuesto para practicar: 0,1 % por entrada o salida.
coste_por_operacion = 0.001
costes_estrategia = operaciones * coste_por_operacion

rendimiento_estrategia_bruto = posicion * rendimiento_diario

# Reunimos los datos y esperamos a que exista la media de 200 días.
evaluacion = pd.DataFrame({
    "Media_200": media_200,
    "Posición": posicion,
    "Rendimiento_SPY": rendimiento_diario,
    "Rendimiento_estrategia_bruto": rendimiento_estrategia_bruto,
    "Coste_estrategia": costes_estrategia,
}).dropna(subset=["Media_200"])

# Empezamos al día siguiente de la primera media de 200 días válida.
evaluacion = evaluacion.iloc[1:].copy()
evaluacion = evaluacion.loc[: "2021-12-31"].copy()

rendimiento_estrategia = (
    evaluacion["Rendimiento_estrategia_bruto"]
    - evaluacion["Coste_estrategia"]
)

# Comprar y mantener empieza en la misma fecha y paga un coste inicial.
costes_buy_hold = pd.Series(0.0, index=evaluacion.index)
costes_buy_hold.iloc[0] = coste_por_operacion
rendimiento_buy_hold = evaluacion["Rendimiento_SPY"] - costes_buy_hold

# Calculamos cómo evoluciona el mismo capital inicial en ambos casos.
capital_inicial = 10_000

capital_estrategia = capital_inicial * (1 + rendimiento_estrategia).cumprod()
capital_buy_hold = capital_inicial * (1 + rendimiento_buy_hold).cumprod()
resultados = pd.DataFrame({
    "Cierre_SPY": precios.loc[evaluacion.index],
    "Media_100": media_100.loc[evaluacion.index],
    "Media_200": media_200.loc[evaluacion.index],
    "Señal": senal.loc[evaluacion.index],
    "Posición": posicion.loc[evaluacion.index],
    "Rendimiento_SPY": rendimiento_diario.loc[evaluacion.index],
    "Rendimiento_estrategia_neto": rendimiento_estrategia,
    "Capital_estrategia": capital_estrategia,
    "Capital_comprar_y_mantener": capital_buy_hold,
    "Cambio_posicion": cambios_posicion.loc[evaluacion.index],
    "Acción": cambios_posicion.loc[evaluacion.index].map({1.0: "ENTRA", -1.0: "SALE", 0.0: "MANTIENE"}),
})

resultados.to_csv("resultados_estrategia.csv", index_label="Fecha")
print("\nDatos guardados en resultados_estrategia.csv")

print(
    f"Periodo comparable: {evaluacion.index[0].date()} "
    f"a {evaluacion.index[-1].date()}"
)

print("\nÚltimas filas:")
print(evaluacion[[
    "Posición",
    "Rendimiento_SPY",
    "Rendimiento_estrategia_bruto",
]].tail())

print(f"\nCapital final de la estrategia: ${capital_estrategia.iloc[-1]:,.2f}")
print(f"Capital final de comprar y mantener: ${capital_buy_hold.iloc[-1]:,.2f}")

import numpy as np
import matplotlib.pyplot as plt

# Aproximamos un año bursátil con 252 sesiones.
dias_por_ano = 252
anios = len(evaluacion) / dias_por_ano

# Rendimiento anual compuesto: el promedio anual teniendo en cuenta
# que las ganancias y pérdidas se van acumulando.
anual_estrategia = (
    capital_estrategia.iloc[-1] / capital_inicial
) ** (1 / anios) - 1

anual_buy_hold = (
    capital_buy_hold.iloc[-1] / capital_inicial
) ** (1 / anios) - 1

# Incluimos los 10.000 iniciales para medir también las caídas
# que pudieran ocurrir desde el comienzo.
curva_estrategia = pd.concat([
    pd.Series([capital_inicial]),
    capital_estrategia.reset_index(drop=True),
], ignore_index=True)

curva_buy_hold = pd.concat([
    pd.Series([capital_inicial]),
    capital_buy_hold.reset_index(drop=True),
], ignore_index=True)

# Comparamos cada valor con el máximo alcanzado hasta ese momento.
caida_estrategia = (
    curva_estrategia / curva_estrategia.cummax() - 1
)

caida_buy_hold = curva_buy_hold / curva_buy_hold.cummax() - 1

peor_caida_estrategia = caida_estrategia.min()
peor_caida_buy_hold = caida_buy_hold.min()

# Sharpe simplificado: rendimiento diario medio dividido por
# la variabilidad diaria, anualizado con la raíz de 252.
sharpe_estrategia = (
    rendimiento_estrategia.mean()
    / rendimiento_estrategia.std()
    * np.sqrt(dias_por_ano)
)

sharpe_buy_hold = (
    rendimiento_buy_hold.mean()
    / rendimiento_buy_hold.std()
    * np.sqrt(dias_por_ano)
)

print("\nMétricas de la comparación:")
print(f"Rendimiento anualizado de la estrategia: {anual_estrategia:.2%}")
print(f"Rendimiento anualizado de comprar y mantener: {anual_buy_hold:.2%}")
print(f"Peor caída de la estrategia: {peor_caida_estrategia:.2%}")
print(f"Peor caída de comprar y mantener: {peor_caida_buy_hold:.2%}")
print(f"Sharpe simplificado de la estrategia: {sharpe_estrategia:.2f}")
print(f"Sharpe simplificado de comprar y mantener: {sharpe_buy_hold:.2f}")

# Dibujamos la evolución del capital de ambas alternativas.
plt.figure(figsize=(11, 6))
plt.plot(
    capital_estrategia.index,
    capital_estrategia,
    label="Estrategia de medias 100/200",
)
plt.plot(
    capital_buy_hold.index,
    capital_buy_hold,
    label="Comprar y mantener SPY",
)
plt.title("Evolución simulada de 10.000 dólares")
plt.xlabel("Fecha")
plt.ylabel("Capital ($)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("comparacion_capital.png", dpi=150)
plt.show()

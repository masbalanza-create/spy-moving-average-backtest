import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

CAPITAL_INICIAL = 10_000
COSTE_OPERACION = 0.001
VENTANAS_RAPIDAS = [20, 50, 100]
VENTANA_LENTA = 200
ANIOS_ENTRENAMIENTO = 3
PRIMER_ANIO_PRUEBA = 2020

# Descargamos datos suficientes para calcular las medias móviles.
datos = yf.download(
    "SPY",
    start="2015-01-01",
    auto_adjust=True,
    progress=False,
)

if datos.empty:
    raise SystemExit("No se descargaron datos. Comprueba la conexión a internet.")

# yfinance puede devolver columnas normales o columnas agrupadas por activo.
if isinstance(datos.columns, pd.MultiIndex):
    if "Close" in datos.columns.get_level_values(0):
        precios = datos.xs("Close", axis=1, level=0).iloc[:, 0]
    else:
        precios = datos.xs("Close", axis=1, level=1).iloc[:, 0]
else:
    precios = datos["Close"]

precios = precios.dropna().astype(float)
rendimientos = precios.pct_change().fillna(0)

# Calculamos las señales para cada ventana rápida.
posiciones = {}
for ventana in VENTANAS_RAPIDAS:
    media_rapida = precios.rolling(window=ventana).mean()
    media_lenta = precios.rolling(window=VENTANA_LENTA).mean()
    senal = (media_rapida > media_lenta).astype(int)

    # La señal de ayer determina la posición de hoy.
    posiciones[ventana] = senal.shift(1).fillna(0).astype(int)

ultimo_anio_completo = precios.index.max().year - 1
if ultimo_anio_completo < PRIMER_ANIO_PRUEBA:
    raise SystemExit("No hay suficientes datos para hacer la prueba.")

posicion_walk_forward = pd.Series(index=precios.index, dtype=float)
ventana_elegida = pd.Series(index=precios.index, dtype=float)
elecciones = []

# Cada año elegimos la ventana usando solo los tres años anteriores.
for anio_prueba in range(PRIMER_ANIO_PRUEBA, ultimo_anio_completo + 1):
    inicio_entrenamiento = pd.Timestamp(
        year=anio_prueba - ANIOS_ENTRENAMIENTO, month=1, day=1
    )
    fin_entrenamiento = pd.Timestamp(year=anio_prueba - 1, month=12, day=31)

    mascara_entrenamiento = (
        (precios.index >= inicio_entrenamiento)
        & (precios.index <= fin_entrenamiento)
    )

    puntuaciones = {}

    for ventana in VENTANAS_RAPIDAS:
        posicion = posiciones[ventana].loc[mascara_entrenamiento]
        rendimiento = rendimientos.loc[mascara_entrenamiento]

        operaciones = posicion.diff().abs()
        if len(operaciones) > 0:
            operaciones.iloc[0] = abs(posicion.iloc[0])

        rendimiento_neto = (
            posicion * rendimiento
            - operaciones.fillna(0) * COSTE_OPERACION
        )
        puntuaciones[ventana] = (1 + rendimiento_neto).prod()

    mejor_ventana = max(puntuaciones, key=puntuaciones.get)

    mascara_prueba = precios.index.year == anio_prueba
    fechas_prueba = precios.index[mascara_prueba]

    posicion_walk_forward.loc[fechas_prueba] = (
        posiciones[mejor_ventana].loc[fechas_prueba].astype(float)
    )
    ventana_elegida.loc[fechas_prueba] = mejor_ventana

    elecciones.append({
        "Año de prueba": anio_prueba,
        "Ventana elegida": mejor_ventana,
        "Resultado entrenamiento 20": puntuaciones[20],
        "Resultado entrenamiento 50": puntuaciones[50],
        "Resultado entrenamiento 100": puntuaciones[100],
    })

# Reunimos los años de prueba.
mascara_periodo = (
    (precios.index.year >= PRIMER_ANIO_PRUEBA)
    & (precios.index.year <= ultimo_anio_completo)
)
fechas = precios.index[mascara_periodo]

posicion = posicion_walk_forward.loc[fechas].fillna(0)
rendimiento_spy = rendimientos.loc[fechas]

operaciones = posicion.diff().abs()
if len(operaciones) > 0:
    operaciones.iloc[0] = abs(posicion.iloc[0])

rendimiento_estrategia = (
    posicion * rendimiento_spy
    - operaciones.fillna(0) * COSTE_OPERACION
)

# Comprar y mantener paga un coste inicial simulado.
rendimiento_buy_hold = rendimiento_spy.copy()
if len(rendimiento_buy_hold) > 0:
    rendimiento_buy_hold.iloc[0] -= COSTE_OPERACION

capital_estrategia = CAPITAL_INICIAL * (1 + rendimiento_estrategia).cumprod()
capital_buy_hold = CAPITAL_INICIAL * (1 + rendimiento_buy_hold).cumprod()

resultados = pd.DataFrame({
    "Cierre_SPY": precios.loc[fechas],
    "Ventana_elegida": ventana_elegida.loc[fechas],
    "Posicion": posicion,
    "Rendimiento_SPY": rendimiento_spy,
    "Rendimiento_estrategia_neto": rendimiento_estrategia,
    "Capital_estrategia": capital_estrategia,
    "Capital_comprar_y_mantener": capital_buy_hold,
})
resultados.to_csv("walk_forward_resultados.csv", index_label="Fecha")
pd.DataFrame(elecciones).to_csv("walk_forward_elecciones.csv", index=False)

def mostrar_metricas(nombre, rendimientos_diarios, capital):
    anualizado = (
        (capital.iloc[-1] / CAPITAL_INICIAL)
        ** (252 / len(rendimientos_diarios))
        - 1
    )

    curva = np.insert(capital.to_numpy(), 0, CAPITAL_INICIAL)
    caida = (curva / np.maximum.accumulate(curva) - 1).min()
    desviacion = rendimientos_diarios.std()
    sharpe = (
        rendimientos_diarios.mean() / desviacion * np.sqrt(252)
        if desviacion != 0 else 0
    )

    print(f"{nombre}:")
    print(f"  Capital final: ${capital.iloc[-1]:,.2f}")
    print(f"  Rendimiento anualizado: {anualizado:.2%}")
    print(f"  Peor caída: {caida:.2%}")
    print(f"  Sharpe simplificado: {sharpe:.2f}")

print("Ventana elegida para cada año:")
print(pd.DataFrame(elecciones).to_string(index=False))

print(f"\nPeriodo de prueba: {fechas[0].date()} a {fechas[-1].date()}")
print("\nComparación:")
mostrar_metricas("Walk-forward", rendimiento_estrategia, capital_estrategia)
mostrar_metricas("Comprar y mantener SPY", rendimiento_buy_hold, capital_buy_hold)

plt.figure(figsize=(11, 6))
plt.plot(capital_estrategia.index, capital_estrategia, label="Walk-forward")
plt.plot(capital_buy_hold.index, capital_buy_hold, label="Comprar y mantener SPY")
plt.title("Prueba walk-forward: capital simulado de $10.000")
plt.xlabel("Fecha")
plt.ylabel("Capital ($)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("walk_forward_capital.png", dpi=150)

print("\nArchivos guardados:")
print("  walk_forward_resultados.csv")
print("  walk_forward_elecciones.csv")
print("  walk_forward_capital.png")

import pandas as pd

datos = pd.read_csv(
    "walk_forward_resultados.csv",
    parse_dates=["Fecha"],
    index_col="Fecha",
)

filas = []

for anio, grupo in datos.groupby(datos.index.year):
    rendimiento_estrategia = (
        (1 + grupo["Rendimiento_estrategia_neto"]).prod() - 1
    )
    rendimiento_spy = (
        (1 + grupo["Rendimiento_SPY"]).prod() - 1
    )

    ventanas = sorted(
        grupo["Ventana_elegida"].dropna().astype(int).unique()
    )
    texto_ventanas = ", ".join(str(v) for v in ventanas)

    filas.append({
        "Año": anio,
        "Ventanas usadas": texto_ventanas,
        "Walk-forward": rendimiento_estrategia,
        "SPY": rendimiento_spy,
        "Diferencia": rendimiento_estrategia - rendimiento_spy,
    })

resumen = pd.DataFrame(filas)
resumen.to_csv("resumen_anual_walk_forward.csv", index=False)

print(resumen.to_string(
    index=False,
    formatters={
        "Walk-forward": "{:.2%}".format,
        "SPY": "{:.2%}".format,
        "Diferencia": "{:.2%}".format,
    },
))
print("\nResumen guardado en resumen_anual_walk_forward.csv")

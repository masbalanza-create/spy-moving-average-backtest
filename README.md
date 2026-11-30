# Proyecto de medias móviles sobre SPY

## Objetivo

Descargar datos históricos de SPY, probar una estrategia de cruce de medias
móviles y compararla con comprar y mantener el ETF.

Es una simulación educativa con datos pasados. No realiza operaciones reales.

## Cómo funciona la estrategia

- Compara una media móvil rápida de 20, 50 o 100 días con una lenta de 200 días.
- Si la rápida está por encima de la lenta, la estrategia mantiene una posición.
- La señal se aplica al día siguiente para no utilizar información futura.
- Se simula un capital inicial de 10.000 dólares y un coste de operación
  supuesto del 0,1 %.

## Programas

- `01_datos.py`: descarga datos y ejecuta una comparación de medias.
- `02_walk_forward.py`: cada año elige una media rápida usando los tres años
  anteriores y la aplica al año siguiente.
- `03_sensibilidad_costes.py`: compara el walk-forward con distintos costes
  supuestos.
- `04_resumen_anual.py`: resume el rendimiento del walk-forward por año.

## Resultados guardados

- `resultados_20_200.csv`, `resultados_50_200.csv` y
  `resultados_100_200.csv`: pruebas anteriores de cada combinación.
- `validacion_20_200_2017_2021.csv`,
  `validacion_50_200_2017_2021.csv` y
  `validacion_100_200_2017_2021.csv`: resultados de esas combinaciones
  entre 2017 y 2021.
- `walk_forward_resultados.csv`: datos diarios de la prueba walk-forward.
- `walk_forward_elecciones.csv`: media elegida para cada año y resultados
  del periodo de entrenamiento.
- `walk_forward_capital.png`: gráfico del capital en esa prueba.
- `sensibilidad_costes.csv`: comparación de costes.
- `resumen_anual_walk_forward.csv`: rendimiento anual de la estrategia y SPY.
- `resumen_validacion.md`: comparación histórica y sus limitaciones.

## Conclusiones provisionales

En la prueba walk-forward de 2020 a 2025, el capital simulado terminó en
15.128,09 dólares; comprar y mantener SPY terminó en 23.097,67 dólares.
La estrategia protegió mejor el capital durante 2022, pero quedó por debajo
en el conjunto del periodo.

Los resultados cambian según el periodo y las suposiciones de costes.
No demuestran que la estrategia vaya a funcionar igual en el futuro.

## Limitaciones

- Solo se estudió SPY y un conjunto pequeño de medias móviles.
- El coste del 0,1 % es una suposición simplificada.
- Los datos proceden de una descarga histórica y pueden actualizarse.
- Ya habíamos observado parte de estos periodos y parámetros; por eso las
  pruebas no son completamente independientes.
- Es una simulación histórica, no una recomendación de inversión.

## Preparar el entorno

Para instalar las dependencias en el entorno virtual, ejecuta:

    source .venv/bin/activate
    python -m pip install -r requirements.txt

## Ejecutar los programas

Con el entorno activado, puedes ejecutar:

    python 01_datos.py
    python 02_walk_forward.py
    python 03_sensibilidad_costes.py
    python 04_resumen_anual.py

`01_datos_pre_validacion.py` es una versión anterior del análisis.

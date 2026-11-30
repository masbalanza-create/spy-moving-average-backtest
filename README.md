
# Moving Average Strategy on SPY

**English version** · [Versión en español](#estrategia-de-medias-móviles-sobre-spy)

## Objective

An educational quantitative analysis project that downloads historical SPY data, simulates a moving-average crossover strategy, and compares it with buying and holding the ETF. It does not place orders or make real trades.

## Method

- Fast moving averages of 20, 50, or 100 trading sessions are compared with a 200-session slow moving average.
- The strategy holds SPY when the fast average is above the slow average and exits when it falls below.
- Signals are applied on the following trading session to avoid using future information.
- In the *walk-forward* test, the fast average is selected each year using the previous three years and evaluated over the following year.
- The simulation starts with USD 10,000 and assumes a 0.1% transaction cost per operation. This is an approximation; actual costs depend on the broker and market.

## Walk-forward results

Test period: January 2, 2020 – December 31, 2025. Each year's strategy choice uses data available before that test year.

| Metric | Walk-forward strategy | Buy and hold SPY |
|---|---:|---:|
| Simulated ending capital | USD 15,128.09 | USD 23,097.67 |
| Annualized return | 7.16% | 15.02% |
| Maximum drawdown | −34.20% | −33.72% |
| Simplified Sharpe ratio | 0.50 | 0.78 |

Over this period, the strategy finished behind SPY. It performed better in some individual years, but that did not make up for the cumulative difference. These are historical results that depend on the period, data, and assumed costs; they do not predict future performance.

## Scripts

- `01_datos.py`: downloads data and compares a moving-average strategy with buy and hold.
- `02_walk_forward.py`: selects a fast moving average each year using the previous three years, then tests it in the next year.
- `03_sensibilidad_costes.py`: compares the strategy under several transaction-cost assumptions.
- `04_resumen_anual.py`: summarizes walk-forward results by year.
- `01_datos_pre_validacion.py`: an earlier version of the analysis.

## Output files

- `resultados_20_200.csv`, `resultados_50_200.csv`, and `resultados_100_200.csv`: results for the moving-average combinations.
- `validacion_*_2017_2021.csv` files: combination results for the 2017–2021 period.
- `walk_forward_resultados.csv` and `walk_forward_elecciones.csv`: daily walk-forward results and yearly choices.
- `walk_forward_capital.png`: chart of simulated capital.
- `sensibilidad_costes.csv`: transaction-cost sensitivity.
- `resumen_anual_walk_forward.csv` and `resumen_validacion.md`: analysis summaries.

## Requirements and usage

Python 3 is required. From the project folder, activate the virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run any of the scripts:

```bash
python 01_datos.py
python 02_walk_forward.py
python 03_sensibilidad_costes.py
python 04_resumen_anual.py
```

## Limitations

- The analysis covers only SPY and a small set of moving averages.
- The 0.1% transaction cost is a simplified assumption; it does not model every fee or slippage.
- Downloaded historical data may change or be updated.
- Some periods and parameters had already been observed during development, so the tests are not fully independent.
- This is an educational historical simulation, not investment advice.

---

# Estrategia de medias móviles sobre SPY

**Versión en español** · [English version](#moving-average-strategy-on-spy)

## Objetivo

Proyecto educativo de análisis cuantitativo que descarga datos históricos de SPY, simula una estrategia basada en cruces de medias móviles y la compara con comprar y mantener el ETF. No envía órdenes ni realiza operaciones reales.

## Metodología

- Se comparan medias móviles rápidas de 20, 50 o 100 sesiones con una media lenta de 200 sesiones.
- La estrategia mantiene SPY cuando la media rápida está por encima de la lenta y sale cuando está por debajo.
- La señal se aplica a la sesión siguiente para evitar usar información futura.
- En la prueba *walk-forward*, cada año se elige la media rápida con los tres años anteriores y se evalúa durante el año siguiente.
- Se parte de 10.000 USD y se supone un coste de operación del 0,1 % por operación. Es una aproximación; el coste real depende del intermediario y del mercado.

## Resultados de la prueba walk-forward

Periodo de prueba: 2 de enero de 2020 – 31 de diciembre de 2025. La selección anual de la estrategia se hace con datos anteriores a cada año de prueba.

| Métrica | Estrategia walk-forward | Comprar y mantener SPY |
|---|---:|---:|
| Capital final simulado | 15.128,09 USD | 23.097,67 USD |
| Rendimiento anualizado | 7,16 % | 15,02 % |
| Peor caída desde un máximo | −34,20 % | −33,72 % |
| Sharpe simplificado | 0,50 | 0,78 |

En este periodo, la estrategia terminó por debajo de SPY. Tuvo un rendimiento mejor durante algunos años, pero eso no compensó la diferencia acumulada. Los resultados son históricos y dependen del periodo, los datos y los costes supuestos; no predicen resultados futuros.

## Programas

- `01_datos.py`: descarga datos y compara una estrategia de medias con comprar y mantener.
- `02_walk_forward.py`: selecciona cada año una media rápida usando los tres años previos y la prueba en el año siguiente.
- `03_sensibilidad_costes.py`: compara la estrategia con varios costes de operación.
- `04_resumen_anual.py`: resume por año los resultados de la prueba walk-forward.
- `01_datos_pre_validacion.py`: versión anterior del análisis.

## Archivos de resultados

- `resultados_20_200.csv`, `resultados_50_200.csv` y `resultados_100_200.csv`: resultados de las combinaciones de medias.
- Los archivos `validacion_*_2017_2021.csv`: resultados de las combinaciones en el periodo 2017–2021.
- `walk_forward_resultados.csv` y `walk_forward_elecciones.csv`: resultados diarios y decisiones anuales de la prueba walk-forward.
- `walk_forward_capital.png`: gráfico del capital simulado.
- `sensibilidad_costes.csv`: sensibilidad a los costes.
- `resumen_anual_walk_forward.csv` y `resumen_validacion.md`: resúmenes del análisis.

## Requisitos y ejecución

Necesitas Python 3. Desde la carpeta del proyecto, activa el entorno virtual e instala las dependencias:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ejecuta el programa que quieras:

```bash
python 01_datos.py
python 02_walk_forward.py
python 03_sensibilidad_costes.py
python 04_resumen_anual.py
```

## Limitaciones

- Solo se estudian SPY y un conjunto pequeño de medias móviles.
- El coste del 0,1 % es una hipótesis simplificada; no modela todos los gastos ni el deslizamiento.
- Los datos históricos descargados pueden cambiar o actualizarse.
- Se había observado parte de los periodos y parámetros al desarrollar el análisis; las pruebas no son completamente independientes.
- Es una simulación histórica con fines educativos, no una recomendación de inversión.


## English terminology and file-name glossary

The project was initially written in Spanish. Some Python scripts, generated files, and CSV column names keep their original Spanish names so existing commands and outputs remain compatible. Their meanings are listed below.

### Python scripts

| File | English meaning |
|---|---|
| `01_datos.py` | Download data and compare the strategy with buy and hold |
| `02_walk_forward.py` | Run the walk-forward evaluation |
| `03_sensibilidad_costes.py` | Evaluate sensitivity to transaction costs |
| `04_resumen_anual.py` | Summarize results by year |
| `01_datos_pre_validacion.py` | Earlier pre-validation analysis |

### Common Spanish terms in output names

| Spanish term | English meaning |
|---|---|
| `datos` | data |
| `resultados` | results |
| `validacion` | validation |
| `elecciones` | selections |
| `resumen` | summary |
| `sensibilidad_costes` | cost sensitivity |
| `capital` | capital / portfolio value |
| `posicion` | position |
| `rendimiento` | return |
| `cierre` | closing price |
| `senal` | signal |
| `accion` | action |
| `entra` / `sale` / `mantiene` | enter / exit / hold |

These labels describe the existing files and data; the English descriptions in this README are the guide for readers.

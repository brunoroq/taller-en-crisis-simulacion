# Taller en Crisis

Simulación de eventos discretos de un taller automotriz para el Trabajo 2 de INFB8091, Universidad Tecnológica Metropolitana, segundo semestre de 2026. Equipo **Kernel en Crisis**.

El taller recibe vehículos de tres clases. Cada vehículo pasa por recepción, diagnóstico, reparación y control de calidad. Tres mecánicos comparten una cola FIFO en reparación. Un rechazo de calidad devuelve el vehículo a esa cola. Los talleres simulados abren vacíos y terminan los trabajos pendientes después del cierre.

## Ejecutar en Windows

Con Python 3.12 disponible en `PATH`, desde la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

En Linux y macOS, sustituye `.\.venv\Scripts\python.exe` por `.venv/bin/python`. La corrida publicada usa Python 3.12.14 y Ciw 3.2.7. Si el entorno restringe la carpeta de usuario, configura `MPLCONFIGDIR` con un directorio temporal de escritura.

`main.py` ejecuta 100 jornadas por configuración con la semilla maestra `80912026`. `--replicas` acepta un mínimo de 50, `--semilla` permite repetir el diseño con otra semilla, `--salida` dirige `results/` y `figures/` a otra ubicación y `--sin-economia` omite los indicadores en pesos y su gráfico. Los valores operacionales y económicos se editan en [`src/config.py`](src/config.py).

## Experimentos y resultados

| Escenario | Cambio |
| --- | --- |
| E0 | Configuración base |
| E1 | Multiplicadores de demanda 0,50, 0,75, 1,00, 1,25, 1,50, 1,75 y 2,00 |
| E2 | Cuarto mecánico |
| E3 | Probabilidad de retrabajo de 5 % a 2 % |
| E4 | Llegadas Poisson a tasa constante de 2 vehículos/h, con igual demanda esperada |
| E5 | Cuarto mecánico y retrabajo de 2 %, seleccionados en un piloto independiente |
| E6 | Citas Poisson por clase, con ventanas hasta los minutos 480, 390 y 300 e igual demanda |

En las **1.300 jornadas simuladas**, E6 obtuvo el mayor cumplimiento conjunto, **80 % frente al 43 % de E0**, y redujo el vaciado medio de 110,03 a 51,14 min con la misma demanda por réplica. La espera media por vehículo subió de 21,26 a 33,85 min. Ninguna configuración alcanzó la meta aspiracional de 90 %. El margen simulado de E6 mejoró frente a E0 bajo ambas políticas de pago posterior al cierre y los costos son ilustrativos. Consulta la [evaluación definitiva](docs/cierre_final.md).

## Archivos

- `src/` y `main.py` contienen la red Ciw, los indicadores, los experimentos y los gráficos. `tests/` comprueba el recorrido, los balances y los cálculos.
- [`docs/cierre_final.md`](docs/cierre_final.md) consolida la configuración definitiva, resultados, sensibilidad y material de defensa. [`docs/modelo.md`](docs/modelo.md) define la red, las ventanas, las cohortes y los estadísticos. [`docs/parametros.md`](docs/parametros.md) explica los supuestos actuales.
- [`results/replicas.csv`](results/replicas.csv) y [`results/replicas_estaciones.csv`](results/replicas_estaciones.csv) contienen una fila por jornada y por jornada-estación, respectivamente.
- [`results/resumen.csv`](results/resumen.csv) y [`results/resumen_estaciones.csv`](results/resumen_estaciones.csv) contienen el número de observaciones, media, desviación estándar muestral e IC del 95 % por indicador. [`results/diferencias_pareadas_vs_E0.csv`](results/diferencias_pareadas_vs_E0.csv) contiene las diferencias diarias pareadas, y [`results/capacidad_nominal.csv`](results/capacidad_nominal.csv) contiene los balances teóricos de carga.
- [`results/cumplimiento_metas.csv`](results/cumplimiento_metas.csv) contiene el cumplimiento diario e IC de Wilson. [`results/sensibilidad_economica.csv`](results/sensibilidad_economica.csv) contiene las variaciones presupuestarias sin reejecutar la operación. [`results/umbral_mejoras.csv`](results/umbral_mejoras.csv) contiene los costos incrementales máximos estimados por mejora y política.
- [`results/configuracion_ejecutada.json`](results/configuracion_ejecutada.json) registra versiones, supuestos, escenarios y semilla maestra. [`figures/`](figures/) contiene ocho gráficos en español. [`prompts/`](prompts/) conserva los encargos de las cuatro fases.

La versión previa está en Git, revisión `082fdf1767e1e9121b7543dfb41622a5b09bc366`. Por ejemplo, `git show 082fdf1:results/resumen.csv` abre sus resultados sin tocar el árbol de trabajo. Los documentos históricos tienen un aviso de revisión.

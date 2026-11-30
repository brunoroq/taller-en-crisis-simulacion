# Cierre final · Taller en Crisis

**INFB8091 · Desempeño de Sistemas · Universidad Tecnológica Metropolitana · Kernel en Crisis**

E6 es la mejor candidata a piloto si la prioridad del taller es entregar dentro del turno. Cumplió ambas metas en **80 de 100 jornadas**, frente a **43 de 100 en E0**, con idéntico número de vehículos por clase en cada réplica. **Ninguna configuración alcanzó el 90 % aspiracional**. E6 redujo el vaciado de **110,03 a 51,14 min** y aumentó la espera media de **21,26 a 33,85 min/vehículo**. Con el presupuesto ilustrativo, su margen medio superó a E0 bajo ambas políticas de pago. La recomendación depende de validar la aceptación de citas, su costo y el efecto de la espera en los clientes. [Cumplimiento](../figures/08_cumplimiento_metas.png) · [Comparación operacional](../figures/06_escenarios_mejora.png) · [Economía](../figures/07_comparacion_economica.png)

## Configuración definitiva

La red representa un taller convencional independiente del videojuego. Flujo: **recepción → diagnóstico → reparación → control de calidad → entrega**. Un rechazo vuelve a la cola de reparación con el mismo ID y clase. Se usa FIFO y una cola común para mecánicos polivalentes. La jornada parte vacía, admite llegadas en `[0, 480)` y termina los trabajos pendientes con los mismos puestos. [Código de configuración](../src/config.py) · [Modelo](modelo.md) · [Manifiesto](../results/configuracion_ejecutada.json)

| Parámetro | E0 y variantes | Unidad o regla |
| --- | --- | --- |
| Jornada | 09:00–17:00, 480 minutos | Desde la apertura hasta el cierre de ingresos |
| Demanda externa de E0 | 3,0 de 09:00 a 11:00, 1,5 de 11:00 a 15:00, 2,0 de 15:00 a 17:00 | Veh/h, Poisson por tramos, 16 esperados/día |
| Clases y proporciones | Neumáticos 35 %, electricidad 30 %, mecánica general 35 % | Marca de clase por vehículo, conservada en retornos |
| Servidores | [1, 1, 3, 1]. En E2/E5, [1, 1, 4, 1] | Recepción, diagnóstico, reparación y calidad |
| Recepción | (3, 5, 7) | Triangular mín., moda y máx., min/visita |
| Diagnóstico | (10, 15, 20) | Triangular mín., moda y máx., min/visita |
| Reparación de neumáticos | (15, 30, 45) | Triangular mín., moda y máx., min/visita |
| Reparación eléctrica | (30, 60, 90) | Triangular mín., moda y máx., min/visita |
| Reparación de mecánica general | (60, 90, 150) | Triangular mín., moda y máx., min/visita |
| Control de calidad | (5, 10, 15) | Triangular mín., moda y máx., min/visita |
| Retrabajo | 5 % por control. E3/E5 usan 2 %. | Muestra nueva de la triangular original de la clase para cada retorno |
| Carga E1 | 0,50×, 0,75×, 1,00×, 1,25×, 1,50×, 1,75× y 2,00× | Multiplica cada tasa horaria de E0 |
| Agenda uniforme E4 | 2,0 veh/h toda la jornada | Poisson homogéneo, conserva 16 esperados/día |
| Citas E6 | Ventanas por clase en la tabla siguiente | Único cambio operacional respecto de E0 |
| Éxito conjunto | Vaciado ≤120 min y pendientes ≤25 % de los recibidos en la misma jornada | 90 % de jornadas como meta aspiracional propuesta |
| Simulación | Ciw 3.2.7, Python 3.12.14, 100 réplicas por configuración, semilla 80912026 | 13 configuraciones y 1.300 jornadas simuladas |

| Clase en E6 | Ventana (min desde apertura) | Fin de ventana | Demanda esperada | Tasa durante la ventana (veh/h) |
| --- | ---: | --- | ---: | ---: |
| Neumáticos | [0, 480) | 17:00 | 5,6 | 0,700 |
| Electricidad | [0, 390) | 15:30 | 4,8 | 0,738 |
| Mecánica general | [0, 300) | 14:00 | 5,6 | 1,120 |
| **Total** | | | **16,0** | |

El calendario de E0 se construye en un reloj de intensidad acumulada con total 16 al cierre. En E6, un punto `x` con clase `k` se traslada a `x × Tₖ / 16`, donde `Tₖ` es el final de la ventana. Marcar un proceso Poisson por clase lo divide en procesos independientes. Escalar su reloj da un Poisson homogéneo para cada ventana, con tiempos uniformes condicionados al conteo. E6 conserva exactamente la población por clase de E0 en cada réplica. El nuevo orden puede reasignar ID secuenciales y muestras de servicio o enrutamiento de Ciw, de modo que el emparejamiento es por jornada y población de llegadas. La aproximación supone clasificación preliminar y aceptación de los horarios. [Derivación y pareamiento](modelo.md)

| Rubro de presupuesto | Valor y unidad |
| --- | --- |
| Precio y material inicial de neumáticos | 35.000 y 12.000 CLP/vehículo |
| Precio y material inicial de electricidad | 70.000 y 28.000 CLP/vehículo |
| Precio y material inicial de mecánica general | 120.000 y 55.000 CLP/vehículo |
| Material de retrabajo | 35 % del costo inicial de la clase por retorno, sin ingreso adicional |
| Costo laboral regular | 30.000 recepción, 43.000 diagnóstico, 48.000 por mecánico y 38.000 calidad, CLP/persona-jornada |
| Extra presupuestario | 150 % del costo horario regular. Tarifas de 5.625, 8.062,50, 9.000 y 7.125 CLP/h-persona, respectivamente |
| Operación mensual | Arriendo 1.200.000, servicios 250.000, herramientas y depreciación 350.000, administración, seguros y otros 400.000 CLP |
| Operación diaria | 2.200.000 CLP mensuales sobre 22 jornadas, igual a 100.000 CLP/día |
| Mejora de calidad y agenda | 5.000 CLP/día en E3/E5, 3.000 CLP/día en E4/E6 |
| Cuarto mecánico | 48.000 CLP/día en E2/E5, incluido en el costo laboral regular |
| Sensibilidad | Precios ±10 %, costo laboral ±20 %, materiales ±20 %, un factor a la vez |

Precios y materiales están expresados netos de IVA. El costo laboral es el costo total presupuestado por la empresa. El recargo de 50 % es una referencia presupuestaria. Todos los montos son supuestos ilustrativos del encargo o de la configuración previa, pendientes de validación empírica. [Procedencia y supuestos](parametros.md) · [Encargo de Fase 4](../prompts/004_cierre_final.md)

## Metodología e indicadores

**J** es la ventana regular de 0 a 480 min. **V** es el vaciado, desde el cierre hasta la última entrega. **C** identifica la cohorte completa de ingresos, seguida hasta la entrega, con retorno incluido. Las tasas y tiempos de vehículos cuentan trayectorias únicas en la red. Las tasas y tiempos de estación cuentan visitas, incluidas las repetidas. W mide permanencia, Wq espera y S servicio activo. L y Lq miden población presente y en cola ponderada por tiempo. La utilización divide servicio activo por minutos disponibles de servidor. μ es la media de tasas diarias en visitas por hora activa de servidor. En la red, la productividad equivalente usa vehículos por hora-persona activa.

Las medias están calculadas por réplica. Salvo indicación contraria, los corchetes contienen un **IC t bilateral del 95 %**. Los cambios frente a E0 se calculan por pares con la misma semilla. El cumplimiento conjunto y el margen negativo usan **Wilson al 95 %** para proporciones. Las medidas de V por unidad de tiempo excluyen ventanas de duración cero. Las medias de vaciado y de minutos-persona incluyen ceros. El P95 publicado es la media de percentiles calculados por día. Se integra la ocupación con los registros de Ciw y se usa Little como comprobación sobre la observación completa, donde las trayectorias y el horizonte son compatibles. [Definiciones](modelo.md) · [Agregados](../results/resumen.csv) · [Agregados por estación](../results/resumen_estaciones.csv)

| Indicador global | E0 | E6 |
| --- | ---: | ---: |
| Recibidos/día | 15,87 [15,16 a 16,58] | 15,87 [15,16 a 16,58] |
| Entregados en turno/día | 12,08 [11,50 a 12,66] | 13,32 [12,83 a 13,81] |
| Pendientes al cierre/día | 3,79 [3,36 a 4,22] | 2,55 [2,10 a 3,00] |
| Fracción pendiente (%) | 23,31 [21,06 a 25,57] | 14,62 [12,37 a 16,86] |
| Llegadas en turno (veh/h) | 1,984 [1,896 a 2,072] | 1,984 [1,896 a 2,072] |
| Throughput en turno (veh/h) | 1,510 [1,437 a 1,583] | 1,665 [1,604 a 1,726] |
| Throughput en vaciado (veh/h) | 2,370 [2,050 a 2,690] | 4,246 [3,130 a 5,361] |
| Throughput apertura a fin (veh/h) | 1,614 [1,549 a 1,680] | 1,786 [1,720 a 1,851] |
| W cohorte (min/veh) | 119,26 [114,58 a 123,94] | 132,29 [125,96 a 138,63] |
| Wq cohorte (min/veh) | 21,26 [17,44 a 25,07] | 33,85 [28,50 a 39,20] |
| P95 diario de W (min) | 185,92 [177,58 a 194,26] | 208,47 [197,77 a 219,16] |
| L (veh presentes) en turno | 3,429 [3,171 a 3,686] | 4,246 [3,918 a 4,573] |
| Lq (veh en cola) en turno | 0,697 [0,539 a 0,855] | 1,214 [0,986 a 1,441] |
| Utilización global en turno (%) | 45,53 [43,54 a 47,52] | 50,53 [48,53 a 52,54] |
| L en vaciado | 2,318 [2,122 a 2,514] | 1,983 [1,769 a 2,198] |
| Lq en vaciado | 0,285 [0,192 a 0,378] | 0,237 [0,155 a 0,320] |
| Utilización global en vaciado (%) | 33,89 [31,83 a 35,94] | 29,10 [26,57 a 31,63] |
| Productividad equivalente de cohorte (veh/h-persona activa) | 0,620 [0,606 a 0,634] | 0,616 [0,603 a 0,628] |
| Retrabajos (retornos/día) | 0,78 [0,62 a 0,94] | 0,91 [0,71 a 1,11] |
| Vaciado de reloj (min/día) | 110,03 [98,60 a 121,47] | 51,14 [41,66 a 60,62] |
| Min-persona de servicio extra/día | 239,59 [207,39 a 271,80] | 104,51 [80,51 a 128,52] |
| Min-persona imputados por permanencia/día | 319,09 [279,51 a 358,66] | 135,11 [105,68 a 164,54] |

En la tabla por estación, S, W y Wq se expresan en min/visita y μ en visitas por hora activa de servidor. S se obtuvo como 60/μ dentro de cada réplica antes de promediar el servicio. Las dos columnas de flujo son entradas y salidas de la estación. Los datos completos por ventana y configuración están en los CSV.

| Escenario / nodo | Puestos | Entradas J (visitas/h) | Salidas J (visitas/h) | L J | Lq J | Uso J (%) | S C | W C | Wq C | μ C |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E0 Recepción | 1 | 1,984 | 1,962 | 0,183 | 0,019 | 16,47 [15,70 a 17,23] | 5,00 | 5,54 | 0,54 [0,44 a 0,64] | 12,024 |
| E0 Diagnóstico | 1 | 1,962 | 1,859 | 0,734 | 0,260 | 47,41 [45,28 a 49,53] | 15,05 | 22,53 | 7,49 [6,36 a 8,61] | 3,992 |
| E0 Reparación | 3 | 1,933 | 1,621 | 2,205 | 0,381 | 60,82 [57,94 a 63,70] | 64,03 | 75,21 | 11,18 [8,22 a 14,14] | 0,958 |
| E0 Calidad | 1 | 1,621 | 1,584 | 0,306 | 0,038 | 26,84 [25,62 a 28,06] | 10,05 | 11,42 | 1,38 [1,20 a 1,55] | 5,986 |
| E6 Recepción | 1 | 1,984 | 1,976 | 0,184 | 0,018 | 16,59 [15,84 a 17,33] | 5,03 | 5,56 | 0,53 [0,45 a 0,61] | 11,937 |
| E6 Diagnóstico | 1 | 1,976 | 1,950 | 0,796 | 0,301 | 49,55 [47,27 a 51,84] | 15,16 | 23,42 | 8,26 [6,93 a 9,58] | 3,963 |
| E6 Reparación | 3 | 2,039 | 1,808 | 2,919 | 0,845 | 69,14 [66,22 a 72,06] | 64,03 | 86,14 | 22,11 [17,91 a 26,31] | 0,957 |
| E6 Calidad | 1 | 1,808 | 1,754 | 0,346 | 0,050 | 29,63 [28,52 a 30,74] | 9,99 | 11,59 | 1,60 [1,40 a 1,81] | 6,020 |

Reparación reúne la mayor espera de E0 y E6 y es el cuello de botella nominal. En E6 su espera pasa de 11,18 a 22,11 min/visita y su utilización en J de 60,82 % a 69,14 %. Adelantar vehículos de trabajo más largo concentra actividad regular y reduce el trabajo posterior al cierre. La explicación de este intercambio se apoya en los flujos y tiempos observados. La simulación no mide satisfacción ni la disposición a aceptar las citas. [Espera de E0](../figures/01_espera_estaciones.png) · [Utilización de E0](../figures/02_utilizacion_estaciones.png) · [Comparación de mejoras](../figures/06_escenarios_mejora.png)

## Carga, mejoras y cumplimiento

| Configuración | Recibidos/día | Entregas J/día | W (min/veh) | Wq (min/veh) | Pendientes/día | Vaciado (min/día) | Uso reparación J (%) | Cumple ambas (%) [IC Wilson] |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E0 | 15,87 | 12,08 | 119,26 | 21,26 | 3,79 | 110,03 | 60,82 | 43 % [33,7 a 52,8] |
| E1 0,50× | 7,99 | 6,53 | 101,74 | 4,27 | 1,46 | 55,59 | 31,84 | 74 % [64,6 a 81,6] |
| E1 0,75× | 11,84 | 9,40 | 106,13 | 9,60 | 2,44 | 80,87 | 46,27 | 57 % [47,2 a 66,3] |
| E1 1,00× | 15,87 | 12,08 | 119,26 | 21,26 | 3,79 | 110,03 | 60,82 | 43 % [33,7 a 52,8] |
| E1 1,25× | 19,82 | 14,58 | 132,30 | 35,88 | 5,24 | 139,15 | 71,81 | 40 % [30,9 a 49,8] |
| E1 1,50× | 23,83 | 16,18 | 157,05 | 60,19 | 7,65 | 182,13 | 81,15 | 25 % [17,5 a 34,3] |
| E1 1,75× | 27,65 | 16,83 | 196,19 | 98,28 | 10,82 | 256,83 | 85,74 | 12 % [7,0 a 19,8] |
| E1 2,00× | 31,98 | 17,31 | 234,59 | 136,63 | 14,67 | 345,67 | 87,61 | 3 % [1,0 a 8,5] |
| E2 | 15,87 | 12,34 | 109,89 | 11,83 | 3,53 | 97,80 | 46,86 | 54 % [44,3 a 63,4] |
| E3 | 15,87 | 12,13 | 116,28 | 20,33 | 3,74 | 102,15 | 59,90 | 47 % [37,5 a 56,7] |
| E4 | 15,87 | 11,81 | 115,02 | 17,73 | 4,06 | 115,26 | 59,43 | 39 % [30,0 a 48,8] |
| E5 | 15,87 | 12,42 | 106,93 | 11,54 | 3,45 | 92,31 | 45,44 | 53 % [43,3 a 62,5] |
| E6 | 15,87 | 13,32 | 132,29 | 33,85 | 2,55 | 51,14 | 69,14 | 80 % [71,1 a 86,7] |

Cada fila tuvo 100 jornadas evaluables. El indicador conjunto exige cruzar ambos umbrales en la misma fila diaria. Si una réplica no recibe vehículos, su fracción pendiente es indefinida. Cumplir los umbrales de las medias es un resultado distinto del porcentaje de jornadas que cumplen simultáneamente.

| Concepto | Lectura de los resultados |
| --- | --- |
| Capacidad nominal | Reparación tiene 63,5 min de servicio esperados por visita y `1/0,95` visitas por vehículo. Tres mecánicos implican un balance de **2,69 veh/h** y **1,35×** el promedio de llegadas de E0. |
| Saturación observada | De 1,50× a 2,00×, el throughput regular pasa de **2,022 a 2,164 veh/h** y el vaciado de **182,13 a 345,67 min**. La cola y la espera crecen aunque las salidas regulares apenas aumentan. |
| Límite operativo | Con las metas aplicadas a las medias, **1,00×** es el mayor punto ensayado de E1 que satisface ambas. E0 cumple solo en **43 %** de las jornadas con el criterio diario. El balance nominal y la saturación observada responden a preguntas distintas del límite por nivel de servicio. |
| Meta aspiracional | **Ningún escenario alcanzó 90 %**. El mayor porcentaje fue **80 % en E6**, IC Wilson **71,1 % a 86,7 %**. |

| Nodo | Servidores | Servicio esperado por visita (min) | Visitas esperadas por veh | Capacidad nominal (veh/h) | Factor de equilibrio |
| --- | ---: | ---: | ---: | ---: | ---: |
| Recepcion | 1 | 5,00 | 1,000 | 12,000 | 6,000 |
| Diagnóstico | 1 | 15,00 | 1,000 | 4,000 | 2,000 |
| Reparación | 3 | 63,50 | 1,053 | 2,693 | 1,346 |
| Calidad | 1 | 10,00 | 1,053 | 5,700 | 2,850 |

E2 agrega un mecánico. E3 reduce probabilidad de retrabajo. E4 uniforma la tasa de llegada y, bajo el pareamiento, conserva desde las 15:00 las horas y clases de E0. E5 combina el cuarto mecánico y menor retrabajo. E6 adelanta entradas según tipo de trabajo. Los cambios observados de retrabajo en E6 son compatibles con la misma probabilidad configurada, con diferencia pareada de +0,13 retornos/día e IC de −0,08 a +0,34. La siguiente tabla cuantifica las diferencias operacionales frente a E0.

| Mejora vs E0 | W (min/veh) | Wq (min/veh) | Pendientes (veh/día) | Vaciado (min/día) |
| --- | ---: | ---: | ---: | ---: |
| E2 | −9,37 [−12,49 a −6,25] | −9,42 [−11,93 a −6,91] | −0,26 [−0,48 a −0,04] | −12,24 [−19,96 a −4,52] |
| E3 | −2,98 [−4,35 a −1,60] | −0,93 [−1,67 a −0,18] | −0,05 [−0,14 a 0,04] | −7,88 [−13,50 a −2,26] |
| E4 | −4,24 [−7,56 a −0,92] | −3,53 [−5,96 a −1,10] | 0,27 [0,07 a 0,47] | 5,22 [−3,86 a 14,31] |
| E5 | −12,33 [−15,58 a −9,07] | −9,72 [−12,31 a −7,12] | −0,34 [−0,59 a −0,09] | −17,72 [−24,95 a −10,49] |
| E6 | 13,03 [9,08 a 16,99] | 12,59 [9,29 a 15,89] | −1,24 [−1,54 a −0,94] | −58,89 [−69,60 a −48,19] |

[Respuesta y utilización frente a carga](../figures/03_respuesta_carga.png) · [Pendientes y vaciado](../figures/04_pendientes_carga.png) · [Llegadas y throughput](../figures/05_throughput_carga.png) · [Mejoras](../figures/06_escenarios_mejora.png) · [Cumplimiento](../figures/08_cumplimiento_metas.png) · [Datos pareados](../results/diferencias_pareadas_vs_E0.csv)

## Evaluación económica

Se imputa a la jornada de ingreso la cohorte completa, incluidas las entregas de V. El costo de materiales se presenta como inicial más el de los retornos. El margen operacional estimado deduce esos dos rubros, los costos laborales y operacionales, la implementación imputada y el costo posterior al cierre. Es un resultado del modelo, previo a impuestos y demás partidas ajenas al presupuesto, y **no equivale a utilidad líquida**. La fracción de margen es la media de las razones diarias margen/ingreso con ingreso positivo. El porcentaje negativo considera todas las jornadas. Los factores altos de E1 pueden acumular ingreso por más trabajos entregados fuera de turno y requieren una lectura conjunta con el incumplimiento operativo.

- **Servicio activo.** Por puesto suma el servicio efectivamente prestado después de las 17:00. Es un indicador operacional en minutos-persona y sirve como base económica si se remunera solo ese tiempo. Puede subestimar costos cuando se paga disponibilidad.
- **Permanencia remunerada.** Por trabajador que atiende después de las 17:00, valoriza los minutos desde el cierre hasta el término de su última visita, incluidas las esperas antes de retomar trabajo. Un trabajador sin actividad posterior cuesta cero extra. Puede sobrestimar si existen salidas y turnos parciales. Usa la misma tarifa que el criterio activo para aislar el efecto del tiempo remunerado.
- **E0 y E6.** E0 usa 239,59 min-persona activos y 319,09 imputados por permanencia. E6 usa 104,51 y 135,11, respectivamente. Las cifras se agregan sobre recursos y el vaciado de reloj se mide hasta la última entrega.

**Componentes comunes a las políticas, en miles de CLP/día.** El cargo de mejoras incluye calidad o agenda. El cuarto mecánico está en personal regular.

| Configuración | Ingresos | Material inicial | Retrabajo | Personal regular | Operación | Cargo de mejoras |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| E0 | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 8,59 [6,62 a 10,56] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 0,50× | 603,30 [561,17 a 645,43] | 255,89 [237,43 a 274,35] | 3,14 [1,95 a 4,33] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 0,75× | 883,60 [831,99 a 935,21] | 373,64 [350,88 a 396,40] | 4,88 [3,33 a 6,44] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 1,00× | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 8,59 [6,62 a 10,56] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 1,25× | 1.491,20 [1.425,74 a 1.556,66] | 631,66 [602,47 a 660,85] | 9,54 [7,02 a 12,07] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 1,50× | 1.794,85 [1.720,57 a 1.869,13] | 760,19 [727,18 a 793,20] | 12,41 [9,80 a 15,03] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 1,75× | 2.096,40 [2.007,22 a 2.185,58] | 888,81 [849,27 a 928,35] | 17,78 [14,36 a 21,19] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E1 2,00× | 2.421,30 [2.324,91 a 2.517,69] | 1.026,23 [983,54 a 1.068,92] | 20,18 [16,58 a 23,79] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E2 | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 10,07 [7,81 a 12,33] | 303,00 [303,00 a 303,00] | 100,00 [100,00 a 100,00] | 0,00 [0,00 a 0,00] |
| E3 | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 3,98 [2,54 a 5,41] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 5,00 [5,00 a 5,00] |
| E4 | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 8,21 [5,97 a 10,45] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 3,00 [3,00 a 3,00] |
| E5 | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 3,71 [2,39 a 5,04] | 303,00 [303,00 a 303,00] | 100,00 [100,00 a 100,00] | 5,00 [5,00 a 5,00] |
| E6 | 1.195,70 [1.136,05 a 1.255,35] | 506,74 [480,14 a 533,34] | 9,68 [7,42 a 11,94] | 255,00 [255,00 a 255,00] | 100,00 [100,00 a 100,00] | 3,00 [3,00 a 3,00] |

**Política de servicio activo.** Montos en miles de CLP/día. Los IC de días negativos son de Wilson. Las diferencias usan pares contra E0.

| Configuración | Costo extra | Margen | Diferencia pareada vs E0 | Margen (%) | Días con margen negativo (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| E0 | 34,55 [29,86 a 39,23] | 290,83 [260,21 a 321,44] | 0,00 [0,00 a 0,00] | 22,44 [20,78 a 24,09] | 2,0 [0,6 a 7,0] |
| E1 0,50× | 12,21 [9,55 a 14,87] | −22,94 [−45,58 a −0,30] | −313,76 [−336,46 a −291,06] | −11,70 [−16,75 a −6,65] | 61,0 [51,2 a 70,0] |
| E1 0,75× | 20,49 [17,27 a 23,71] | 129,59 [101,97 a 157,21] | −161,24 [−177,05 a −145,43] | 11,20 [8,62 a 13,77] | 17,0 [10,9 a 25,5] |
| E1 1,00× | 34,55 [29,86 a 39,23] | 290,83 [260,21 a 321,44] | 0,00 [0,00 a 0,00] | 22,44 [20,78 a 24,09] | 2,0 [0,6 a 7,0] |
| E1 1,25× | 48,73 [42,47 a 54,98] | 446,27 [414,36 a 478,19] | 155,45 [141,35 a 169,55] | 28,89 [27,78 a 30,00] | 0,0 [0,0 a 3,7] |
| E1 1,50× | 74,37 [65,20 a 83,55] | 592,87 [559,45 a 626,30] | 302,05 [280,58 a 323,51] | 32,46 [31,76 a 33,16] | 0,0 [0,0 a 3,7] |
| E1 1,75× | 113,32 [100,25 a 126,39] | 721,50 [684,80 a 758,19] | 430,67 [403,04 a 458,30] | 34,07 [33,59 a 34,56] | 0,0 [0,0 a 3,7] |
| E1 2,00× | 161,42 [146,25 a 176,59] | 858,47 [819,70 a 897,23] | 567,64 [536,48 a 598,80] | 35,27 [34,90 a 35,63] | 0,0 [0,0 a 3,7] |
| E2 | 31,10 [26,63 a 35,57] | 244,79 [213,67 a 275,91] | −46,03 [−50,29 a −41,78] | 18,27 [16,37 a 20,17] | 4,0 [1,6 a 9,8] |
| E3 | 32,09 [27,76 a 36,42] | 292,90 [261,89 a 323,91] | 2,07 [−1,07 a 5,21] | 22,55 [20,86 a 24,25] | 2,0 [0,6 a 7,0] |
| E4 | 36,68 [31,67 a 41,68] | 286,07 [256,11 a 316,04] | −4,75 [−9,21 a −0,30] | 22,08 [20,45 a 23,71] | 1,0 [0,2 a 5,4] |
| E5 | 29,23 [25,08 a 33,38] | 248,02 [216,52 a 279,51] | −42,81 [−47,16 a −38,46] | 18,50 [16,59 a 20,42] | 4,0 [1,6 a 9,8] |
| E6 | 14,83 [11,37 a 18,30] | 306,44 [275,61 a 337,27] | 15,62 [10,52 a 20,72] | 23,73 [22,04 a 25,42] | 1,0 [0,2 a 5,4] |

**Política por permanencia.** Mismas unidades y definiciones.

| Configuración | Costo extra | Margen | Diferencia pareada vs E0 | Margen (%) | Días con margen negativo (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| E0 | 44,22 [38,66 a 49,79] | 281,15 [250,80 a 311,50] | 0,00 [0,00 a 0,00] | 21,62 [19,95 a 23,30] | 2,0 [0,6 a 7,0] |
| E1 0,50× | 17,68 [14,04 a 21,32] | −28,41 [−50,75 a −6,07] | −309,56 [−332,01 a −287,10] | −12,60 [−17,67 a −7,53] | 61,0 [51,2 a 70,0] |
| E1 0,75× | 28,30 [24,23 a 32,37] | 121,78 [94,26 a 149,30] | −159,37 [−174,91 a −143,82] | 10,28 [7,67 a 12,89] | 18,0 [11,7 a 26,7] |
| E1 1,00× | 44,22 [38,66 a 49,79] | 281,15 [250,80 a 311,50] | 0,00 [0,00 a 0,00] | 21,62 [19,95 a 23,30] | 2,0 [0,6 a 7,0] |
| E1 1,25× | 59,92 [52,74 a 67,09] | 435,08 [403,49 a 466,68] | 153,93 [139,71 a 168,16] | 28,14 [27,01 a 29,27] | 0,0 [0,0 a 3,7] |
| E1 1,50× | 87,59 [77,28 a 97,91] | 579,65 [546,98 a 612,32] | 298,50 [277,47 a 319,54] | 31,75 [31,04 a 32,45] | 0,0 [0,0 a 3,7] |
| E1 1,75× | 131,12 [116,39 a 145,86] | 703,69 [668,37 a 739,01] | 422,54 [395,69 a 449,39] | 33,26 [32,77 a 33,75] | 0,0 [0,0 a 3,7] |
| E1 2,00× | 184,97 [167,87 a 202,07] | 834,92 [797,72 a 872,11] | 553,77 [523,61 a 583,93] | 34,33 [33,95 a 34,71] | 0,0 [0,0 a 3,7] |
| E2 | 40,25 [34,81 a 45,68] | 235,64 [204,59 a 266,70] | −45,50 [−50,46 a −40,55] | 17,48 [15,55 a 19,42] | 6,0 [2,8 a 12,5] |
| E3 | 40,79 [35,63 a 45,95] | 284,19 [253,42 a 314,97] | 3,05 [−0,73 a 6,82] | 21,82 [20,10 a 23,53] | 2,0 [0,6 a 7,0] |
| E4 | 46,56 [40,58 a 52,53] | 276,19 [246,42 a 305,96] | −4,96 [−10,37 a 0,46] | 21,24 [19,58 a 22,91] | 1,0 [0,2 a 5,4] |
| E5 | 37,56 [32,62 a 42,50] | 239,68 [208,36 a 271,01] | −41,46 [−46,47 a −36,45] | 17,79 [15,86 a 19,73] | 5,0 [2,2 a 11,2] |
| E6 | 18,61 [14,49 a 22,73] | 302,67 [272,07 a 333,26] | 21,52 [15,57 a 27,46] | 23,42 [21,72 a 25,12] | 1,0 [0,2 a 5,4] |

El margen medio de E6 supera a E0 en **15.619 CLP/día** por servicio activo (IC **10.521 a 20.717**) y **21.519 CLP/día** por permanencia (IC **15.575 a 27.463**). En E3, los IC de ambos cambios de margen incluyen cero y sigue siendo candidata a validación. En la carga de 0,50×, el cumplimiento llega a 74 % y el margen medio de permanencia baja a **−28.409 CLP/día aproximadamente**, con 61 % de días negativos. Esa carga también implica una demanda de entrada diferente. [Comparación económica](../figures/07_comparacion_economica.png) · [Economía por réplica](../results/replicas.csv) · [Diferencias e intervalos](../results/diferencias_pareadas_vs_E0.csv)

### Costo máximo incremental por mejora

El umbral se calcula por pareja como `margen de mejora − margen de E0 + implementación incremental ya imputada`. La base económica disponible para implementar incluye diferencias de materiales y horas extra. La implementación total incluye el cuarto sueldo donde corresponde y los costos de calidad o agenda. El sueldo y los cargos ya están dentro del margen y el subtotal se usa solo para recuperar el máximo presupuesto antes de perder la ganancia esperada. Un valor medio negativo indica que los cambios simulados no sostienen un cargo incremental positivo frente a E0. Cifras en miles de CLP/día.

| Mejora | Costo incremental incluido | Umbral activo | Umbral por permanencia |
| --- | ---: | ---: | ---: |
| E2 | 48,00 | 1,97 [−2,29 a 6,22] | 2,50 [−2,46 a 7,45] |
| E3 | 5,00 | 7,07 [3,93 a 10,21] | 8,05 [4,27 a 11,82] |
| E4 | 3,00 | −1,75 [−6,21 a 2,70] | −1,96 [−7,37 a 3,46] |
| E5 | 53,00 | 10,19 [5,84 a 14,54] | 11,54 [6,53 a 16,55] |
| E6 | 3,00 | 18,62 [13,52 a 23,72] | 24,52 [18,57 a 30,46] |

E6 tiene un umbral medio de **18,62 mil CLP/día en activo** y **24,52 mil CLP/día en permanencia** frente al presupuesto de agenda de **3,00 mil CLP/día**. Los umbrales describen el escenario simulado. Un presupuesto real debe considerar los costos omitidos y la aceptación de citas. [Umbrales por mejora y política](../results/umbral_mejoras.csv)

### Sensibilidad presupuestaria

Se recalcularon ingresos y costos sobre las mismas 1.300 jornadas. Cada variación se aplica por separado. El ajuste de precios multiplica ingresos, el laboral multiplica personal regular y la tarifa de servicio extra de la política pertinente, y el de materiales multiplica tanto material inicial como material de retorno. Se mantienen los cargos de operación y de implementación. En miles de CLP/día, los siguientes márgenes representan E0, E3 y E6. El CSV contiene las 13 configuraciones, ambas políticas, las seis variaciones y el caso de referencia, con margen, cambio pareado, margen porcentual, frecuencia negativa e IC.

| Cambio por separado | E0 activo | E0 permanencia | E3 activo | E3 permanencia | E6 activo | E6 permanencia |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Presupuesto base | 290,83 [260,21 a 321,44] | 281,15 [250,80 a 311,50] | 292,90 [261,89 a 323,91] | 284,19 [253,42 a 314,97] | 306,44 [275,61 a 337,27] | 302,67 [272,07 a 333,26] |
| Precios −10 % | 171,26 [146,49 a 196,02] | 161,58 [137,04 a 186,11] | 173,33 [148,20 a 198,46] | 164,62 [139,70 a 189,55] | 186,87 [161,94 a 211,81] | 183,10 [158,38 a 207,81] |
| Precios +10 % | 410,40 [373,89 a 446,90] | 400,72 [364,50 a 436,93] | 412,47 [375,55 a 449,38] | 403,76 [367,10 a 440,43] | 426,01 [389,27 a 462,76] | 422,24 [385,73 a 458,74] |
| Labor −20 % | 348,73 [317,65 a 379,81] | 340,99 [310,14 a 371,84] | 350,31 [318,88 a 381,74] | 343,35 [312,13 a 374,58] | 360,41 [329,13 a 391,69] | 357,39 [326,31 a 388,47] |
| Labor +20 % | 232,92 [202,74 a 263,09] | 221,30 [191,42 a 251,19] | 235,48 [204,87 a 266,09] | 225,04 [194,68 a 255,39] | 252,48 [222,09 a 282,87] | 247,94 [217,82 a 278,07] |
| Materiales −20 % | 393,89 [358,07 a 429,71] | 384,21 [348,69 a 419,74] | 395,04 [358,82 a 431,25] | 386,34 [350,38 a 422,30] | 409,73 [373,67 a 445,79] | 405,95 [370,14 a 441,77] |
| Materiales +20 % | 187,76 [162,28 a 213,24] | 178,08 [152,82 a 203,34] | 190,75 [164,89 a 216,61] | 182,05 [156,40 a 207,71] | 203,16 [177,50 a 228,82] | 199,38 [173,94 a 224,82] |

En E0, mover precios ±10 % cambia el margen medio en ±119,57 mil CLP/día y materiales ±20 % lo cambia en ±103,07 mil. E6 mantiene un margen medio superior a E0 en los seis cambios por separado, con diferencia mínima de **11,68 mil CLP/día en activo** y **16,40 mil en permanencia**, ambas cuando baja 20 % el costo laboral. Como la cohorte de ambos escenarios tiene el mismo ingreso por pareja, un cambio común de precio afecta los márgenes absolutos sin alterar su diferencia. Estos cálculos mantienen fijas las llegadas y la ejecución. La sensibilidad no estima elasticidad de demanda ni efectos simultáneos de cambios de insumos. [Sensibilidad completa](../results/sensibilidad_economica.csv)

## Recomendación, límites y defensa

**Probar E6 con un piloto** si el objetivo prioritario es cerrar a tiempo con la demanda actual. Medir aceptación y asistencia a citas por categoría, precisión de clasificación, espera durante el turno, entregas dentro de jornada, minutos de presencia remunerada y costo de agenda. Evaluar con las mismas dos metas y conservar 90 % como aspiración. La espera y permanencia aumentan bajo E6. Si la prioridad cambia a tiempo que el cliente pasa en el sistema, E2 y E5 acortan su permanencia a un costo mayor con el presupuesto actual. E3 queda como alternativa de menor compromiso fijo cuya reducción de retrabajos merece validación.

Las entradas, tiempos, retornos y tarifas requieren datos de terreno. El modelo carece de inasistencia, rechazo de horarios, clasificación imperfecta, turnos parciales, pausas y arrastre de órdenes al día siguiente. El presupuesto no incluye una inversión incremental en el cuarto puesto ni mide el valor comercial de evitar entregas tardías. El pago por permanencia es una hipótesis y el recargo una aproximación. Los intervalos describen incertidumbre de simulación con supuestos fijos. La prueba de carga de horizonte finito permite discutir saturación observada y un límite específico de metas. Un análisis de estabilidad de largo plazo requeriría definir la operación y las llegadas continuas.

| Punto para la defensa | Material |
| --- | --- |
| Caracterización de entradas y por qué simular | Ventanas y tasas Poisson, parámetros de servicio y rutas de retorno de este documento. Explicar arranque vacío, mezcla de clases, realimentación y cierre. [Modelo y ventanas](modelo.md) |
| Cuello de botella del caso base | Espera por visita y utilización en turno, medidas distintas. [Espera E0](../figures/01_espera_estaciones.png) · [Utilización E0](../figures/02_utilizacion_estaciones.png) |
| Capacidad y saturación | Comparar pendientes, vaciado, respuesta y throughput. [Respuesta](../figures/03_respuesta_carga.png) · [Vaciado](../figures/04_pendientes_carga.png) · [Throughput](../figures/05_throughput_carga.png) |
| Antes y después de E6 | Mostrar diferencias con idéntica población de entrada. Presentar conjuntamente menos vaciado y más espera. [Mejoras](../figures/06_escenarios_mejora.png) · [IC pareados](../results/diferencias_pareadas_vs_E0.csv) |
| Metas medibles | Distinguir medias de cumplimiento diario y mostrar la distancia al 90 %. [Metas](../figures/08_cumplimiento_metas.png) |
| Factibilidad | Mostrar ambas políticas, los costos incrementales y el efecto de precios, trabajo y materiales. [Economía](../figures/07_comparacion_economica.png) · [Umbrales](../results/umbral_mejoras.csv) · [Sensibilidad](../results/sensibilidad_economica.csv) |

## Verificación y versión anterior

Pasaron las **16 pruebas automatizadas**. Se cotejaron los campos operacionales históricos contra la revisión Git `082fdf1767e1e9121b7543dfb41622a5b09bc366` en 1.200 filas globales y 4.800 filas de estación de E0 a E5, además de sus agregados y diferencias existentes. Los campos comparables coinciden exactamente y los gráficos 01–05 conservan sus bytes. Se comprobó la igualdad de población E0/E6 por clase y réplica, y la reconciliación del costo activo, la permanencia, los márgenes y la sensibilidad sobre los CSV finales. La corrida exporta 1.300 filas globales y 5.200 filas por estación. Para recuperar un resultado anterior, por ejemplo, ejecutar `git show 082fdf1:results/resumen.csv`. [Instrucciones de ejecución](../README.md) · [Pruebas](../tests/test_simulation.py) · [Manifiesto](../results/configuracion_ejecutada.json)

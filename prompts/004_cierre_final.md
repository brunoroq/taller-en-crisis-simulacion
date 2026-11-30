# Fase 4 — Ajuste económico y escenario final de mejora

El proyecto Taller en Crisis está implementado, auditado y consolidado. Esta será la última iteración funcional antes de preparar la presentación académica.

No rediseñar la arquitectura ni agregar funcionalidades fuera del alcance solicitado.

## 1. Contexto

El profesor enfatizó en clases la importancia de:

- Caracterizar las entradas del sistema.
- Justificar el uso de simulación.
- Definir criterios medibles de éxito.
- Comparar el desempeño antes y después de las mejoras.
- Considerar la factibilidad económica.
- Presentar gráficamente los resultados.

Se mantendrá el modelo de taller automotriz convencional, independiente del videojuego que inspiró su nombre.

## 2. Ajuste de parámetros económicos

Actualizar los precios y costos variables en la configuración:

| Categoría | Precio CLP | Materiales CLP |
|---|---:|---:|
| Neumáticos | 35000 | 12000 |
| Electricidad | 70000 | 28000 |
| Mecánica general | 120000 | 55000 |

Interpretar los valores como montos netos de IVA para mantener una base económica consistente.

Mantener los costos laborales diarios existentes:

- Recepción: 30000 CLP.
- Diagnóstico: 43000 CLP.
- Mecánico: 48000 CLP por trabajador.
- Control de calidad: 38000 CLP.

Interpretarlos como costos laborales totales presupuestados para la empresa, no remuneraciones líquidas.

Actualizar los gastos operacionales a 100000 CLP diarios, equivalentes a un presupuesto mensual de 2200000 CLP para 22 jornadas:

- Arriendo: 1200000.
- Servicios básicos: 250000.
- Herramientas y depreciación: 350000.
- Administración, seguros y otros: 400000.

Mantener inicialmente la fracción de materiales adicionales por retrabajo.

Documentar todos estos valores como supuestos económicos ilustrativos y no como datos empíricos de un taller real.

## 3. Horas extraordinarias

Revisar el modelo de costos posteriores al cierre.

Mantener los minutos-persona de servicio activo como indicador operacional.

Incorporar una evaluación económica alternativa en la que cada trabajador permanece remunerado desde el cierre hasta finalizar su última tarea de la jornada, incluyendo esperas intermedias.

Si un trabajador no realiza tareas posteriores al cierre, asumir que no incurre en costo extraordinario.

Explicar las limitaciones de ambas políticas.

Utilizar como referencia presupuestaria un recargo del 50% sobre el costo laboral horario ordinario. No presentar esta aproximación como un cálculo legal exacto de remuneraciones.

## 4. Nuevo escenario E6: programación de citas

Agregar E6, manteniendo:

- Configuración de servidores [1, 1, 3, 1].
- Distribuciones de servicio originales.
- Probabilidad de retrabajo original del 5%.
- Disciplina FIFO.
- Jornada regular de 480 minutos.
- Demanda diaria esperada de 16 vehículos.
- Proporciones originales por categoría.

Modificar exclusivamente las llegadas:

- Neumáticos: ventana de 0 a 480 minutos, 5,6 llegadas esperadas.
- Electricidad: ventana de 0 a 390 minutos, 4,8 llegadas esperadas.
- Mecánica general: ventana de 0 a 300 minutos, 5,6 llegadas esperadas.

Implementar llegadas Poisson independientes por clase, uniformes dentro de sus ventanas, conservando la demanda esperada por categoría.

No eliminar clientes ni reducir la demanda esperada para mejorar artificialmente los resultados.

Documentar que se trata de una aproximación a una política de citas, suponiendo aceptación de horarios y clasificación preliminar de la reparación.

Utilizar un costo administrativo incremental de 3000 CLP diarios como supuesto inicial de implementación.

Mantener E0 a E5 sin cambios operacionales.

## 5. Criterios de éxito

Mantener:

- Hasta 120 minutos de vaciado después del cierre.
- Hasta 25% de vehículos pendientes al cierre.

Reportar adicionalmente el porcentaje de jornadas que cumplen ambas metas simultáneamente.

Utilizar un 90% de cumplimiento como meta aspiracional propuesta, no como requisito académico ni estándar industrial.

Si ningún escenario alcanza dicha meta, informarlo explícitamente.

No modificar los criterios después de observar los resultados para favorecer un escenario.

## 6. Evaluación económica

Para todos los escenarios, reportar:

- Ingresos.
- Costos variables.
- Costos de retrabajos.
- Costos laborales.
- Gastos operacionales.
- Costos extraordinarios.
- Costos de implementación de mejoras.
- Margen operacional estimado.
- Diferencia de margen frente a E0.
- Intervalos de confianza del 95%.
- Margen porcentual.
- Proporción de jornadas con margen negativo.

Incluir un análisis sencillo de sensibilidad económica, utilizando los registros existentes cuando sea posible:

- Precios de servicios: ±10%.
- Costos laborales: ±20%.
- Costos de materiales: ±20%.

No confundir margen operacional estimado con utilidad líquida.

Calcular el costo máximo incremental que podría soportar cada mejora antes de perder su beneficio económico esperado.

## 7. Experimentos y validación

Ejecutar nuevamente los experimentos con 100 réplicas por configuración y semillas reproducibles.

Conservar los resultados anteriores en una versión identificable mediante Git o un respaldo documentado.

Verificar que los cambios exclusivamente económicos no alteren los indicadores operacionales de E0 a E5.

Mantener las pruebas existentes y agregar pruebas para:

- Conservación de la demanda esperada por categoría en E6.
- Respeto de las ventanas de llegada.
- Correcta asignación de clases.
- Cálculo económico actualizado.
- Política alternativa de remuneración posterior al cierre.

Si es posible, utilizar números aleatorios comunes para comparar E6 con E0, conservando los mismos vehículos por réplica y modificando únicamente sus horarios mediante una transformación válida de las llegadas.

Si esto no es compatible con la implementación, documentar las limitaciones del pareamiento y utilizar un método estadístico apropiado.

## 8. Entregables finales

Actualizar los CSV, gráficos, README y documentación académica.

Agregar un gráfico de cumplimiento simultáneo de metas por escenario.

Actualizar la comparación económica para incorporar E6.

Crear docs/cierre_final.md con:

- Configuración definitiva.
- Tabla completa de parámetros.
- Indicadores globales y por estación.
- Comparación de escenarios.
- Resultados económicos.
- Análisis de sensibilidad.
- Recomendación final basada en resultados.
- Limitaciones y supuestos.
- Material necesario para defender el trabajo.

Guardar este prompt en prompts/004_cierre_final.md.

No generar todavía el PowerPoint.

No inventar fuentes ni resultados. No asumir que E6 será la mejor alternativa.

Ejecutar el proyecto, verificar las pruebas y presentar los resultados reales obtenidos.
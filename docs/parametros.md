# Parámetros y supuestos

Todos los valores operacionales y económicos son supuestos iniciales. El proyecto modela un taller convencional hipotético. Los valores se centralizan en [`src/config.py`](../src/config.py) y quedan registrados para cada corrida en [`results/configuracion_ejecutada.json`](../results/configuracion_ejecutada.json).

## Demanda y servicios

| Horario | Tasa supuesta (veh/h) | Demanda esperada |
| --- | ---: | ---: |
| 09:00–11:00 | 3,0 | 6 |
| 11:00–15:00 | 1,5 | 6 |
| 15:00–17:00 | 2,0 | 4 |
| Jornada de 8 horas | 2,0 en promedio | 16 |

El perfil representa una concentración de ingresos a primera hora, una baja al mediodía y un repunte hacia el final. Cada período tiene una tasa por hora. Multiplicar todas las tasas preserva la forma del perfil en la prueba de carga. La alternativa uniforme usa `16 / 8 = 2` veh/h durante toda la jornada.

| Operación | Clase o mezcla de llegadas | Triangular (mín., moda, máx.) | Media (min) |
| --- | --- | --- | ---: |
| Recepción | Todas | (3, 5, 7) | 5 |
| Diagnóstico | Todas | (10, 15, 20) | 15 |
| Reparación | Neumáticos, 35 % | (15, 30, 45) | 30 |
| Reparación | Sistema eléctrico, 30 % | (30, 60, 90) | 60 |
| Reparación | Mecánica general, 35 % | (60, 90, 150) | 100 |
| Control de calidad | Todas | (5, 10, 15) | 10 |

Los mínimos representan trabajos rutinarios de baja complejidad y las modas se usan como tiempos típicos. Recepción y control tienen rangos acotados por tratarse de registro y verificaciones. El diagnóstico dura más por la inspección previa. La reparación de neumáticos tiene menor duración y dispersión que la eléctrica o mecánica. La mecánica general admite una cola derecha más larga para representar desmontajes y ajustes variables. La mezcla propone una fracción ligeramente mayor de neumáticos y mecánica general. Las proporciones, los rangos y las modas requieren datos del taller para calibrarse.

Se supone que cada control falla de manera independiente con probabilidad de 5 % en el escenario base y 2 % en E3/E5. El número medio de visitas a reparación y calidad por vehículo es `1/(1 − p)`. En el retrabajo se vuelve a muestrear la misma triangular de reparación de la clase. Es una simplificación que puede sobreestimar el tiempo de una corrección menor o subestimar fallas complejas.

E6 transforma el mismo calendario por clase de E0 a procesos Poisson homogéneos e independientes dentro de sus ventanas. Neumáticos conserva 5,6 vehículos esperados hasta el minuto 480 (0,700 veh/h), electricidad 4,8 hasta el 390 (0,738 veh/h) y mecánica general 5,6 hasta el 300 (1,120 veh/h). El total esperado se mantiene en 16. La agenda supone aceptación de la cita y conocimiento preliminar de la clase. La red, dotación, FIFO, tiempos y probabilidad de retorno permanecen como E0. [Transformación](modelo.md)

## Economía ilustrativa en CLP

| Categoría | Precio por trabajo | Costo variable por primera reparación |
| --- | ---: | ---: |
| Neumáticos | 35.000 | 12.000 |
| Sistema eléctrico | 70.000 | 28.000 |
| Mecánica general | 120.000 | 55.000 |

Precios y materiales se expresan como montos netos de IVA. El personal representa costo laboral total presupuestado de la empresa.

| Estación | Costo por persona y jornada | Costo extra presupuestario por hora-persona |
| --- | ---: | ---: |
| Recepción | 30.000 | 5.625 |
| Diagnóstico | 43.000 | 8.062,50 |
| Reparación | 48.000 | 9.000 |
| Control de calidad | 38.000 | 7.125 |

- El presupuesto fijo mensual suma 2.200.000 CLP. Incluye arriendo de 1.200.000, servicios básicos de 250.000, herramientas y depreciación de 350.000 y administración, seguros y otros de 400.000. Dividido en 22 jornadas, da **100.000 CLP/día**.
- E3 y E5 imputan 5.000 CLP/día de mejora de calidad. E4 y E6 imputan 3.000 CLP/día de agenda. E2 y E5 agregan 48.000 CLP/día de costo laboral regular por un mecánico. La habilitación incremental del puesto requiere validación.
- Cada vehículo genera un ingreso al ser entregado, asignado al día en que ingresó aunque se entregue en el vaciado. Cada visita de retrabajo agrega materiales valorizados al 35 % del costo variable de la clase, sin cobro adicional al cliente.
- La tarifa extra presupuestaria es `1,50 × costo laboral diario / 8` para ambos métodos. El criterio activo cuenta solo minutos-persona en servicio después del cierre. El criterio de permanencia remunera desde el cierre hasta el fin de la última visita del trabajador, con cero si no trabaja después del cierre. El primero omite espera pagada y el segundo asume que todo trabajador con labor posterior permanece disponible desde el cierre. El recargo es una aproximación presupuestaria.
- El margen operacional estimado es ingresos menos materiales iniciales y de retrabajo, costo laboral, operación, mejoras y costo extra según política. El presupuesto fijo incorpora la partida ilustrativa de herramientas y depreciación. La validación requiere precios, costos, turnos efectivos y política de pago del taller. [Reconciliación y sensibilidad](cierre_final.md)

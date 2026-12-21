# Intercambio de datos de RCVision v1.0

Propuesta de interfaces entre componentes. El [esquema](eventos.schema.json) valida cada elemento de la lista `events` del [ejemplo](ejemplos.json). Las órdenes de control se describen en el [documento 01](../docs/RCVision_01_Especificacion_tecnica.md). El transporte y las rutas de red se decidirán al implementar el prototipo.

## Lectura del ejemplo sintético

1. Dos fuentes detectan el mismo coche a 3,2 s. Las medidas de imagen se expresan como pares de píxeles. La geometría del circuito y la calibración real se guardarán por separado.
2. Una muestra global `trk1` referencia ambas observaciones. Las coordenadas físicas son pares [x, y] en el plano en metros. Se reserva una versión posterior para coordenadas volumétricas. Una medida desconocida usa `null` donde se permite.
3. Una decisión interior de 18 ± 1 mm acredita 15 puntos. Un resumen numérico externo de la pasada completa el ejemplo aritmético R1. Las muestras ilustran el formato y no contienen una reconstrucción completa de la pasada.
4. Dos segmentos con distintos inicios permiten encontrar el evento en ambos medios mediante PTS. Los identificadores son opacos y se resuelven en el catálogo, nunca como rutas proporcionadas por un worker. No hay ficheros de vídeo reales en la muestra.
5. Se confirma la nota de 85,0 para la trayectoria. El módulo futuro confirma, revoca y corrige el piloto. La nota permanece sin cambios.

## Invariantes de consumo

- Identificar la pasada por sesión, tanda y pasada. Usar `event_id` para deduplicar y `revision` para cambios de la misma entidad. Un conflicto de contenido para el mismo identificador se aísla.
- Interpretar los intervalos como [inicio, fin). En ZoneEvent, `t_us` representa el instante relevante dentro del intervalo. En MediaSegment representa el cierre. En IdentityLink representa la emisión de la revisión. El vínculo surte efecto en el intervalo indicado.
- Conservar los tiempos de captura al retransmitir. Una diferencia de llegada no debe desplazar el coche en pista. No tomar mediciones sin incertidumbre acotada como prueba de un clipping.
- Una muestra predicha puede conservar la trayectoria durante una oclusión. Un veredicto decidido exige observación válida de la misma trayectoria. Una revisión sin evidencia concluyente mantiene `total` o `points` a null.
- El consumidor de identidad aplica la mayor revisión de cada `link_id`. Rechaza dos asignaciones confirmadas incompatibles que se solapen. El realizador recibe solo etiquetas públicas autorizadas y URI temporales de lectura.
- El esquema es estricto sobre los seis tipos conocidos. Un consumidor opcional enruta antes de validar y omite tipos futuros desconocidos. Un nuevo campo opcional conserva compatibilidad. Un cambio de unidades o significado requiere versión mayor.

## Comprobación documental

Con Python 3.10 o posterior y el paquete `jsonschema` 4.18 o posterior, ejecutar desde la raíz del repositorio:

```sh
python pruebas/validar.py
```

La prueba recorre los ejemplos, los rechazos deliberados, la aritmética R1, la conversión temporal de dos fuentes y los identificadores de la matriz. No reproduce vídeos, ni certifica una cámara o la integración del programa. La aplicación Windows no depende de este script.

# RCVision. Funciones y criterios de cierre

RCVision, aceptación, borrador 0.1 del 21 de diciembre de 2026.

**Objetivo de la primera versión.** Un operador instala la misma aplicación en uno o varios PC con Windows, configura un circuito nuevo y puntúa una tanda de drift RC en directo. Al terminar obtiene una única nota explicable por coche o un motivo de revisión. No tiene que volver a procesar el vídeo.

## 1. Qué significa terminar el proyecto

| Entrega|Qué debe funcionar|Condición de cierre |
|---|---|---|
| Prototipo|Seguir un coche sin marcadores, medir orientación, validar un clipping y entregar su parcial al salir de la zona.|Demostración repetible a velocidad real con una cámara oblicua y un coche sin preparar. |
| Núcleo V1|Operación individual y distribuida, cámaras IP y USB, circuitos portátiles, grabación central, arbitraje y exportación.|Superar los casos V1 de la matriz, ensayos de pista y fallo, y pruebas de contratos con módulos ausentes. |
| Identidad|Asociar coche y piloto sin perder el historial ni cambiar la nota. Resolver conflictos y cambios de piloto.|Superar X01 a X03 con el núcleo publicado. |
| Realización|Seleccionar planos, recuperar incidentes y producir vídeo sincronizado con datos de arbitraje.|Superar X04 a X06 con el núcleo publicado. |
| Proyecto completo|Integrar las tres entregas, distribuir el instalador y entregar guías y evidencias reproducibles.|V1, ambas ampliaciones y prueba conjunta X07 aprobadas sobre la versión candidata. |

### Cómo interpretar las pruebas

Los requisitos operativos proceden del alcance de RCVision. La división de entregas, el perfil de puntuación y los umbrales de ensayo son propuestas para aprobación antes de homologar. Ninguna cifra constituye un resultado de pista. El anexo CSV empieza con todos los casos sin ejecutar.

El documento 01 describe las decisiones de implementación. La entrega de documentos o la validación de los esquemas no acredita que el programa, los equipos ni las cámaras hayan superado estas pruebas.

**Resumen de alcance.** Se proponen 33 casos de aceptación del núcleo y 7 casos de ampliación y cierre conjunto. Una función opcional en una sesión, como grabar vídeo, sí debe poder activarse y probarse en la versión que la ofrece.


## 2. Flujo de trabajo del operador

La sesión empieza con la elección del modo y termina con un resumen de notas, revisiones y archivos pendientes. Todas las operaciones ordinarias se hacen desde la interfaz de Windows, sin consola, servidores de terceros ni conexión a Internet.

| ID|Prueba operativa|Criterio y evidencia exigida |
|---|---|---|
| A01|Instalar en un Windows x64 limpio y desconectar Internet.|Una única instalación permite abrir los tres modos y ejecutar una sesión local. Registrar versión, controlador y configuración. |
| A02|Abrir el modo individual sin otros equipos.|Capturar, puntuar, archivar y consultar una pasada. Guardar resultado e índice sin servicios externos. |
| A03|Iniciar dos workers y buscar desde el coordinador.|Seleccionar solo uno. El otro no aporta datos. Con descubrimiento bloqueado, añadir el autorizado por IP. Conservar registro de alta. |
| A04|Incorporar un equipo incompatible o sin invitación válida.|Rechazar el alta y mostrar causa y solución. Verificar que no puede emitir mediciones ni consultar vídeos. |
| A05|Asignar una IP al coordinador y otra al portátil. Añadir USB al portátil.|Ambos procesan simultáneamente. El operador ve equipo, FPS, retraso y carga por fuente. Conservar diagnóstico de la tanda. |
| A06|Cerrar y reabrir una sesión con otro equipo como coordinador.|Los permisos anteriores caducan. Ningún mensaje previo entra en la sesión nueva. Guardar registro de revocación. |
| A07|Cerrar una tanda de varias pasadas e iniciar otra.|Separar resultados por tanda y pasada. Aplicar la regla de agregación elegida y mostrar el motivo de cualquier exclusión. |

### Pantallas necesarias

El menú debe dar acceso a sesiones, equipos, cámaras, circuitos, calibración, reglamentos, seguimiento, resultados, grabaciones y diagnóstico. El operador puede armar o detener una tanda y señalar un incidente. El juez autorizado resuelve revisiones dejando motivo e historial.

**Estados visibles.** Preparación, lista, en curso, cerrando y finalizada o interrumpida. El estado del resultado y el de cada grabación se muestran por separado.

La regla propuesta para una tanda con varias pasadas es tomar la mejor nota confirmada. Si una revisión pendiente puede alterar la clasificación, el resultado agregado seguirá provisional. Una tanda sin pasada evaluable queda sin nota.


## 3. Cámaras, instalación y seguimiento

El montaje admite vistas frontales, laterales, oblicuas o cenitales. Se debe demostrar al menos un circuito completo sin vista cenital y sin colocar pegatinas. El operador puede marcar referencias naturales y aportar mediciones de distancias.

| ID|Prueba de campo|Criterio y evidencia exigida |
|---|---|---|
| B01|Descubrir una IP por ONVIF y añadir otra por RTSP manual.|Abrir flujos de prueba H.264 y H.265. Verificar FPS efectivos, retardo y recuperación al reconectar. Registrar modelo y firmware. |
| B02|Enumerar una cámara USB local y una de un worker.|Ver y asignar ambas desde el coordinador. La fuente remota conserva el equipo físico de captura y su hora corregida. |
| B03|Probar una entrada panorámica y una deportiva.|Documentar la matriz de compatibilidad. Verificar panorámica 2:1 de prueba y una webcam USB física. Señalar modelos no validados y funciones limitadas. |
| B04|Crear dos circuitos y cambiar el montaje de uno.|Recuperar el trazado guardado sin arrastrar calibraciones obsoletas. Repetir sin reentrenar y sin modificar los coches. |
| B05|Dibujar salida, meta, límites, clipping, transiciones, zonas y sentido.|Guardar y versionar cada elemento en coordenadas comunes. Reabrir y contrastar con puntos físicos independientes. |
| B06|Desplazar una cámara y ocultar otro sector.|Alertar y suspender la medición afectada. Indicar en el mapa qué se mide, qué solo se sigue y dónde falta cobertura. Revalidar antes de puntuar. |
| B07|Seguir un coche de una vista a otra y dos coches al cruzarse.|Conservar los identificadores temporales y una sola trayectoria por coche. Toda ambigüedad decisiva va a revisión. Adjuntar secuencia anotada. |
| B08|Provocar trompo, detención y pérdida de visión.|Distinguir maniobra observada de dato desconocido. Mostrar morro, centro, trasera, rumbo, trayectoria y calidad en pantalla. |

El ensayo de dos coches comprueba continuidad y separación de puntuaciones. La victoria en una batalla y la responsabilidad de un contacto quedan sujetas a un reglamento específico y revisión humana.

Para una cámara 360° con salida de vídeo limitada, la ficha debe indicar qué modo funcionó realmente en Windows. Solo se anunciará compatibilidad con un modelo tras verificar su entrada en directo, su estabilidad y su resolución útil.


## 4. Reglamento y ejemplo de cálculo

El juez selecciona una versión del reglamento antes de armar la tanda. Cada sector define sentido, tramo puntuable, punto del coche, ángulo válido, tolerancias y peso. Se pueden usar una línea dibujada o una pasada de referencia validada. Los cambios posteriores generan otra versión.

### Perfil de prueba R1 sobre 100 puntos

| Categoría|Regla para el ejemplo|Resultado |
|---|---|---|
| Trazada, 40|Interior de 15 puntos a 18 mm, exterior de 15 cubierto al 80 % y trazada de 10 cumplida al 90 %.|15 + 12 + 9 = 36 |
| Ángulo, 30|El 80 % de distancia en la banda objetivo vale 20 sobre 25. El 60 % de estabilidad aporta 3 sobre 5.|20 + 3 = 23 |
| Estilo, 30|Una iniciación válida de 5, dos transiciones válidas de dos por 10 en total, 80 % de continuidad sobre 10 y 5 de fluidez.|5 + 10 + 8 + 5 = 28 |
| Penalización|Una salida parcial confirmada de 2 puntos que no se ha computado en otra categoría.|−2 |
| Total|Acotar a 0 y 100. Redondear al final a una décima, con mitades hacia arriba.|85,0 puntos |

### Condiciones del ejemplo

Interior con derrape válido y avance correcto. Hasta 20 mm inclusive recibe 15 puntos, más de 20 y hasta 50 mm recibe 8 y por encima recibe 0. Si la distancia medida es 18 ± 4 mm, se cruza el corte de 20 mm y el resultado queda en revisión. El ejemplo de 85,0 presupone 18 ± 1 mm.

La estabilidad mide la fracción de recorrido dentro de la tolerancia de oscilación. La continuidad mide distancia en derrape sobre recorrido exigido. La fluidez pierde un punto por cada corrección adicional confirmada, hasta agotar cinco. Las transiciones previstas quedan excluidas de correcciones.

**Decisiones del organizador.** Fijar antes de competir la velocidad mínima, bandas y duraciones, tolerancia lateral, reinicios, contactos, trompos y salidas. R1 es un ejemplo de aritmética. Sus valores no constituyen un reglamento deportivo oficial.

**Validación de estilo.** Contrastar las maniobras con dos jueces independientes en 30 pasadas reservadas. Resolver desacuerdos antes de comparar. Para C04 se propone un error absoluto medio de hasta 3 puntos sobre 30 en estilo. Registrar los casos discrepantes.


## 5. Validación del arbitraje y del archivo

Los resultados pueden estar en curso, confirmados, en revisión o invalidados por una causa deportiva documentada. La incertidumbre del sistema no debe generar una penalización.

| ID|Prueba|Criterio y evidencia exigida |
|---|---|---|
| C01|Ejecutar el caso R1 del apartado 4 y repetir sus mensajes.|El desglose es 36, 23 y 28, con 2 de descuento. Resultado 85,0. Cero recompensas o incidencias duplicadas. |
| C02|Probar clipping a ambos lados de los cortes y con incertidumbre.|Demostrar 15, 8 y 0 puntos en casos inequívocos. Para 18 ± 4 mm emitir revisión con intervalo y evidencia. |
| C03|Probar exterior, marcha atrás, pausa y oscilación en la zona.|El avance repetido no aumenta la cobertura. Entrar recto o por el sentido incorrecto sigue la regla configurada. Guardar el cálculo. |
| C04|Comparar una transición prevista, una corrección y una pérdida de drift.|Registrar fases, duración y criterio aplicado. Un mismo incidente no genera una segunda sanción por reenvío ni por doble regla. |
| C05|Cambiar pesos y recalcular sin abrir los vídeos.|Generar revisión nueva desde los datos disponibles. Mantener el original. Si falta una métrica, declarar el recálculo no disponible. |
| C06|Ensayar grabación continua, por tanda, por evento y desactivada.|Verificar en el coordinador archivos por cámara, ventanas de evento y marcas de tiempo. La nota es idéntica para una misma secuencia de mediciones. |
| C07|Cortar la transferencia del worker y restablecerla.|Se reanuda por segmento. Cero duplicados. Verificar integridad antes de borrar temporales. Si falta un tramo, señalarlo en el índice. |
| C08|Llenar la cuota de vídeo y simular fallo de escritura del diario.|Separar vídeo incompleto de fallo de arbitraje. Sin diario fiable no se confirma la nota. Conservar alertas y recuperación. |
| C09|Exportar y revisar una tanda desde el coordinador.|Incluir en CSV o JSON los parciales, incidencias, notas, revisiones y referencias al vídeo si existe. Sin rutas privadas ni claves. |

### Evidencia mínima por resultado

Identificar la pasada, el coche temporal, la regla, el sector, el instante y las muestras que justifican la decisión. Un juez debe poder reconstruir la nota desde la exportación numérica. El vídeo facilita la revisión cuando está activado.


## 6. Pruebas que autorizan el cierre de V1

**Protocolo propuesto.** Fijar primero el perfil de aceptación por escrito. Usar dos circuitos, dos carrocerías y al menos 30 pasadas por circuito. Incluir ángulos oblicuos, cambios de luz, cruces y oclusiones. Reservar un circuito fuera del entrenamiento. Probar en individual y con dos PC. Guardar versión, inventario, referencia y resultados de cada ejecución.

| ID|Ensayo|Umbral inicial propuesto y evidencia |
|---|---|---|
| D01|Comparar con puntos y poses medidos de forma independiente.|Por sector habilitado, percentil 95 del error de posición ≤ 20 mm y de deriva ≤ 5°. En cortes más finos exigir además incertidumbre compatible con cada decisión. |
| D02|Etiquetar 100 pasos por clipping, con aciertos y fallos equilibrados.|Al menos 95 decisiones correctas sobre 100, contando revisiones fuera de los aciertos. Cero fallos técnicos penalizados. Ensayar aparte diez casos ambiguos que deben ir a revisión. |
| D03|Medir tiempo de seguimiento útil y asociación de dos coches.|Al menos 98 % del tiempo puntuable con muestra válida por pasada normal. Cero intercambios de coche que alteren un resultado confirmado. |
| D04|Medir desde cruce físico de meta hasta nota visible, con grabación.|Objetivo de percentil 95 ≤ 1 s y máximo 2 s en pasadas normales. Revisiones visibles en ≤ 2 s. Sin releer vídeos. Guardar traza y reloj de referencia. |
| D05|Mantener 60 min con dos IP a 1080p30 y una USB a 1080p30, repartidas en dos PC.|Sin bloqueo ni crecimiento sostenido de cola. Percentil 95 de antigüedad de muestras ≤ 500 ms por fuente. Registrar pérdidas, temperaturas y disco. Repetir al cambiar el perfil. |
| D06|Perder un worker, reiniciar coordinador y repetir eventos fuera de orden.|Reasignar solo si es viable. Cero resultados inventados o duplicados. Registrar huecos, interrupción y revisión tras recuperación. |

La referencia usa puntos de control excluidos del ajuste y vídeo independiente anotado con tiempos conocidos. Calcular el percentil 95 por rango más próximo y publicar también máximo, tamaño de muestra y descartes justificados. Conservar resultados separados por montaje.

Medir D01 con al menos 20 referencias por zona y dirección de marcha conocida. Para D04 cronometrar el extremo a extremo con una referencia externa que registre el cruce y la pantalla. Las pruebas deliberadas de fallo se informan aparte para evitar que oculten el rendimiento normal.


## 7. Ampliaciones y cierre del proyecto completo

### Pruebas de los módulos futuros

| ID|Función y escenario|Condición de aceptación |
|---|---|---|
| X01|Asociar por dorsal, selección manual o aspecto del coche.|Registrar origen y confianza. Un dorsal repetido o dudoso exige confirmación. Sin asignación se mantiene el identificador de pista. |
| X02|Cambiar de piloto entre tandas y corregir una asignación errónea.|La consulta histórica devuelve el piloto vigente en cada intervalo. Se conserva quién corrigió y por qué. La nota permanece intacta. |
| X03|Interrumpir el módulo de identidad durante la tanda.|El núcleo continúa y permite asignar después. La vista pública usa el alias autorizado o el identificador anónimo. |
| X04|Seleccionar planos automáticamente y reproducir un clipping desde dos cámaras.|El cambio sigue al coche y respeta visibilidad y continuidad. El evento coincide con la referencia dentro de un fotograma de cada fuente validada. |
| X05|Generar vídeo limpio y con datos, repetición y recorte panorámico.|Exportar una tanda horizontal y un resumen vertical. Comprobar notas y tiempos. Una cámara ausente se sustituye o queda indicada. |
| X06|Retransmitir a una salida local y simular saturación o caída del realizador.|La realización se puede detener o reconectar sin cambiar la nota ni incumplir D04. Se respeta la selección de identidad pública. |
| X07|Repetir una jornada de prueba con las tres entregas integradas.|Repetir A01 a E03 y X01 a X06, sobre la misma compilación candidata. Adjuntar informe conjunto, vídeo y acta de aprobación. |

### Pruebas que sí forman parte de V1

Antes de cerrar V1, un consumidor simulado debe poder leer cada evento, ubicar el clipping en un segmento y añadir o revocar una asociación sintética. Desconectar ambos consumidores no altera la puntuación. El apartado 8 registra estas verificaciones como E01 y E02.

La publicación en plataformas externas, la elección de un proveedor de streaming y las reglas de desempate de batallas requieren decisiones propias. El cierre del núcleo no depende de ellas.

**Orden de integración.** La realización debe admitir coches anónimos. La identidad debe funcionar sin grabación. X07 comprobará además un cambio de piloto entre tandas, un recorte desde dos cámaras y la desconexión del consumidor de emisión.


## 8. Acta de aceptación y plan de entrega

### Orden de ejecución recomendado

| Hito|Trabajo|Evidencia para avanzar |
|---|---|---|
| H1|Un coche, una vista oblicua, un clipping.|Pasada a velocidad real, puntos medidos y primer parcial comprobable. |
| H2|Calibración portátil, varios ángulos y reglas.|Resultados de B04 a B08 y C01 a C05 en dos montajes. |
| H3|Dos PC, IP y USB, coordinación y grabación.|Sesión repetible, fallo recuperado y carga sostenida. Completar A, B, C y D. |
| H4|Distribuir V1 con contratos probados.|Completar el bloque E y firmar el acta de V1. |
| H5|Identidad y realización, en paralelo tras estabilizar contratos.|Completar el bloque X y repetir la aceptación integrada. |

### Comprobaciones finales de V1

| ID|Prueba|Condición y evidencia |
|---|---|---|
| E01|Consumir eventos v1 con módulos simulados, duplicados y un tipo desconocido.|Validar ejemplos y rechazos del anexo. Localizar PTS 108 000, vincular y revocar piloto sin modificar Score. Adjuntar registro de integración real. |
| E02|Desconectar ambos consumidores y repetir una tanda.|El mismo conjunto de mediciones produce los mismos parciales y tiempos deportivos. D04 se mantiene. Conservar comparativa. |
| E03|Entregar a un operador ajeno al desarrollo el instalador y las guías.|Completa instalación, calibración, tanda, revisión y exportación sin consola ni ayuda del desarrollador. Adjuntar acta, versiones y limitaciones. |

### Regla de cierre

Registrar versión, fecha, perfil acordado, equipos, responsable, evidencia por caso e incidencias. Todo caso del alcance debe constar como aprobado. Un caso sin ejecutar, sin evidencia o fallido impide el cierre. Los cambios de alcance se aprueban y versionan antes de repetir la prueba.

Bloquean la firma la pérdida silenciosa de datos, la atribución errónea, la penalización por fallo técnico y los defectos críticos o graves abiertos. El responsable técnico y el organizador documentan aceptación o rechazo. Una corrección obliga a repetir las pruebas afectadas y la integración final.

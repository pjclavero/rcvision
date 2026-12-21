# RCVision. Especificación técnica y contratos

RCVision, arquitectura, borrador 0.1 del 21 de diciembre de 2026.

**Decisión de diseño.** Una aplicación Windows debe medir el paso de coches RC por un circuito y entregar una puntuación al terminar la tanda. El resultado se calcula durante la marcha. Funciona sin Internet, sin dorsales, sin pegatinas y sin exigir cámaras cenitales.

Este borrador define las responsabilidades de los módulos y sus datos de intercambio. El documento 02 fija las funciones y las pruebas de cierre. Las tecnologías y cifras de rendimiento propuestas deberán validarse con los equipos y cámaras disponibles.

## 1. Límites de la primera versión

| Componente|Responsabilidad|Salida verificable |
|---|---|---|
| Captura|Recibir vídeo IP y USB, fecharlo y detectar pérdidas. Separar análisis y grabación.|Fotogramas identificados y segmentos recuperables. |
| Visión local|Estimar contorno, morro y trasera por cámara, con indicación de visibilidad.|Observaciones en píxeles y confianza por punto. |
| Coordinación|Sincronizar vistas y construir una trayectoria común por coche.|Posición en pista, orientación y error estimado. |
| Arbitraje|Aplicar la versión del reglamento activa al salir. Registrar cómo se obtiene cada nota.|Parciales, incidencias y resultado con revisión. |
| Archivo|Conservar en el coordinador las mediciones, la configuración y todo vídeo solicitado.|Índice de la tanda, ficheros y estado de integridad. |

### Qué queda preparado desde el primer día

El futuro módulo de identidad podrá asignar coche y piloto a una trayectoria anónima. El de realización podrá localizar cada evento en varias grabaciones o recibirlo durante la tanda. El núcleo finalizará la puntuación aunque ambos estén ausentes, desconectados o retrasados.

**Unidad de trabajo.** Una sesión agrupa equipos, cámaras y tandas. Una tanda contiene una o varias pasadas. Cada pasada tiene salida, meta y resultado propios. Para una tanda de una pasada, ambos cierres coinciden. El operador selecciona la regla de agregación antes de armar la tanda.

### Dependencias de desarrollo

Fijar primero el reloj y los identificadores. Después se pueden desarrollar en paralelo la visión por cámara, el almacenamiento y las reglas con entradas simuladas. El primer ensayo físico debe comprobar el error en un clipping antes de ampliar el número de cámaras.


## 2. Aplicación Windows y reparto de trabajo

Un instalador x64 incluye la interfaz, el coordinador y el proceso de análisis. El menú permite cambiar de modo tras cerrar o abandonar la sesión. En individual se ejecutan localmente los mismos contratos de datos y el mismo motor de reglas.

| Modo|Qué ejecuta|Cómo termina |
|---|---|---|
| Individual|Captura, análisis, arbitraje, interfaz y grabación en un PC.|Cierra la tanda, verifica archivos y presenta el resumen. |
| Coordinador|Gestiona la sesión. Puede analizar con su GPU y asignar fuentes a otros equipos.|Publica la nota y libera equipos al cerrar la sesión. Informa de archivos pendientes. |
| Worker|Anuncia disponibilidad, expone sus cámaras USB y acepta encargos de un coordinador.|Cesa el análisis al vencer la sesión. Conserva solo fragmentos pendientes de entrega. |

### Alta y asignación durante una sesión

El coordinador ofrece «Buscar equipos» con [DNS-SD de Windows](https://learn.microsoft.com/en-us/windows/win32/api/windns/nf-windns-dnsservicebrowse) y «Añadir por IP». El operador selecciona los equipos. Se verifica la invitación con un código de un solo uso y se negocian versiones, capacidades, modelo de IA y permiso temporal. El descubrimiento por sí solo no autoriza el acceso.

Se propone [gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) sobre TLS para órdenes y mediciones. Cada encargo lleva sesión, cámara, equipo, generación y vencimiento. Solo la generación vigente puede publicar para una cámara. El coordinador descarta mensajes tardíos de un encargo revocado.

### Pila propuesta para el prototipo

Interfaz en C# con [WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/overview/), vídeo con [GStreamer para Windows](https://gstreamer.freedesktop.org/documentation/installing/on-windows.html), geometría con OpenCV e inferencia con [ONNX Runtime](https://onnxruntime.ai/docs/install/) y aceleración NVIDIA si está disponible. Antes de distribuir, verificar licencias, redistribución, controladores y versiones compatibles en un Windows limpio.

El instalador incluirá lo necesario para operar sin consola, Docker ni WSL. El coordinador almacenará el catálogo localmente. La administración web remota y la integración con otros servicios de S9 quedan como ampliaciones.

**Reparto de carga.** Medir el rendimiento con los perfiles reales. Proponer un reparto automático y permitir que el operador lo corrija. Un cambio durante la tanda conserva el reloj, pero requiere una nueva generación de encargo y comprobar la continuidad de la trayectoria.


## 3. Cámaras y circuito portátil

Las cámaras IP PoE de tipo Dahua son la fuente principal. El operador podrá descubrir dispositivos compatibles, elegir perfil y probar una dirección RTSP manual. El programa mostrará resolución, FPS observados, códec, retardo, estabilidad y procedencia de la hora.

| Entrada|Ruta de captura|Comprobación de alta |
|---|---|---|
| IP|Descubrimiento ONVIF y recepción RTSP. Probar H.264 y H.265 en los perfiles disponibles.|Comparar nitidez en movimiento y cadencia. Detectar cambios de perfil. |
| USB local o remoto|Abrir desde el equipo conectado por UVC o el controlador del fabricante. Admitir capturadoras compatibles.|Enumerar los modos que Windows ofrece y confirmar señal estable. |
| Panorámica|Conservar la proyección original. Corregir lente y asociar cada vista virtual con su cámara física.|Validar costuras, resolución útil y orientación fija. Evitar triangulación entre recortes de una sola lente. |
| Archivo|Reproducir con sus tiempos a velocidad real por el mismo motor de análisis.|Comparar resultados en una sola pasada, sin acelerar la entrada. |

### Compatibilidad que debe comprobarse

[ONVIF Profile T](https://www.onvif.org/profiles/profile-t/) contempla H.264 y H.265. La [Dahua IPC-HDBW5442R-ASE S3](https://previous.dahuasecurity.com/es/products/All-Products/Network-Cameras/WizMind-5-Series/S-Series/4MP/IPC-HDBW5442R-ASE=S3) especifica hasta 25/30 fps a 2688 × 1520 y 50/60 fps a 1080p. Son perfiles alternativos para ensayar. La capacidad cambia según modelo, configuración y flujos simultáneos.

[Windows admite captura UVC](https://learn.microsoft.com/en-us/windows/win32/medfound/audio-video-capture-in-media-foundation). La [GoPro HERO13 Black](https://gopro.com/es/mx/shop/cameras/buy/hero13black/CHDHX-131-master.html?option-id=CHDRB-134-master&tab=tech-specs) declara hasta 1080p30 en modo webcam. [Insta360 documenta la X4 con OBS](https://onlinemanual.insta360.com/x4/en-us/camera/appuse/obs) a 2880 × 1440 y 30 fps en modo panorámico. La captura directa, la latencia y la precisión de ambos modelos requieren ensayo físico.

**Regla de uso.** Una fuente puede servir para grabar, para mantener el seguimiento o para medir una zona concreta. Solo el último permiso la habilita para decidir un clipping.

### Perfil de cámara

Guardar un identificador estable, origen, equipo de captura, perfil de vídeo, resolución, frecuencia, modelo de lente, revisiones de calibración y sectores que puede medir. Si cambia un parámetro óptico durante la tanda se invalida el permiso métrico hasta repetir el control.


## 4. Geometría y sincronización

### Del píxel a la pista

El plano del circuito usa metros, con origen y eje +X definidos sobre el plano por el operador. +Y queda a la izquierda de +X y +Z apunta hacia arriba. La imagen usa píxeles desde la esquina superior izquierda, con el eje vertical hacia abajo. Se guarda la transformación y su revisión por cámara, resolución, óptica y montaje.

Primero se corrige la distorsión. Para una pista plana, seleccionar cuatro o más correspondencias bien repartidas, sin tres alineadas en el conjunto mínimo, con coordenadas reales conocidas. Reservar puntos independientes para validar. Una sola distancia aporta escala, pero deja indeterminada la perspectiva de una vista oblicua.

La [homografía del suelo](https://docs.opencv.org/4.13.0/d9/dab/tutorial_homography.html) sirve para puntos sobre ese plano. Para paragolpes elevados se usarán puntos de apoyo, un modelo geométrico validado o triangulación entre vistas distintas y sincronizadas. Con desniveles, dividir en planos o validar una reconstrucción 3D. Si falta evidencia, limitar la zona a seguimiento.

### Reloj común

| Campo o prueba|Regla de interpretación |
|---|---|
| t_us|Microsegundos enteros desde el inicio de sesión en un reloj monotónico común. Registrar por separado la fecha UTC de inicio. |
| clock_error_us|Cota estimada del error temporal. Registrar si la fuente usa captura sincronizada, reloj corregido o recepción. Reestimar deriva con eventos visibles compartidos. |
| Ejemplo a 20 km/h|Un desfase de 10 ms corresponde a 5,56 cm de avance. Una cámara a 30 fps recibe imágenes separadas unos 18,5 cm a esa velocidad. |
| Presupuesto de error|Combinar conservadoramente error de posición, interpolación y velocidad por incertidumbre temporal. Si el intervalo cruza un límite de puntos, solicitar revisión. |

### Cuándo repetir la calibración

Al mover una cámara, variar el zoom o detectar deriva, se suspende su uso métrico. Se vuelve a validar el sector con referencias independientes. Una pegatina puede facilitar la comprobación. La prueba de cierre exige un montaje sin ellas.

**Orden de magnitud.** Si el error temporal consume por sí solo 20 mm a 20 km/h, el desfase ronda 3,6 ms. Esta referencia sirve para decidir cuándo separar dos vistas. Sincronizar los relojes de los PC no asegura que los sensores expongan a la vez.


## 5. Seguimiento y decisión de arbitraje

Cada equipo detecta puntos del vehículo, su visibilidad y su trayectoria local. El coordinador ordena por instante de captura, asocia observaciones compatibles por posición, orientación y continuidad, y emite una sola muestra global. La asociación conserva qué cámaras y fotogramas aportaron evidencia.

### Cómo se calcula el derrape

El rumbo del coche se obtiene del vector trasera–morro y la dirección de desplazamiento de la velocidad filtrada del centro. Ambos se expresan en grados antihorarios desde +X. La deriva con signo es rumbo menos dirección, normalizada al intervalo [−180°, 180°). El reglamento asigna el sentido válido por curva.

Con velocidad inferior al mínimo del perfil, morro ambiguo o movimiento oculto, marcar la deriva como indeterminada. Se permite predecir para mantener el seguimiento. Una predicción aislada no demuestra un paso ni un fallo.

| Métrica|Operación que el reglamento debe concretar |
|---|---|
| Clipping interior|Mínimo de distancia entre la parte delantera válida y la referencia durante un paso en el sentido correcto. Examinar el barrido entre muestras fiables. |
| Zona exterior|Proyectar la trasera sobre el eje longitudinal de la zona. Acumular la unión de intervalos válidos y dividir por la longitud objetivo. Limitar a 100 %. |
| Trazada y ángulo|Medir desviación lateral respecto a la línea y permanencia dentro de la banda angular por distancia recorrida. Excluir las transiciones previstas según el perfil. |
| Estilo observable|Separar iniciación, estabilidad, correcciones y continuidad. Usar umbrales de duración e histéresis para evitar contar ruido como maniobra. |

### Cierre de la pasada

Una ventana breve admite muestras desordenadas. Al cruzar meta se vacía hasta el límite configurado y se consolidan los acumuladores. Al vencer el plazo, se publica resultado confirmado o estado de revisión con motivo. Los mensajes posteriores quedan para auditoría. Una corrección crea una nueva revisión.

En el documento 02 se muestra una puntuación reproducible y se distinguen los fallos deportivos de las pérdidas de visión.

**Varios coches.** Ante dos asociaciones plausibles, mantener hipótesis separadas. Unir las trayectorias solo al resolver la continuidad. Registrar de forma explícita los tramos duplicados, descartados o inciertos para que una oclusión nunca sume dos veces.


## 6. Contrato de eventos y compatibilidad

El anexo incluye un esquema JSON 2020-12 para cada evento, ejemplos de intercambio y pruebas. Es una propuesta de contrato lógico v1.0, utilizable también si el transporte interno emplea Protobuf. El coordinador mantiene un diario y un cursor para recuperar eventos sin volver a analizar el vídeo.

| Campos comunes|Significado y alcance |
|---|---|
| schema, type, event_id|Versión mayor y menor, clase de mensaje e ID único e inmutable. Un reenvío conserva el ID. Igual ID con otro contenido es un conflicto. |
| session_id, heat_id, run_id|Sesión de red, tanda y pasada. El esquema del anexo abarca eventos de pasada. El control de sesión usa las órdenes descritas debajo. |
| producer_id, seq, t_us|Origen, secuencia creciente por productor y sesión, e instante del hecho. Cada reinicio genera un producer_id nuevo. La secuencia no sustituye al reloj. |
| revision, payload|Revisión positiva por entidad y contenido tipado. Toda modificación genera otro evento. Los consumidores deduplican por event_id. |

### Órdenes del coordinador

| Operación lógica|Entrada y resultado |
|---|---|
| Join y Capabilities|Invitación temporal, versión y nodo. Devuelve concesión de sesión e inventario de fuentes, GPU, formatos y modelos. |
| Assign y Heartbeat|Cámara, generación, perfil y período de vigencia. Devuelve aceptación, estado de reloj, FPS, cola y errores. |
| Arm, Start y Finish|Identificadores, instante previsto y revisiones congeladas. Devuelve acuse o fallo explícito. Repetir la orden no duplica tandas. |
| Subscribe y Leave|Filtrar por sesión, tipo y cursor. Al salir se revocan permisos y se informa de tramos pendientes. |

Las órdenes llevan request_id y plazo. Errores previstos incluyen versión incompatible, sesión caducada, fuente ocupada y calibración inválida. Una versión mayor incompatible se rechaza al conectar. Una menor solo añade campos opcionales. Se preservan campos desconocidos al retransmitir y se omiten tipos desconocidos en consumidores opcionales.

**Registro de ejecución.** Al armar, guardar las revisiones del trazado, montaje, reglas y modelo, el perfil de entrada, la compilación, los participantes técnicos y el origen del reloj. Un cambio de reglas posterior produce un cálculo separado con enlace al resultado original.


## 7. Datos reservados para identidad y realización

Cada objeto tiene una clave propia. La cámara origina una observación local, el coordinador asigna track_id a la trayectoria dentro de una pasada y el juez usa (run_id, track_id) para puntuar. Con varios coches en una misma pasada, cada trayectoria conserva su resultado.

| Evento|Productor y consumidor|Datos y finalidad |
|---|---|---|
| Observation|Worker o equipo local hacia fusión|Cámara, generación, fotograma, puntos en píxeles, reloj y calibración. |
| TrackSample|Fusión hacia juez y consumidores|Morro, centro y trasera en metros, rumbo, deriva, error, estado y referencias de origen. |
| ZoneEvent|Juez hacia registro y realización|Intervalo, zona, tipo, medición, unidad, confianza de decisión y puntos parciales. |
| Score|Juez hacia interfaz y clasificación|Estado, desglose, regla, revisión y causas de revisión. Una nota confirmada conserva su evidencia. |
| MediaSegment|Archivo hacia catálogo y realización|Cámara, intervalo común, marcas del medio, proyección, recurso e integridad. |
| IdentityLink|Identidad futura hacia catálogo|Trayectoria, vehículo, piloto, intervalo, método, estado y revisión. |

### Identidad de vehículo y piloto

vehicle_id identifica el coche registrado. driver_id identifica a la persona. Un dorsal es una pista de identificación dentro del evento. Puede cambiar, repetirse o leerse mal. El catálogo admite propuesta, confirmación y revocación. Una propuesta nunca publica un nombre como confirmado.

El par coche–piloto se vincula por intervalo [inicio, fin). Si coinciden dos confirmaciones incompatibles, bloquear la publicación del nombre hasta resolver el conflicto. Un cambio de piloto entre tandas conserva el historial. El motor de puntuación jamás necesita datos personales.

**Prueba de independencia.** Sustituir el piloto confirmado, repetir el mensaje y desconectar el módulo. Deben conservarse el identificador de la pasada, los puntos y todos los tiempos originales.

**Acceso para realización.** Exponer consultas de solo lectura por intervalo y una suscripción con cola limitada para previsualización, trayectorias e incidencias. Si un consumidor se retrasa, reanuda por cursor sin retener la cola del juez.


## 8. Archivo central y realización futura

El coordinador conserva una carpeta por sesión y tanda. El índice relaciona pasadas, cámaras, segmentos, revisiones y huecos. Se conservan las fuentes por separado, sin rótulos incrustados. La edición y la emisión pública se incorporarán en otra fase.

### Dos recorridos de captura

Cuando la IP es accesible y admite el caudal, el coordinador puede conservar el flujo comprimido y el worker analizarlo. Si el dispositivo limita clientes, se abre una sola captura y se distribuye. El vídeo grabado y el analizado deben compartir la referencia temporal aunque usen perfiles distintos.

Con USB, el equipo conectado envía mediciones y segmentos por colas independientes. Se propone [separar las ramas de GStreamer](https://gstreamer.freedesktop.org/documentation/coreelements/tee.html) y [cerrar fragmentos de forma asíncrona](https://gstreamer.freedesktop.org/documentation/multifile/splitmuxsink.html). El coordinador verifica longitud e integridad, confirma el segmento y lo incorpora al índice. El worker libera su copia temporal solo después del acuse.

| Situación|Respuesta visible y registrada |
|---|---|
| Corte de red|Limitar la cola temporal, reanudar por segment_id y declarar cualquier hueco. Al alcanzar la cuota, advertir y mantener el análisis si es posible. |
| Disco lleno|Advertir antes de grabar. Marcar archivo incompleto, sin falsear el resultado. Si falla el diario de arbitraje, bloquear la confirmación de notas. |
| Fin de sesión|Distinguir resultado disponible y archivo completo. Si queda una transferencia, mostrar su origen y permitir reanudarla con autorización limitada a esos segmentos. |

### Cómo recuperar un plano

El realizador consultará el índice por cámara e intervalo y recibirá únicamente recursos autorizados. Para una velocidad de reloj constante, PTS = pts0 + (t_us − start_us) × timescale / 1 000 000. Una discontinuidad de reloj abre otro segmento. El índice debe conservar los tiempos reales de presentación.

Ejemplo sintético del anexo. Un clipping a 3,2 s en un archivo que empieza a 2 s con 90 000 unidades/s y pts0 igual a cero cae en PTS 108 000. Si falta una vista, el realizador podrá elegir otra. En modo sin vídeo, la nota sigue disponible.

**Estados del archivo.** Desactivado, grabando, pendiente de transferencia, completo o incompleto. Se acepta «completo» únicamente cuando coinciden todos los tramos solicitados con sus intervalos e integridad comprobada. Un fotograma perdido se documenta como hueco.


## 9. Operación, capacidad y recuperación

### Equipos de referencia para ensayar

| Equipo|Datos declarados|Papel inicial propuesto |
|---|---|---|
| Sobremesa|Core i7, 80 GB RAM, RTX 3060, NVMe de 1 TB.|Coordinación, archivo e inferencia local. |
| Portátil|Ryzen 5, 16 GB RAM, RTX 3050, NVMe.|Worker con fuentes IP o USB. Ensayar conectado a corriente. |
| Otro PC|Hardware detectado al entrar.|Puede sustituir al coordinador entre sesiones o asumir cámaras. |

Registrar modelo exacto, VRAM real, versión de controlador y temperatura sostenida. Las dos GPU ejecutan cargas independientes. Se asignan cámaras después de medir la capacidad de cada equipo, reservando margen para la interfaz y la escritura.

### Presupuesto de tráfico y espacio

Seis flujos de 15 Mb/s suman 90 Mb/s, equivalentes a 11,25 MB/s y 40,5 GB por hora, en unidades decimales. Ocho horas requieren unos 324 GB antes de márgenes. Si cada cámara alimenta dos clientes, el tráfico de salida puede duplicarse. Contabilizar además USB reenviado, previsualizaciones, reintentos y datos de seguimiento.

Para reservar disco, multiplicar la suma de tasas máximas en Mb/s por las horas previstas y por 0,45. Añadir margen configurable y comparar con el espacio libre. Las mediciones y el control tienen prioridad. El programa indica qué fuente provoca retraso.

### Recuperación y control de acceso

Si cae un worker, reasignar solo fuentes accesibles y validadas. Una USB desconectada requiere recuperar el equipo físico. Si cae el coordinador, detener la confirmación de resultados, restaurar el diario y dejar la tanda interrumpida en revisión. No se presupone conmutación automática del coordinador.

Restringir el descubrimiento a la interfaz de la sesión. Proteger credenciales de cámara en Windows, ocultarlas en registros y excluirlas de las exportaciones. Validar identificadores, cuotas y rutas de los segmentos. Separar permisos de operador, revisión y lectura. El futuro realizador solo recibe la identidad pública autorizada.

**Mantenimiento.** Un informe de diagnóstico exportable debe omitir credenciales, nombres de equipo y datos personales, e incluir compilación, perfiles, desviación de reloj, descartes por cámara y tiempos de cola. Conservar configuración al actualizar y ensayar la recuperación.

# RCVision

Sistema portátil para seguir y puntuar coches de drift RC en tiempo real en circuitos distintos, sin exigir cámaras cenitales, pegatinas ni identificación previa del piloto.

**Estado al 21 de diciembre de 2026.** Diseño v0.1. Este repositorio contiene la especificación, contratos de datos propuestos y pruebas documentales. El software de pista y las pruebas de aceptación siguen pendientes.

## Documentación

| Documento | Lectura en GitHub | Word editable |
|---|---|---|
| 01. Arquitectura, cámaras, geometría, sincronización y contratos | [Especificación técnica](docs/RCVision_01_Especificacion_tecnica.md) | [Documento 01](docs/RCVision_01_Especificacion_tecnica.docx) |
| 02. Capacidades, funciones, puntuación y criterios de cierre | [Funciones y cierre](docs/RCVision_02_Funciones_y_cierre.md) | [Documento 02](docs/RCVision_02_Funciones_y_cierre.docx) |

## Alcance del núcleo

Una misma aplicación para Windows funciona en modo individual, coordinador o worker. El coordinador selecciona los equipos para cada sesión y puede aportar su GPU. Las cámaras IP PoE y USB producen mediciones con un reloj común. La puntuación se acumula durante la pasada. Si una medición es dudosa, la interfaz señala la revisión y conserva la evidencia. La grabación centralizada sigue su propio ciclo.

```mermaid
flowchart TD
    IP["Cámaras IP"] --> V["Visión local o distribuida"]
    USB["USB de cada PC"] --> V
    V --> F["Fusión y seguimiento"]
    V --> M["Archivo central de vídeo"]
    F --> J["Juez en tiempo real"]
    J --> S["Resultados por trayectoria"]
    F -.-> I["Identidad futura"]
    I -.-> P["Clasificación por piloto"]
    S -.-> P
    M -.-> R["Realización futura"]
    J -.-> R
```

## Plan y evidencias

1. **Primera demostración.** Una vista oblicua, un coche sin preparar y un clipping. Medir el error y entregar el parcial al abandonar la zona.
2. **Cierre del núcleo.** Aprobar 33 casos de los bloques A a E. La sesión debe poder terminar con los módulos opcionales apagados.
3. **Cierre completo.** Aprobar los siete casos X de identificación, realización e integración y repetir la aceptación del núcleo sobre la misma compilación.

La [matriz de 40 pruebas](pruebas/matriz_aceptacion.csv) registra el estado y la evidencia. Usar el [acta de aceptación](pruebas/acta.md) para cada entrega. Los umbrales y el reglamento R1 son propuestas que deben acordarse antes de la validación.

## Contratos de integración

Consultar la [guía de eventos v1](contratos/README.md), el [esquema](contratos/eventos.schema.json) y los [ejemplos sintéticos](contratos/ejemplos.json). La [comprobación documental](pruebas/validar.py) verifica las muestras y la coherencia de la matriz. No sustituye a la validación en pista.

Mantener las versiones Markdown y Word en la misma revisión. No publicar grabaciones de participantes, datos personales, rutas locales, claves de cámara ni diagnósticos sin anonimizar en este repositorio público.

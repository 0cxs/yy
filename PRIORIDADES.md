# Registro de las 50 prioridades

Fecha: 11 de noviembre de 2026. Versión: 1.8.0.

Estado: las 50 prioridades tienen implementación o comprobación terminada. Las pruebas de integración con el juego y la aceptación real de UAC quedan expresamente fuera de los resultados comprobados. No se modificó la configuración personal durante las pruebas: se utilizó almacenamiento aislado.

| Nº | Prioridad | Resultado y evidencia |
|---|---|---|
| 1 | Reversiones de la cola | Respeta A→B→A, doble pulsación y reversiones durante envío. Pruebas Node. |
| 2 | Edición numérica | El foco conserva el texto; eventos en vez de refresco periódico. Prueba en Edge. |
| 3 | Perfiles y estado global | Parámetros de perfil separados; activación temporal no persistida. Prueba Python. |
| 4 | Operaciones y ediciones | Guardado previo y bloqueo temporal de controles. Flujo único de operaciones. |
| 5 | Puerto antes del monitor | Reserva previa y salida limpia si está ocupado. Prueba Python con fallo simulado. |
| 6 | Limpieza y parada | Liberación protegida, cierre de captura, parada cooperativa y contexto de pulsación conservado. Revisión y pruebas de cierre. |
| 7 | Espera real del guardado | Promesa compartida hasta vaciar la cola. Prueba JavaScript. |
| 8 | Revisiones y conflictos | Revisión del servidor e If-Match; escritura obsoleta rechazada. Prueba de dos clientes. |
| 9 | Parches mínimos | Cada control envía su campo y dependencias numéricas necesarias. |
| 10 | Errores de escritura | Propagación de fallos en perfiles y operaciones; respuesta explícita. Prueba de disco fallido. |
| 11 | Aplicado frente a persistido | Respuesta y estado visual diferenciados; reintento conserva la revisión actual. |
| 12 | Preservar archivo dañado | Copia única previa; bloqueo si no se puede preservar. Dos pruebas de recuperación. |
| 13 | Validar documento | Versión, colección, metadatos, perfiles y números finitos. Pruebas de entradas inválidas. |
| 14 | Reintento y salida | Botones de reintento/recarga y aviso de cierre con cambios pendientes. |
| 15 | Errores por origen | Canales separados para interfaz, conexión, almacenamiento y monitor. |
| 16 | Estado desconectado | Distingue desconexión, hilo detenido y datos obsoletos. Prueba Edge de corte de red. |
| 17 | Operaciones identificadas | ID, nombre, estado, resultado, error y tiempos por operación; historial limitado. |
| 18 | Exclusión de operaciones | Calibración, alineación, adopción y prueba comparten gestor. Prueba de exclusión. |
| 19 | Fin real de calibración | Señal de procesamiento completado, propagación del fallo y timeout. |
| 20 | Tono del preset | Restablecimiento de colors[].hue_w. Prueba Python. |
| 21 | Identidad de perfiles | ID estable independiente del nombre y preset base explícito; migración de metadatos. |
| 22 | Renombrar/eliminar | Gestión de copias, protección de presets y retorno al preset base. Prueba completa en Edge. |
| 23 | Recorrido F7 | Presets y copias en orden estable. |
| 24 | Perfil visible | Nombre y selección proceden de la configuración confirmada. Prueba de nombres largos. |
| 25 | Reglas adaptables | Sustituidas reglas contradictorias; navegación disponible en ventana pequeña. Cinco pruebas de layout. |
| 26 | Graphite Pro | Hoja de estilos propia, títulos, paneles y barra de estado. Capturas inspeccionadas. |
| 27 | Unidades | Valores con px, ms, %, grados y fotogramas. |
| 28 | Color seleccionado | Sincroniza hexadecimal, tono y selección después de guardar. |
| 29 | Gestión de colores | Activación, eliminación, mínimo de una muestra y máximo de ocho. |
| 30 | Diagnóstico | Advertencias secundarias accesibles en desplegable; aviso de recuperación conservado. |
| 31 | Controles decorativos | Eliminados minimizar/cerrar/apariencia sin implementación. |
| 32 | Accesibilidad | Botón nativo para avanzado, etiquetas, foco, avisos y enlace de salto. Prueba de teclado. |
| 33 | Métricas | Ciclos/s, solicitudes, eventos y desvío en px con descripción de alcance. |
| 34 | Progreso y cancelación | Estado de operación y cancelación cooperativa; cancelación no espera el bloqueo de la operación. Prueba Python. |
| 35 | Módulos Python | API, monitor, perfiles, configuración, procesamiento, Windows y ciclo de vida separados. Prueba de dependencias globales. |
| 36 | JavaScript legible | Cliente HTTP, cola, previsualización e interfaz separados; formato Prettier comprobado. |
| 37 | Cliente HTTP local | apiRequest no modifica fetch global; restringe origen/ruta y aplica timeout. |
| 38 | Temporizadores de campos | No quedan setInterval; sincronización por eventos comprobada. |
| 39 | Código sustituido | Eliminados fondos ocultos, adornos y construcción redundante de argumentos. |
| 40 | Hilos acumulados | Eliminados JOB_THREADS y bloqueo antiguo; gestor acotado. |
| 41 | Esquema central | Versión, valores y límites comunes para servidor e interfaz; render comprobado. |
| 42 | Cierre y relanzamiento | Nueva instancia espera al padre; renovación de token. Coordinación probada con mocks, UAC real no ejecutado. |
| 43 | Supervisor | Diagnóstico persistente, no duplica hilos bloqueados, reinicios acotados y recuperación tras 60 s saludables. |
| 44 | Pruebas JavaScript | Siete pruebas superadas sobre la cola y flujo real de guardado. |
| 45 | Concurrencia | Cuatro pruebas superadas: revisiones, campos paralelos, perfil obsoleto y operaciones excluyentes. |
| 46 | Recuperación/cierre | Siete pruebas superadas, incluyendo copia fallida, puerto, padre y cancelación sin bloqueo. |
| 47 | Validación visual | Nueve pruebas Edge superadas; capturas de escritorio/pequeña/150 % inspeccionadas. Corregido SVG no accionable por teclado. |
| 48 | Recursos de tests | Respuestas cerradas, estado restaurado y regresiones adaptadas a IDs estables. Sin ResourceWarning previo. |
| 49 | Versiones verificadas | requirements-lock.txt, package-lock.json y VALIDATION_ENVIRONMENT.json. |
| 50 | Documentación | README actualizado con arranque, arquitectura, recuperación, pruebas, evidencias y límites de la validación. |

## Resultado final

- 22 pruebas Python superadas.
- 7 pruebas JavaScript superadas.
- 9 pruebas de navegador superadas.
- Compilación Python y formato JavaScript/CSS correctos.
- Capturas: `test-results/desktop.png`, `laptop.png`, `small.png`, `scale125.png`, `scale150.png`, `long-name.png`.
- Informe de navegador: `playwright-report/index.html`.

La batería comprueba la aplicación con datos controlados. No demuestra recepción de entradas por el juego ni sustituye una prueba manual del diálogo de permisos de Windows.

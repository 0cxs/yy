# RinoTrigger 3.3.0 · Obsidiana

Versión 3.3.0: Obsidiana Esencial: cabecera unificada, tres columnas abiertas, divisores mínimos y visor de 220 × 220 px. Consulta ENTREGA-3.3.0.txt.

Historial 3.0.0: interfaz organizada en cinco vistas, fábrica sin retardos aleatorios, correcciones del planificador y cancelación de decisiones caducadas. Consulta ENTREGA-3.0.0.txt. El detalle está en [ENTREGA-2.1.txt](ENTREGA-2.1.txt); los informes de prioridades anteriores se conservan como historial.

## Instalar y abrir

Requiere Windows x64 y Python 3.15 x64 disponible como `python`. Extrae el ZIP y ejecuta `instalar.bat`, después `iniciar.bat`. La instalación necesita acceso a las dependencias fijadas en `requirements-lock.txt`.

El programa se instala en `%LOCALAPPDATA%\RinoTrigger\versions\3.3.0`; configuración, copias y registros se conservan en `%LOCALAPPDATA%\RinoTrigger\data`. La configuración existente se conserva y, si instalas desde la carpeta de desarrollo, se copia la configuración local cuando todavía no hay datos instalados. El original no se elimina.

La instalación crea `abrir.ps1`, `revertir.ps1` y `desinstalar.ps1` en `%LOCALAPPDATA%\RinoTrigger`. No solicita administrador por defecto. Cierra la versión anterior antes de abrir la nueva. El puerto habitual es 8080; si lo usa otra aplicación puedes elegir uno diferente:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\RinoTrigger\abrir.ps1" -Port 8081
```

El lanzador abre una instancia propia existente solo cuando su identidad coincide con el descriptor guardado. No termina procesos ajenos. Una carpeta de datos solo admite una instancia aunque se intente usar otro puerto.

## Demostración

```powershell
python launcher.py --demo
```

Abre `http://127.0.0.1:8092`. Usa datos sintéticos y almacenamiento separado; no inicia el monitor ni permite calibración, alineación, prueba de entrada o elevación. La interfaz muestra una franja de demostración.

## Biblioteca y recuperación

La sección Biblioteca permite importar perfiles con previsualización y selección, exportar el perfil activo, buscar por nombre/notas, ordenar y marcar favoritos. Los nombres repetidos se resuelven creando copias; importar no cambia el perfil activo ni activa la aplicación.

Puedes comparar diferencias entre dos perfiles, deshacer/rehacer hasta 30 cambios de parámetros por perfil durante la sesión, crear copias y restaurar configuración o recuperar un perfil como copia independiente. Restaurar crea primero una copia del estado actual; una restauración completa deja la aplicación pausada. Se conservan hasta 20 copias durante 30 días, depuradas al crear una nueva copia.

Los perfiles admiten hasta 100 caracteres en el nombre y hasta 200 registros incluyendo presets. Las notas admiten 1000 caracteres. El archivo de importación está limitado a 1 MB. Los errores de validación aparecen junto al campo cuando el servidor identifica el ajuste.

## Guardado y operaciones

Los cambios se agrupan durante 250 ms. La cola distingue configuración confirmada, borrador y petición en curso. Los conflictos bloquean temporalmente la edición hasta elegir qué conservar o descartar. Recargar limpia también el contexto de perfil del borrador.

Pausar ahora invalida activaciones anteriores mediante una generación. Cancelar una operación solicita una parada cooperativa y no deshace cambios ya aplicados. El historial distingue fase, aplicación y persistencia; conserva hasta 50 registros de resumen sin mensajes de error ni resultados potencialmente sensibles en disco.

Los reintentos de peticiones identificadas recuperan el resultado guardado en memoria para evitar duplicaciones. Esta memoria está limitada a 200 peticiones y no sobrevive a reiniciar el proceso: no garantiza entrega exactamente una vez entre reinicios.

Un archivo de configuración de versión futura queda protegido contra escritura; utiliza la versión que lo creó. Los archivos dañados mantienen una copia previa antes de recuperación parcial. La configuración arranca desactivada.

## Diagnóstico y mantenimiento

Diagnóstico guiado muestra dependencias, ubicación de datos, persistencia y estado del monitor. La exportación de diagnóstico excluye nombres de ventanas y procesos; los mensajes de error son opcionales porque pueden contener rutas.

Para reparar dependencias, ejecuta `reparar.bat` desde la carpeta de la versión instalada. Reinstalar también repara sin sustituir los datos. Para volver a una versión anterior, cierra el programa y ejecuta `revertir.ps1`; verifica que la versión anterior entiende el formato de datos. Para eliminar una versión:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\RinoTrigger\desinstalar.ps1" -Version 2.2.0
```

El script pide confirmación y conserva la carpeta de datos. Las actualizaciones son locales, instalando una nueva distribución; no hay descarga o ejecución automática desde Internet. Firma, alojamiento y publicación externa siguen pendientes de elección.

## Desarrollo y validación

```powershell
python -m pip install -r requirements-dev.txt
npm ci --ignore-scripts
python -m unittest discover -s tests -v
npm test
npm run test:browser
python -m mypy
python -m ruff check rinotrigger operations.py app.py launcher.py demo.py
python tooling/release.py
```

Las pruebas de navegador usan Edge instalado y un servidor aislado en 8091; no inician el juego, captura ni entrada nativa. El flujo `.github/workflows/validate.yml` está preparado para Windows; no se ha ejecutado en un servicio remoto durante esta entrega.

`tooling/release.py` ejecuta las comprobaciones, genera un ZIP determinista con manifiesto de hashes y dependencias, comprueba que dos construcciones coinciden y ejecuta de nuevo las pruebas Python desde una extracción temporal. El paquete excluye configuración personal, registros, entornos virtuales y copias. Es código instalable, no un ejecutable autónomo firmado.

La prueba sostenida de API y persistencia se reproduce con `python tooling/benchmark.py --seconds 300`; admite duraciones entre 1 y 86400 segundos. Sus resultados instrumentados están en `PERFORMANCE.json`. No miden el rendimiento dentro de un juego ni certifican sesiones de varios días.

La revisión usa tipos explícitos en contratos y componentes de ejecución y análisis de los módulos Python; algunas fronteras de datos dinámicos todavía utilizan `Any`. No se ha realizado una prueba real del juego ni aceptado UAC.

La batería de entrega contiene **84 pruebas Python, 8 JavaScript y 29 de navegador**. La construcción repite además las 84 pruebas Python sobre el ZIP extraído. La medición histórica de 2.0 completó 300 segundos y 12.481 consultas con 200 perfiles (PERFORMANCE.json). PERFORMANCE-2.1.json contiene la comprobación de 60 segundos con el nuevo historial.


## Novedades de experiencia 2.1

En «Tu espacio» puedes elegir modo básico o experto, buscar ajustes y consultar ayuda junto a cada control. «Primeros pasos» comprueba el entorno, muestra una demostración sintética y permite preparar otra carpeta con una copia de configuración y perfiles. El cambio de carpeta requiere reiniciar con el comando mostrado; historiales, papelera y espacios permanecen en la carpeta anterior.

El modo de borrador guarda los cambios localmente hasta revisarlos y aplicarlos. Permite descartar o recuperar tras recargar. Los cambios introducidos durante un guardado requieren otra revisión. Si otra ventana modifica el perfil, se conserva la resolución de conflictos. La pausa sigue siendo inmediata.

Los espacios guardan selecciones de perfiles y preferencias visuales; abrir uno importa copias con nombres distintos. El historial conserva hasta 300 cambios (2 MiB aproximados). La papelera permite recuperar hasta 100 perfiles eliminados durante 30 días. Los límites no convierten estos registros en copias permanentes.

Ctrl+K abre la paleta de comandos. Hay tres temas, densidad, texto de 12–20 px, orden de paneles y restauración del aspecto. Preferencias y borradores se conservan en el almacenamiento local del navegador, vinculado al origen y puerto; las notificaciones (hasta 100) duran la sesión de la página. El recorrido guiado puede reabrirse y no activa funciones externas.

«Salud, soporte y actualizaciones» muestra métricas pasivas del proceso y permite exportar exactamente la vista previa de soporte. Excluye configuración y títulos de ventanas; los errores opcionales ocultan rutas de usuario y correos. Comprueba siempre la vista previa antes de compartirla.

La actualización acepta un ZIP local de versión posterior y su SHA-256 esperado. Verifica manifiesto, hashes, formato de datos, familia de Python y rutas de extracción. La huella acredita integridad, no identidad del autor. Tras confirmar, crea una copia y ejecuta el instalador, que puede descargar dependencias. No cierra automáticamente la sesión: muestra un comando de reinicio que conserva la carpeta de datos actual. La demostración no instala paquetes. Se permiten tres paquetes preparados por proceso; puedes descartarlos en la interfaz. Si cierras el proceso, los archivos preparados permanecen en la subcarpeta updates y debes volver a revisar el ZIP para instalarlo.


## Detección y laboratorio 2.2

En Vista en directo activa «Filtrado de color y estabilidad» para el perfil que quieras evaluar. Está desactivado por defecto: la configuración existente se conserva y el diagnóstico permite compararlo primero. El filtro combina muestras HSV estrictas con ampliación local de bordes, componentes conectados, proximidad al centro, coherencia de forma y una puntuación heurística mínima de 65/100. No reconoce semánticamente objetos o enemigos.

Se exigen al menos dos fotogramas coherentes (o el número superior del perfil). La continuidad se reinicia ante pérdida de detección, salto, intervalo superior a 100 ms, pausa o cambio de contexto. El clic pendiente se cancela si desaparece la detección. Se comprueban el mínimo del anillo, la configuración, la pausa y el foco antes de enviar; una pulsación rechazada se registra como fallo y conserva el contexto para liberarla.

El punto propuesto pertenece a la región detectada y se compara con el centro de captura y el centro geométrico en simulación. No desplaza el cursor hacia ese punto. El comportamiento previo de la opción Mover cursor sigue usando el centro de captura.

En «Análisis de detección y laboratorio» puedes cargar 16 imágenes sintéticas, importar un recorte opaco cuadrado de 21–81 píxeles y lado impar, o grabar unos 3 segundos de los recortes de previsualización (máximo 32 fotogramas). La frecuencia de esa grabación es la de la previsualización, aproximadamente 10 Hz, no la frecuencia completa del monitor. Puede omitir sucesos entre muestras; no permite certificar la estabilidad de alta frecuencia del motor.

Etiqueta cada imagen como positiva, negativa o desconocida. Haz clic en el recorte para marcar un punto de referencia y comparar el error de las tres estrategias. Compara los detectores, recorre los fotogramas y exporta el JSON de sesión y el informe. No se envían clics durante la reproducción. La grabación permanece en memoria hasta exportarla; los archivos exportados contienen píxeles de pantalla y configuración del perfil.

VISION-VALIDATION.json contiene métricas sintéticas y tiempos por tamaño, generados con `python tooling/vision_benchmark.py`. La sesión de referencia reproducible está en tests/fixtures/vision-reference.json. La puntuación es una regla de decisión, no una probabilidad calibrada. Un fondo u objeto con el mismo color y geometría puede ser indistinguible: los resultados sintéticos no garantizan precisión en imágenes reales. No se incluyen pruebas dentro del juego ni medición de recepción del clic por otra aplicación.


## Configuración de fábrica 3.0

`factory-config.json` conserva el rojo #ff0002 (tono 359,4°, tolerancia 8°), captura 31 px, saturación mínima 50 % y brillo mínimo 35 %. Los presets tienen reacción, pausa extra, fallo aleatorio, variación y cooldown a cero. La pulsación dura nominalmente 5 ms, sin variación; la liberación se procesa en el siguiente ciclo disponible. No equivale a latencia física cero. El perfil sniper conserva dos fotogramas de validación; el filtrado mejorado también exige al menos dos cuando se activa. El filtrado es opcional por defecto: no se atribuye al banco sintético una calibración universal.

La aplicación arranca pausada, exige foco y no fuerza el foco ni mueve el cursor. Activación: lateral 1; F8: activar/pausar; F7: cambiar perfil. Las instalaciones nuevas reciben el archivo de fábrica. Las actualizaciones conservan los datos existentes: para restablecerlos, con la aplicación cerrada, conserva una copia de `data/config.json` y sustitúyelo por `factory-config.json`.

## Referencias del rediseño

Se han consultado la organización por perfiles de [Logitech G HUB](https://www.logitechg.com/en-gb/software/guides/g-hub-basics) y las áreas por tarea de [SteelSeries GG](https://support.steelseries.com/hc/en-us/articles/25015904433677-Getting-to-know-the-GG-app). Son referencias de software de control, no una comparación de rendimiento de detección. Studio aplica vistas separadas, estado global, búsqueda que abre el ajuste correspondiente y ayuda contextual. Conserva temas oscuro, claro y alto contraste.

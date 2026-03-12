# Analizador de Logs — Documentación del Código

## Descripción General

Analizador de archivos de logs para terminal. Lee un archivo `app.log`, parsea cada línea extrayendo fecha, hora, nivel y mensaje, y ofrece 7 herramientas de análisis: resumen por nivel, palabras únicas, top 10 frecuentes, filtrado por nivel, filtrado por fechas, búsqueda en mensajes y generación de reporte completo. Incluye un generador de logs de prueba.

## Estructura del Proyecto

Dos archivos separados por responsabilidad:

- `generador_logs.py` — Genera un archivo `app.log` con datos realistas (ejecutar una vez).
- `analizador.py` — Lee, parsea y analiza el archivo de logs (el proyecto principal).

## Flujo de Datos

```
generador_logs.py → app.log (archivo de texto)
                         ↓
analizador.py:
  menu() → leer_archivo() → parsear_logs() → [logs en memoria]
                                                    ↓
         → resumen_general(logs)
         → mostrar_palabras_unicas(logs) → extraer_palabras(logs)
         → mostrar_top_palabras(logs) → extraer_palabras(logs)
         → filtrar_por_nivel(logs)
         → filtrar_por_fecha(logs)
         → buscar_en_mensajes(logs)
         → generar_reporte(logs) → extraer_palabras(logs) → reporte.txt

Funciones de soporte:
  leer_archivo(archivo) ← menu() y opción recargar
  parsear_linea(linea) ← parsear_logs()
  parsear_logs(lineas) ← menu()
  extraer_palabras(logs) ← mostrar_palabras_unicas, mostrar_top_palabras, generar_reporte
  limpiar() ← todas las funciones de análisis + menu()
```

**Decisión de diseño:** Los logs se cargan y parsean una sola vez al inicio del programa. Todas las funciones reciben `logs` como parámetro en vez de recargar el archivo. Opción 8 permite recargar si el archivo cambió.

## Módulos y Responsabilidades

### generador_logs.py

#### `generar_hora()`

Genera una hora aleatoria en formato `HH:MM:SS` con padding de ceros.

**Qué devuelve:** `str`

#### `generar_linea_log(fecha)`

Crea una línea de log completa con nivel ponderado (más INFO/DEBUG, menos CRITICAL) y mensaje aleatorio del pool correspondiente.

**Qué devuelve:** `str` en formato `"YYYY-MM-DD HH:MM:SS | NIVEL | mensaje"`

#### `generar_logs()`

Genera entre 10-25 líneas por cada fecha base, las ordena cronológicamente y las escribe en `app.log`.

### analizador.py

#### `leer_archivo(archivo)`

Lee un archivo de texto y devuelve una lista de líneas limpias (sin `\n`, sin líneas vacías). Maneja archivo inexistente y errores de lectura.

**Quién la llama:** `menu()`.
**Qué devuelve:** `list[str]`

#### `parsear_linea(linea)`

Extrae fecha, hora, nivel y mensaje de una línea individual. Valida el formato y el nivel. Si algo no encaja, devuelve `None`.

**Quién la llama:** `parsear_logs()`.
**Qué devuelve:** `dict` o `None`.

#### `parsear_logs(lineas)`

Parsea todas las líneas, filtra las inválidas y devuelve solo los logs bien formados.

**Quién la llama:** `menu()`.
**Qué devuelve:** `list[dict]`

#### `resumen_general(logs)`

Cuenta entradas por nivel y muestra distribución con porcentajes y barra visual.

**Quién la llama:** `menu()`.
**Qué devuelve:** `dict` con conteo por nivel.

#### `extraer_palabras(logs)`

Función compartida que limpia los mensajes (remueve caracteres especiales, pasa a minúsculas), filtra palabras cortas y comunes, y devuelve dos estructuras: un set de palabras únicas y un diccionario de frecuencias.

**Quién la llama:** `mostrar_palabras_unicas()`, `mostrar_top_palabras()`, `generar_reporte()`.
**Qué devuelve:** `tuple(set, dict)`

#### `mostrar_palabras_unicas(logs)`

Muestra todas las palabras únicas ordenadas alfabéticamente en columnas de 4.

**Quién la llama:** `menu()`.

#### `mostrar_top_palabras(logs)`

Ordena palabras por frecuencia y muestra las 10 más comunes con barra visual.

**Quién la llama:** `menu()`.

#### `filtrar_por_nivel(logs)`

Filtra logs por nivel seleccionado por el usuario.

**Quién la llama:** `menu()`.

#### `filtrar_por_fecha(logs)`

Filtra logs por rango de fechas. Valida formato `YYYY-MM-DD` y usa comparación lexicográfica de strings.

**Quién la llama:** `menu()`.

#### `buscar_en_mensajes(logs)`

Búsqueda de texto libre en mensajes. Resalta la coincidencia con corchetes usando slicing de strings.

**Quién la llama:** `menu()`.

#### `generar_reporte(logs)`

Genera un archivo `reporte.txt` con resumen completo: distribución por nivel, top 10 palabras, top 5 errores más comunes, y rango de fechas.

**Quién la llama:** `menu()`.

#### `menu()`

Loop principal. Carga logs al inicio, muestra opciones y delega. Incluye opción de recarga.

## Persistencia

**Entrada:** `app.log` — archivo de texto plano. Cada línea sigue el formato:

```
2026-03-01 14:30:00 | ERROR | Conexion a base de datos rechazada: timeout
```

**Salida:** `reporte.txt` — reporte formateado con distribución, palabras frecuentes y errores comunes.

No hay persistencia de estado entre ejecuciones. El programa es de solo lectura sobre los logs.

## Limitaciones Conocidas y Deuda Técnica

- **Formato de log fijo.** Solo parsea `FECHA HORA | NIVEL | MENSAJE`. Otros formatos se ignoran.
- **Validación de fechas básica.** Solo verifica longitud y posición de guiones, no que sea una fecha real.
- **Comparación de fechas como strings.** Funciona solo para `YYYY-MM-DD`. Otros formatos romperían el orden.
- **Concatenación de strings en `extraer_palabras()`.** Construir el string limpio con `+=` es O(n²) para archivos muy grandes.
- **`extraer_palabras()` se llama múltiples veces.** Se reprocesa en cada opción que la usa. Podría cachearse.
- **Sin conteo de líneas inválidas.** El parseo descarta líneas mal formadas sin informar cuántas.

## Mejoras Pendientes (para revisitar en fases futuras)

- Cachear el resultado de `extraer_palabras()`.
- Agregar conteo de líneas descartadas durante el parseo.
- Validación de fechas con `datetime` (Fase 1: semana 5).
- Migrar a módulos separados (Fase 1: semana 6).
- Agregar exportación a CSV del resumen (Fase 2: semana 9).
# README Investigate — Recursos de Python Utilizados

Catálogo de cada recurso del lenguaje Python usado en `analizador.py` y `generador_logs.py`, con explicación de cómo funciona, dónde se usa y para qué sirve.

---

## Librerías Importadas

### `os`

Librería estándar para interactuar con el sistema operativo.

**Dónde se usa:**
- `os.path.exists(archivo)` en `leer_archivo()` — Verifica si el archivo existe antes de leerlo.
- `os.system(comando)` en `limpiar()` — Ejecuta comando de terminal para limpiar pantalla.
- `os.name` en `limpiar()` — Detecta sistema operativo (`"nt"` = Windows, `"posix"` = Linux/Mac).

### `random` (generador_logs.py)

Librería estándar para generar valores aleatorios.

**Dónde se usa:**
- `random.randint(a, b)` en `generar_hora()` y `generar_logs()` — Genera entero aleatorio entre a y b (inclusive).
- `random.choice(lista)` en `generar_linea_log()` — Selecciona un elemento aleatorio de una lista.
- `random.choices(poblacion, weights, k)` en `generar_linea_log()` — Selección aleatoria ponderada. `weights` define la probabilidad de cada elemento, `k` es cuántos seleccionar.

**Diferencia `choice` vs `choices`:**
- `choice` — Selecciona 1 elemento con probabilidad uniforme.
- `choices` — Selecciona `k` elementos con pesos personalizados. Devuelve lista, por eso se usa `[0]` para sacar el único elemento.

---

## Variables

### Constantes

#### `LOG_FILE` y `REPORTE_FILE`

```python
LOG_FILE = "app.log"
REPORTE_FILE = "reporte.txt"
```

Nombres de archivos de entrada y salida.

#### `NIVELES_VALIDOS`

```python
NIVELES_VALIDOS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
```

Set con los niveles de log aceptados. Se usa para validar durante el parseo y para verificar el input del usuario al filtrar.

#### `PALABRAS_IGNORADAS`

```python
PALABRAS_IGNORADAS = {
    "de", "en", "el", "la", "los", "las", "un", "una",
    "para", "por", "con", "del", "al", "que", "es", "a",
    "no", "se", "y", "o", "desde", "hasta"
}
```

Set de stop words (palabras comunes sin valor analítico). Se filtran al extraer palabras de los mensajes. Es un set porque la verificación `in` es O(1).

#### `NIVELES`, `MENSAJES`, `FECHAS_BASE` (generador_logs.py)

Lista de niveles, diccionario de mensajes por nivel, y lista de fechas para generar logs.

#### `ARCHIVO_SALIDA` (generador_logs.py)

```python
ARCHIVO_SALIDA = "app.log"
```

### Variables Locales

#### `lineas`

Lista de strings devuelta por `leer_archivo()`. Cada elemento es una línea del archivo sin `\n`.

#### `logs`

Lista de diccionarios. Cada diccionario representa un log parseado con claves `"fecha"`, `"hora"`, `"nivel"`, `"mensaje"`, `"linea_original"`.

#### `partes`

Lista de strings resultado de `linea.split(" | ")`. Se espera que tenga al menos 3 elementos.

#### `fecha_hora`

String con la primera parte del log antes del primer `|`. Contiene fecha y hora juntas, que luego se separan con `.find(" ")` y slicing.

#### `espacio`

Entero con la posición del espacio que separa fecha de hora, encontrado con `.find()`. Si es `-1`, el formato es inválido.

#### `conteo`

Diccionario que mapea nivel → cantidad. Se construye manualmente con `if/else` en `resumen_general()` y `generar_reporte()`.

#### `frecuencia`

Diccionario que mapea palabra → cantidad de apariciones. Se construye en `extraer_palabras()`.

#### `palabras_unicas`

Set de strings. Cada palabra única encontrada en los mensajes (después de filtrar cortas y comunes).

#### `limpio`

String construido carácter por carácter en `extraer_palabras()`. Reemplaza caracteres especiales por espacios y convierte a minúsculas.

#### `filtrados`

Lista de logs que cumplen una condición de filtro (por nivel o por fecha).

#### `encontrados`

Lista de logs cuyos mensajes contienen el texto buscado.

#### `posicion`, `antes`, `coincidencia`, `despues`

Variables de slicing en `buscar_en_mensajes()`. `posicion` es el índice donde empieza la coincidencia. `antes`, `coincidencia` y `despues` son las tres partes del mensaje cortadas para resaltar el texto encontrado.

#### `fechas`

Set de strings con las fechas únicas encontradas en los logs. Se usa en `generar_reporte()` para determinar el rango.

#### `errores`

Diccionario que mapea mensaje de error → cantidad de ocurrencias. Solo incluye logs con nivel ERROR o CRITICAL.

#### `top`, `top_errores`

Listas de tuplas `(clave, valor)` ordenadas por valor descendente y recortadas con slicing `[:10]` o `[:5]`.

---

## Tipos de Datos Usados

### `str` (string)

El tipo más usado en este proyecto. Las líneas del log, las fechas, los niveles, los mensajes, las palabras — todo es string. Las operaciones de string son el tema central de semana 4.

### `list`

Listas de líneas, listas de logs parseados, listas de logs filtrados, listas de palabras. Se construyen con `append()` y se recorren con `for`.

### `dict`

Diccionarios para los logs parseados, para conteos de frecuencia, y para conteo por nivel. Se acceden con `[]` y `.get()`.

### `set`

Conjuntos para niveles válidos, palabras ignoradas, palabras únicas y fechas únicas. Se usa `add()` para agregar y `in` para verificar membresía.

### `tuple`

`extraer_palabras()` devuelve un tuple de dos elementos: `(set, dict)`. Los tuples de `sorted(dict.items())` son pares `(clave, valor)` que se desempaquetan con `for i, (palabra, conteo) in enumerate(top, 1)`.

### `None`

Lo devuelve `parsear_linea()` cuando el formato es inválido.

### `float`

Aparece en los cálculos de porcentaje.

### `int`

Conteos, índices, posiciones de `.find()`.

### `bool`

Implícito en condiciones como `if not lineas`, `if total > 0`.

---

## Funciones Built-in

### `print()`, `input()`

Salida e input estándar.

### `open()`

Abre archivos. Se usa con `with` para cierre automático.

**Modos usados:**
- `"r"` — Lectura en `leer_archivo()`.
- `"w"` — Escritura en `generar_reporte()` y `generar_logs()`.

### `len()`

Cuenta elementos. Se usa para total de logs, total de palabras, longitud de strings, y para validar formato de fecha (`len(fecha) != 10`).

### `int()`

Convierte a entero. Se usa en `int(porcentaje / 2)` para la longitud de la barra visual.

### `sorted(iterable, key, reverse)`

Devuelve una nueva lista ordenada sin modificar el original.

```python
top = sorted(frecuencia.items(), key=lambda x: x[1], reverse=True)[:10]
```

- `key=lambda x: x[1]` — Ordena por el segundo elemento de cada tupla (el conteo).
- `reverse=True` — De mayor a menor.
- `[:10]` — Solo los primeros 10 después de ordenar.

**Diferencia con `.sort()`:** `.sort()` modifica la lista in-place y devuelve `None`. `sorted()` devuelve una lista nueva.

**Dónde se usa:** Para top palabras, top errores, palabras ordenadas, fechas ordenadas, y en `generar_logs()` para ordenar las líneas cronológicamente.

### `enumerate(iterable, start)`

Recorre dando índice y elemento.

**Dónde se usa:** En todas las listas numeradas (top palabras, top errores, distribución).

### `max()`, `map()`, `list()`, `str()`

Heredados de semanas anteriores, usados en `generar_id()` del generador.

---

## Métodos de String

### `.strip()`

Elimina espacios y `\n` al inicio y final.

**Dónde se usa:** En `leer_archivo()` para limpiar cada línea. En `parsear_linea()` para limpiar cada parte. En inputs del usuario.

### `.split(separador)`

Divide un string en una lista usando el separador.

```python
partes = linea.split(" | ")    # divide por " | "
palabras = limpio.split()      # divide por cualquier espacio en blanco
```

Sin argumento, `.split()` divide por cualquier cantidad de espacios consecutivos y elimina strings vacíos. Con argumento, divide exactamente por ese separador.

**Dónde se usa:** En `parsear_linea()` para separar las partes del log. En `extraer_palabras()` para separar palabras.

### `.find(texto)`

Busca un substring y devuelve su posición (índice). Si no lo encuentra, devuelve `-1`.

```python
espacio = fecha_hora.find(" ")     # posición del primer espacio
posicion = mensaje.lower().find(texto)  # posición del texto buscado
```

**Diferencia con `in`:** `in` devuelve `True/False`. `.find()` devuelve la posición exacta, necesaria para hacer slicing.

**Dónde se usa:** En `parsear_linea()` para separar fecha de hora. En `buscar_en_mensajes()` para localizar la coincidencia.

### `.upper()` y `.lower()`

Convierten a mayúsculas y minúsculas respectivamente.

**Dónde se usa:** `.upper()` en `parsear_linea()` para normalizar niveles y en `filtrar_por_nivel()` para normalizar input. `.lower()` en `extraer_palabras()` y `buscar_en_mensajes()` para comparaciones case-insensitive.

### `.isalnum()`

Devuelve `True` si el carácter es alfanumérico (letra o número).

```python
if caracter.isalnum() or caracter == " ":
    limpio += caracter.lower()
else:
    limpio += " "
```

**Dónde se usa:** En `extraer_palabras()` para filtrar caracteres especiales de los mensajes.

### `.readlines()`

Lee todas las líneas del archivo y devuelve una lista. Cada elemento incluye el `\n` al final.

```python
lineas = f.readlines()
```

**Dónde se usa:** En `leer_archivo()`.

### `.write(texto)`

Escribe un string en un archivo. No agrega `\n` automáticamente.

**Dónde se usa:** En `generar_reporte()` y `generar_logs()`.

### `.join(iterable)`

Une elementos de un iterable con el string como separador.

**Dónde se usa:** No directamente en la versión final, pero implícitamente en la concatenación de strings formateados.

---

## Slicing de Strings

### Slicing básico: `string[inicio:fin]`

Extrae una porción del string desde `inicio` hasta `fin` (sin incluir `fin`).

```python
fecha = fecha_hora[:espacio]           # desde el inicio hasta el espacio
hora = fecha_hora[espacio + 1:]        # desde después del espacio hasta el final
```

### Slicing para resaltar texto:

```python
antes = mensaje[:posicion]                              # todo antes de la coincidencia
coincidencia = mensaje[posicion:posicion + len(texto)]   # la coincidencia exacta
despues = mensaje[posicion + len(texto):]                # todo después
```

Esto permite mostrar: `antes[coincidencia]despues` sin modificar el mensaje original.

**Dónde se usa:** En `parsear_linea()` y `buscar_en_mensajes()`.

### Slicing de listas: `lista[:N]`

```python
top = sorted(frecuencia.items(), ...)[:10]   # solo los primeros 10
top_errores = sorted(errores.items(), ...)[:5]  # solo los primeros 5
```

---

## Sets — Operaciones Usadas

### Creación literal

```python
NIVELES_VALIDOS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
```

### Set comprehension

No se usa directamente en semana 4 (se usó en semana 3). En `generar_reporte()` se construye el set de fechas con `.add()`:

```python
fechas = set()
for log in logs:
    fechas.add(log["fecha"])
```

### Operador `in` con sets

```python
if nivel not in NIVELES_VALIDOS:
if palabra in PALABRAS_IGNORADAS:
if log["nivel"] in {"ERROR", "CRITICAL"}:
```

El último ejemplo crea un set inline (anónimo) para verificar membresía contra dos valores.

### `.add()`

Agrega un elemento al set. Si ya existe, no hace nada (sin duplicados).

```python
palabras_unicas.add(palabra)
fechas.add(log["fecha"])
```

---

## Formato de Strings Avanzado

### F-strings con especificadores de formato

```python
f"{nivel:<10}"      # alinea a la izquierda en 10 caracteres
f"{cantidad:>4}"    # alinea a la derecha en 4 caracteres
f"{porcentaje:5.1f}" # 5 caracteres totales, 1 decimal, float
f"{i:>2}"           # entero alineado a la derecha en 2 caracteres
f"{palabra:<20}"    # string alineado a la izquierda en 20 caracteres
```

**Especificadores:**
- `<` — Alinear a la izquierda.
- `>` — Alinear a la derecha.
- El número — Ancho total del campo.
- `.1f` — 1 decimal, formato float.

### Multiplicación de strings

```python
barra = "█" * int(porcentaje / 2)   # barra visual proporcional
"=" * 60                             # línea separadora de 60 caracteres
"-" * 40                             # línea separadora de 40 caracteres
```

### `end=""` en print

```python
print(f"  {palabra:<20}", end="")
```

`end=""` evita el salto de línea, permitiendo imprimir varias palabras en la misma línea (columnas).

---

## Estructuras de Control

### `if / elif / else`

Usado en menú, validaciones, parseo de líneas, y conteo con diccionarios.

### `while True` + `break`

Loop principal del menú.

### `for ... in ...`

Usado extensivamente: iterar líneas, logs, palabras, caracteres de un string, items de diccionario, niveles fijos.

### `for` con `enumerate()`

Para listas numeradas.

### `for` con desempaquetado de tuplas

```python
for i, (palabra, conteo) in enumerate(top, 1):
```

Desempaqueta el índice de `enumerate` y la tupla `(clave, valor)` de `dict.items()` en una sola línea.

### `continue`

Salta a la siguiente iteración del loop sin ejecutar el resto del cuerpo.

```python
if len(palabra) < 3:
    continue
if palabra in PALABRAS_IGNORADAS:
    continue
```

**Dónde se usa:** En `extraer_palabras()` para filtrar palabras no deseadas.

### `return`

Con valor para devolver datos, sin valor como early return por error.

---

## Manejo de Errores

### `try / except IOError`

En `leer_archivo()` para errores de lectura de archivo. En `generar_reporte()` para errores de escritura.

### Validación manual sin excepciones

La validación de formato de fecha se hace con `len()` y acceso por índice (`fecha[4]`, `fecha[7]`), sin usar `try/except`. Es más explícito para validaciones simples de formato.

---

## Palabras Clave de Python

### `with`

Gestor de contexto para archivos.

### `if __name__ == "__main__":`

Punto de entrada en ambos archivos.

### `in` / `not in`

Membresía en sets, diccionarios y substrings.

### `None`

Valor de retorno cuando el parseo falla.

### `lambda`

Funciones anónimas usadas como `key` en `sorted()`.

### `continue`

Saltar iteración en loops.

### `_` (underscore)

Variable descartable en loops donde el valor no se necesita:

```python
for _ in range(cantidad):
    lineas.append(generar_linea_log(fecha))
```

**Dónde se usa:** En `generar_logs()` cuando solo importa repetir N veces, no el índice.

---

## Operadores

### Comparación encadenada

```python
if fecha_inicio <= log["fecha"] <= fecha_fin:
```

Equivalente a `fecha_inicio <= fecha AND fecha <= fecha_fin`.

### Comparación de strings como fechas

Strings en formato `YYYY-MM-DD` se pueden comparar con `<=` porque el orden lexicográfico coincide con el cronológico. `"2026-03-01" < "2026-03-07"` es `True`.

### Operador ternario

```python
porcentaje = (cantidad / total * 100) if total > 0 else 0
primera_fecha = fechas_ordenadas[0] if fechas_ordenadas else "N/A"
```

Formato: `valor_si_true if condicion else valor_si_false`. Equivale a un if/else en una sola línea.

### Aritméticos

| Operador | Uso en el código |
|----------|-----------------|
| `/` | `cantidad / total * 100` para porcentaje |
| `*` | `"█" * int(...)` para barras visuales |
| `+` | `espacio + 1` para posición, concatenación de strings |
# README Errors — Errores Cometidos y Correcciones

Registro de cada error cometido durante el desarrollo del analizador de logs, cómo se detectó, por qué ocurrió y cómo se corrigió.

---

## Error 1: Enviar un generador de logs en vez de un analizador

**El problema:** El primer entregable fue una clase `Logger` que *escribía* logs usando la librería `logging`. Semana 4 pide un *analizador* que lea y procese un archivo de logs existente. Son proyectos opuestos: uno genera, el otro consume.

**Corrección:** Se separó en dos archivos: `generador_logs.py` (genera datos de prueba) y `analizador.py` (el proyecto real).

**Lección:** Leer el enunciado completo antes de empezar. "Analizador de logs" ≠ "Generador de logs".

---

## Error 2: Usar OOP antes de tiempo

**El código original:**
```python
class Logger:
    @classmethod
    def add_to_log(cls, level, message):
        ...
```

**El problema:** Clases, `@classmethod`, y name mangling (`__set_logger`) son conceptos de Fase 4 (semana 14+). No necesitabas una clase para esto — funciones simples bastaban.

**Lección:** Seguir el roadmap. Si un tutorial usa conceptos avanzados, adaptarlo al nivel actual, no copiar la estructura.

---

## Error 3: Coma faltante en set — concatenación silenciosa de strings

**Versión con error:**
```python
PALABRAS_IGNORADAS = {
    "para", "por", "con", "del", "al", "que", "es", "a"
    "no", "se", "y", "o", "desde", "hasta"
}
```

**El problema:** Python concatena strings adyacentes sin coma: `"a" "no"` se convierte en `"ano"`. El set no tiene ni `"a"` ni `"no"`, tiene `"ano"`. No hay error, no hay warning — falla silenciosamente.

**Corrección:**
```python
    "para", "por", "con", "del", "al", "que", "es", "a",
    "no", "se", "y", "o", "desde", "hasta"
```

**Lección:** Después de escribir cualquier lista, set o diccionario multilínea, verificar que cada elemento tenga su coma. Este error es invisible sin tests.

---

## Error 4: Paréntesis mal colocado en cálculo de porcentaje

**Versión con error:**
```python
porcentaje = (cantidad / len(logs * 100) if logs else 0)
```

**El problema:** `logs * 100` multiplica la lista (la repite 100 veces), luego `len()` cuenta eso. El porcentaje resultante es ~100 veces menor de lo esperado.

**Corrección:**
```python
porcentaje = (cantidad / len(logs) * 100) if logs else 0
```

**Lección:** Cuando mezclas operadores aritméticos con llamadas a funciones, verificar dónde abren y cierran los paréntesis. Leer la expresión de adentro hacia afuera.

---

## Error 5: Copiar línea y no cambiar el contenido

**Versión con error:**
```python
f.write(f"Total entradas: {primera_fecha} a {ultima_fecha}\n")  # copió la línea de fechas
f.write(f"Rango de fechas: {primera_fecha} a {ultima_fecha}\n")
```

**El problema:** Dos líneas dicen esencialmente lo mismo. "Total entradas" debería mostrar `len(logs)`.

**Corrección:**
```python
f.write(f"Total entradas: {len(logs)}\n")
f.write(f"Rango de fechas: {primera_fecha} a {ultima_fecha}\n")
```

**Lección:** Al copiar y pegar líneas para modificarlas, cambiar *todo* lo que necesita cambiar. Revisar cada parte de la línea copiada.

---

## Error 6: Código de impresión dentro del for de filtrado

**Versión con error:**
```python
for log in logs:
    if fecha_inicio <= log["fecha"] <= fecha_fin:
        filtrados.append(log)

    print(f"\n📅 LOGS ...")       # ← dentro del for

    for log in filtrados:          # ← dentro del for
        print(f" ...")

    if not filtrados:              # ← dentro del for
        print(" No hay entradas")
```

**El problema:** El título, el loop de impresión y la verificación de vacío están indentados dentro del `for` de filtrado. Con 100 logs, el título se imprime 100 veces y la lista parcial se muestra en cada iteración.

**Corrección:** Sacar todo lo que va después del filtrado fuera del `for`:
```python
for log in logs:
    if fecha_inicio <= log["fecha"] <= fecha_fin:
        filtrados.append(log)

print(f"\n📅 LOGS ...")
for log in filtrados:
    print(f" ...")
if not filtrados:
    print(" No hay entradas")
```

**Lección:** Cuando tienes un `for` que primero filtra y luego imprime, verificar que la impresión esté FUERA del loop de filtrado.

---

## Error 7: Todos `if` en vez de `if/elif`

**Versión con error:**
```python
if opcion == "1":
    resumen_general(logs)
if opcion == "2":
    mostrar_palabras_unicas(logs)
if opcion == "3":
    ...
else:
    print("❌ Opcion invalida")
```

**El problema:** Con puros `if`, Python evalúa TODAS las condiciones siempre. El `else` al final solo pertenece al último `if`, así que "Opción inválida" se muestra siempre que la opción no sea "9".

**Corrección:** Usar `if/elif/else`:
```python
if opcion == "1":
    resumen_general(logs)
elif opcion == "2":
    ...
```

**Lección:** `if/elif/else` es una cadena exclusiva — solo ejecuta uno. Puros `if` son condiciones independientes. Para menús, siempre usar `elif`.

---

## Error 8: Print de `log['nivel']` duplicado

**Versión con error:**
```python
print(f" ... | {log['nivel']:<10} | {log['nivel']:<10} | {antes}[{coincidencia}]{despues}")
```

**El problema:** El nivel se imprime dos veces con dos `|` separadores.

**Corrección:** Eliminar el duplicado:
```python
print(f" ... | {log['nivel']:<10} | {antes}[{coincidencia}]{despues}")
```

**Lección:** Revisar f-strings largos antes de dar por terminado. Son fáciles de duplicar al copiar.

---

## Error 9: Typos varios

| Ubicación | Typo | Corrección |
|-----------|------|------------|
| `generar_reporte()` | `"REPORTE DE ANALISS DE LOGS"` | `"ANALISIS"` |
| `filtrar_por_fecha()` | `{nombre}binvalida` | `{nombre} invalida` |
| Comentario | `"kexicografico"` | `"lexicográfico"` |
| `menu()` | `input("\nOption: ")` | `input("\nOpcion: ")` |
| Comentario header | `"Plabras comunes"` | `"Palabras comunes"` |

**Lección:** Los typos en strings y comentarios no generan errores de Python, pero sí se ven mal en producción y en GitHub.

---

## Patrones de Error Recurrentes

| Error | Sem 2 | Sem 3 | Sem 4 |
|-------|-------|-------|-------|
| `except:` desnudo | ✅ | ✅ | ✅ (corregido antes de entregar) |
| `raise` sin tipo | ✅ | ✅ | — (no aplica) |
| `cargar()` sin manejo de corrupto | — | ❌ (se olvidó) | — (no aplica, usa `IOError`) |
| Código dentro del `for` que debería estar fuera | ✅ (`lista_general`) | — | ✅ (`filtrar_por_fecha`) |
| Typos en variables/strings | ✅ (`encontradoos`) | ✅ (`filtar`, `Categoria`) | ✅ (`ANALISS`, `binvalida`) |
| Paréntesis mal colocados | — | — | ✅ (`len(logs * 100)`) |
| Copiar/pegar sin modificar todo | — | — | ✅ (línea de total entradas) |
| `if` en vez de `elif` en menú | — | — | ✅ |

**Errores nuevos en semana 4:** Paréntesis mal colocados, copiar/pegar incompleto, `if` vs `elif` en menú, concatenación silenciosa de strings por coma faltante.

**Error recurrente más preocupante:** Código dentro del `for` que debería estar fuera (semana 2 y semana 4). Regla: si el `for` filtra/acumula y luego necesitas procesar el resultado, SIEMPRE verificar la indentación de lo que viene después.
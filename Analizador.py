# analizador.py
#Analizador de logs -- Semana 4: Strings y Archivos


import os


# =============================
# CONSTANTES
# =============================

LOG_FILE = "app.log"
REPORTE_FILE = "reporte.txt"
NIVELES_VALIDOS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

# Palabras comunes que no aportan al analisis
PALABRAS_IGNORADAS = {
    "de", "en", "el", "la", "los", "las", "un", "una",
    "para", "por", "con", "del", "al", "que", "es", "a",
    "no", "se", "y", "o", "desde", "hasta"
}

# =============================
# UTLIDADES
# =============================

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def leer_archivo(archivo):
    """lee un archivo y devuelve una lista de lineas limpiar(sin \\n)."""

    if not os.path.exists(archivo):
        print(f"❌ Archivo no encontrado: {archivo}")
        return []
    
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()
    except IOError:
        print(f"❌ Error al leer: {archivo}")
        return []
    
    resultado = []

    for linea in lineas:
        limpia = linea.strip()
        if limpia:
            resultado.append(limpia)
    
    return resultado


def parsear_linea(linea):
    """Extrae fecha, hora, nivel y mensaje de una linea de log.
    
    Formato esperado: '2026-03-01 13:30:00 | ERROR | mensaje aqui'
    Devuelve un diccionario con los campos, o None si el formato es invalido.
    """

    partes = linea.split(" | ")

    if len(partes) < 3:
        return None
    
    fecha_hora = partes[0].strip()
    nivel = partes[1].strip().upper()
    mensaje = partes[2].strip()

    # Separar fecha y hora
    espacio = fecha_hora.find(" ")

    if espacio == -1:
        return None
    
    fecha = fecha_hora[:espacio]
    hora = fecha_hora[espacio + 1:]

    if nivel not in NIVELES_VALIDOS:
        return None
    
    return {
        "fecha": fecha,
        "hora": hora,
        "nivel": nivel,
        "mensaje": mensaje,
        "linea_original": linea
    }


def parsear_logs(lineas):
    """Parsea todas las lineas y devuelve solo las validas."""

    logs = []

    for linea in lineas:
        resultado = parsear_linea(linea)
        if resultado:
            logs.append(resultado)

    return logs


# =============================
# 1. RESUMEN GENERAL
# =============================

def resumen_general(logs):
    """Cuenta cuantas lineas hay por cada nivel de log."""

    limpiar()
    conteo = {}

    for log in logs:
        nivel = log["nivel"]

        if nivel in conteo:
            conteo[nivel] += 1
        else:
            conteo[nivel] = 0 + 1

    print("📊 RESUMEN POR NIVEL\n")

    total = len(logs)

    for nivel in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
        cantidad = conteo.get(nivel, 0)
        porcentaje = (cantidad / total * 100) if total > 0 else 0
        barra = "█" * int(porcentaje / 2)
        print(f" {nivel:<10} {cantidad:>4} ({porcentaje:5.1f}%) {barra}")
    
    print(f"\n Total: {total} entradas")

    return conteo


# =============================
# 2. PALABRAS UNICAS
# =============================


def extraer_palabras(logs):
    """Extrae todas las palabras de los mensajes y las cuenta."""

    frecuencia = {}
    palabras_unicas = set()

    for log in logs:
        mensaje = log["mensaje"]

        # Limpiar caracteres especiales del mensaje
        limpio = ""
        for caracter in mensaje:
            if caracter.isalnum() or caracter == " ":
                limpio += caracter.lower()
            else:
                limpio += " "

        palabras = limpio.split()

        for palabra in palabras:
            if len(palabra) < 3:
                continue
            if palabra in PALABRAS_IGNORADAS:
                continue

            palabras_unicas.add(palabra)

            if palabra in frecuencia:
                frecuencia[palabra] += 1
            else:
                frecuencia[palabra] = 1

    return palabras_unicas, frecuencia

def mostrar_palabras_unicas(logs):
    limpiar()

    palabras_unicas, _ = extraer_palabras(logs)

    print(f"📝 PALABRAS UNICAS: {len(palabras_unicas)}\n")

    # Mostrar ordenadas alfabeticamente
    ordenadas = sorted(palabras_unicas)

    # Mostrar en columnas de 4
    columna = 0

    for palabra in ordenadas:
        print(f"  {palabra:<20}", end="")
        columna += 1
        if columna == 4:
            print()
            columna = 0

    if columna != 0:
        print()



# =============================
# 3. TOP 10 PALABRAS
# =============================


def mostrar_top_palabras(logs):
    limpiar()

    _, frecuencia = extraer_palabras(logs)

    # Ordenar por frecuencia de mayor a menor
    top = sorted(frecuencia.items(), key=lambda x: x[1], reverse=True)[:10]

    print("🏆 TOP 10 PALABRAS MAS FRECUENTES\n")

    for i, (palabra, conteo) in enumerate(top, 1):
        barra = "■" * conteo
        print(f" {i:>2}. {palabra:<20} {conteo:>3} veces {barra}")



# =============================
# 4. FILTRAR POR NIVEL
# =============================

def filtrar_por_nivel(logs):
    limpiar()


    print("Niveles disponibles: DEBUG, INFO, WARNING, ERROR, CRITICAL")
    nivel = input("Filtrar por nivel: ").strip().upper()

    if nivel not in NIVELES_VALIDOS:
        print("❌ Nivel invalido.")
        return
    
    filtrados = []


    for log in logs:
        if log ["nivel"] == nivel:
            filtrados.append(log)

    print(f"\n📋 LOGS [{nivel}] - {len(filtrados)} entradas\n")

    for log in filtrados:
        print(f" {log['fecha']} {log['hora']} | {log['mensaje']}")

    if not filtrados:
        print(" No hay entradas para este nivel.")


# =============================
# 5. FILTRAR POR RANGO DE FECHAS
# =============================


def filtrar_por_fecha(logs):
    limpiar()
    
    print("Formato de fecha: `YYYY-MM-DD` (ejemplo:2026-03-01)")
    fecha_inicio = input("Fecha inicio: ").strip()
    fecha_fin = input("Fecha fin: ").strip()

    # Validar formato basico: debe ser YYYY-MM-DD (10 caracteres, guiones en posicion 4 y 7)
    for fecha, nombre in [(fecha_inicio, "inicio"), (fecha_fin, "fin")]:
        if len(fecha) != 10:
            print(f"❌ Fecha de {nombre} invalida: debe ser YYYY-MM-DD")
            return
        if fecha[4] != "-" or fecha[7] != "-":
            print(f"❌ Fecha de {nombre} invalida: formato incorrecto")
            return

    filtrados = []

    for log in logs:
        # Comparacion de strings funciona para fechas en formato YYYY-MM-DD
        # porque el orden lexicografico coincide con el orden cronologico
        if fecha_inicio <= log["fecha"] <= fecha_fin:
            filtrados.append(log)

    print(f"\n📅 LOGS [{fecha_inicio} a {fecha_fin}] - {len(filtrados)} entradas\n")

    for log in filtrados:
        print(f" {log['fecha']}  {log['hora']} | {log['nivel']:<10} | {log['mensaje']}")

    if not filtrados:
        print(" No hay entradas en ese rango")


# =============================
# 6. BUSCAR EN MENSAJES
# =============================


def buscar_en_mensajes(logs):
    limpiar()

    texto = input("Buscar texto en mensajes: ").strip().lower()

    if not texto:
        print("❌ Texto vacio")
        return
    
    encontrados = []

    for log in logs:
        if texto in log["mensaje"].lower():
            encontrados.append(log)

    print(f"\n🔍 RESULTADOS PARA '{texto}' - {len(encontrados)} coincidencias\n")

    for log in encontrados:
        # Resaltar el texto encontrando mostrarando contexto
        mensaje = log["mensaje"]
        posicion = mensaje.lower().find(texto)
        antes = mensaje[:posicion]
        coincidencia = mensaje[posicion:posicion + len(texto)]
        despues = mensaje[posicion + len(texto):]

        print(f" {log['fecha']} {log['hora']} | {log['nivel']:<10} | {antes}[{coincidencia}]{despues}")

    if not encontrados:
        print("  Sin coincidencias.")



# =============================
# 7. GENERAR REPORTE
# =============================


def generar_reporte(logs):
    limpiar()

    conteo = {}
    for log in logs:
        nivel = log["nivel"]
        if nivel in conteo:
            conteo[nivel] += 1
        else:
            conteo[nivel] = 1

    palabras_unicas, frecuencia = extraer_palabras(logs)
    top = sorted(frecuencia.items(), key=lambda x: x[1], reverse=True)[:10]

    # Encontrar primera y ultima fecha
    fechas = set()
    for log in logs:
        fechas.add(log["fecha"])

    fechas_ordenadas = sorted(fechas)
    primera_fecha = fechas_ordenadas[0] if fechas_ordenadas else "N/A"
    ultima_fecha = fechas_ordenadas[-1] if fechas_ordenadas else "N/A"

    # Errores mas comunes
    errores = {}
    for log in logs:
        if log["nivel"] in {"ERROR", "CRITICAL"}:
            msg = log["mensaje"]
            if msg in errores:
                errores[msg] += 1
            else:
                errores[msg] = 1
    
    top_errores = sorted(errores.items(), key= lambda x: x[1], reverse=True)[:5]

    # Escribir reporte

    try:
        with open(REPORTE_FILE, "w", encoding="utf-8") as f:
            f.write("=" * 60 + "\n")
            f.write("           REPORTE DE ANALISIS DE LOGS\n")
            f.write("=" * 60 + "\n\n")

            f.write(f"Archivo analizado: {LOG_FILE} \n")
            f.write(f"Total entradas: {len(logs)}\n")
            f.write(f"Rango de fechas: {primera_fecha} a {ultima_fecha}\n")
            f.write(f"Palabras unicas encontradas: {len(palabras_unicas)}\n\n")
            
            f.write("-" * 40 + "\n")
            f.write("DISTRIBUCION POR NIVEL\n")
            f.write("-" * 40 + "\n\n")

            for nivel in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
                cantidad = conteo.get(nivel, 0)
                porcentaje = (cantidad / len (logs) * 100) if logs else 0
                f.write(f"   {nivel:<10} {cantidad:<4} ({porcentaje:5.1f}%)\n")

            f.write(f"\n Total: {len(logs)}\n\n")
            
            f.write("-" * 40 + "\n")
            f.write("TOP 10 PALABRAS MAS FRECUENTES\n")
            f.write("-" * 40 + "\n\n")

            for i, (palabra, count) in enumerate(top, 1):
                f.write(f"  {i:>2}. {palabra :<20} {count:>3} veces \n")

            f.write("\n")
            f.write("-" * 40 + "\n")
            f.write("TOP 5 ERRORES MAS COMUNES\n")
            f.write("-" *40 + "\n\n")

            if top_errores:
                for i, (msg, count) in enumerate(top_errores, 1):
                    f.write(f"   {i}. [{count}x] {msg}\n")
            else:
                f.write("   Sin errores registrados.\n")

            f.write("\n" + "=" * 60 + "\n")
            f.write("Fin del reporte\n")

            print(f"✅ Reporte generado: {REPORTE_FILE}")
    
    except IOError:
        print("❌ Error al escribir el reporte")


# =============================
# MENU
# =============================



def menu():
    # Cargar y parsear logs una sola vez al inicio
    lineas = leer_archivo(LOG_FILE)

    if not lineas:
        print(f"No se encontro {LOG_FILE}. Ejecuta primero: python generador_logs.py")
        return
    
    logs = parsear_logs(lineas)

    if not logs:
        print("El archivo no contiene logs validos.")
        return
    
    print(f"✅ {len(logs)} logs cargados desde {LOG_FILE}\n")

    while True:
        print("\n===== ANALIZADOR DE LOGS =====\n")
        print("1. Resumen general(por nivel)")
        print("2. Palabras unicas")
        print("3. Top 10 palabras frecuentes")
        print("4. Filtrar por nivel")
        print("5. Filtrar por rango de fechas")
        print("6. Buscar en mensajes")
        print("7. Generar reporte completo")
        print("8. Recargar archivo")
        print("9. Salir")

        opcion = input("\nOpcion: ").strip()

        if opcion == "1":
            resumen_general(logs)
        elif opcion == "2":
            mostrar_palabras_unicas(logs)
        elif opcion == "3":
            mostrar_top_palabras(logs)
        elif opcion == "4":
            filtrar_por_nivel(logs)
        elif opcion == "5":
            filtrar_por_fecha(logs)
        elif opcion == "6":
            buscar_en_mensajes(logs)
        elif opcion == "7":
            generar_reporte(logs)
        elif opcion == "8":
            limpiar()
            lineas = leer_archivo(LOG_FILE) 
            logs = parsear_logs(lineas)
            print(f"✅ {len(logs)} logs recargados")
        elif opcion == "9":
            print("\n👋 Saliendo...")
            break

        else:
            print("❌ Opcion invalida")

        input("\nENTER para continuar...")
        limpiar()

        
# =============================
# MAIN
# =============================

if __name__ == "__main__":
    limpiar()
    menu()
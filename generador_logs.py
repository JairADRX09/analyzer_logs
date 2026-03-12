# generador_logs.py
# Genera un archivo app.log con datos realistas para probar el anlizador.
# Ejecutar una vez antes de usar analizador.py

import random

ARCHIVO_SALIDA = "app.log"

NIVELES = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

MENSAJES = {
    "DEBUG": [
        "Variable usuario_id = 482",
        "Query ejecutada en 0.03 segundos",
        "Cache miss para clave sesion_abc123",
        "Conexion pool: 3 activas, 7 disponibles",
        "Request headers procesados correctamente",
        "Payload size: 2048 bytes",
        "Token refresh iniciado para usuario admin",
    ],
    "INFO": [
        "Usuario admin inicio sesion desde 192.168.1.50",
        "Servidor iniciado en puerto 8080",
        "Backup completado: 150 archivos procesados",
        "Nuevo usuario registrado: carlos@email.com",
        "Tarea programada ejecutada: limpieza de cache",
        "Archivo subido exitosamente: reporte_q3.pdf",
        "Conexion a base de datos establecida",
        "API respondio en 120ms",
    ],
    "WARNING": [
        "Memoria en uso: 85% del limite",
        "Intentos de login fallidos: 3 para usuario guest",
        "Certificado SSL expira en 15 dias",
        "Respuesta lenta desde API externa: 3500ms",
        "Disco casi lleno: 92% de capacidad",
        "Rate limit alcanzado para IP 10.0.0.45",
        "Dependencia deprecated detectada: libreria_vieja v1.2",
    ],
    "ERROR": [
        "division by zero",
        "Conexion a base de datos rechazada: timeout",
        "Archivo no encontrado: config.yaml",
        "Permiso denegado al escribir en /var/log/app",
        "JSON invalido en request body",
        "Timeout en API de pagos despues de 30 segundos",
        "Indice fuera de rango en lista de usuarios",
        "Clave duplicada en tabla productos: id 1052",
    ],
    "CRITICAL": [
        "Base de datos no responde: todas las conexiones agotadas",
        "Servidor sin memoria disponible: proceso terminado",
        "Fallo en disco principal: operaciones de escritura detenidas",
        "Brecha de seguridad detectada: acceso no autorizado",
    ],
}

FECHAS_BASE = [
    "2026-03-01", "2026-03-02","2026-03-03","2026-03-04",
    "2026-03-05","2026-03-06","2026-03-07",
]

def generar_hora():
    hora = random.randint(0, 23)
    minuto = random.randint(0, 59)
    segundo = random.randint(0,59)
    return f"{hora:02d}:{minuto:02d}:{segundo:02d}"

def generar_linea_log(fecha):
    nivel = random.choices(
        NIVELES,
        weights=[25, 35, 20, 15, 5],
        k=1
    )[0]

    mensaje = random.choice(MENSAJES[nivel])
    hora = generar_hora()

    return f"{fecha} {hora} | {nivel} | {mensaje}"

def generar_logs():
    lineas = []

    for fecha in FECHAS_BASE:
        cantidad = random.randint(10, 25)

        for _ in range(cantidad):
            lineas.append(generar_linea_log(fecha))
    
    lineas.sort()

    with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
        for linea in lineas:
            f.write(linea + "\n")

    
    print(f"✅ Archivo generado: {ARCHIVO_SALIDA}")
    print(f"   Total de lineas: {len(lineas)}")



if __name__ == "__main__":
    generar_logs()
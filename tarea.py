#arreglo de estudiantes con sus calificaciones
estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]
#Diccionario para almacenar los resultados
resultado = {}
#Variables para encontrar el mejor promedio
mejor_nombre = ""
mejor_promedio = 0
# Iterar sobre cada estudiante para calcular el promedio, máximo y mínimo
for estudiante in estudiantes:
    nombre, *calificaciones = estudiante  # desempaquetar el nombre y las calificaciones
    # Calcular el promedio, máximo y mínimo
    promedio = sum(calificaciones) / len(calificaciones)
    maximo = max(calificaciones)
    minimo = min(calificaciones)
    # Guardar los resultados en el diccionario
    resultado[nombre] = {
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }
    
    # Comparar para encontrar el mejor promedio
    if promedio > mejor_promedio:
        mejor_promedio = promedio
        mejor_nombre = nombre
# Imprimir los resultados
print("Resultados:")
for nombre, datos in resultado.items():
    print(nombre, datos)
# Imprimir el estudiante con mejor promedio
print("\nEstudiante con mejor promedio:")
print(mejor_nombre, "con promedio", mejor_promedio)


transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

# Procesar transacciones (unpacking)
for fecha, cliente, tipo, monto, moneda in transacciones:
    
    if cliente not in balances:
        balances[cliente] = 0
    
    if tipo == "deposito":
        balances[cliente] += monto
    else:
        balances[cliente] -= monto

# Tomar el primer elemento como referencia
items = list(balances.items())
mejor_cliente, mejor_balance = items[0]  # unpacking

# Comparar con los demás
for cliente, balance in items[1:]:
    if balance > mejor_balance:
        mejor_cliente, mejor_balance = cliente, balance

print("Balances finales:", balances)
print("Cliente con mayor balance:", mejor_cliente, mejor_balance)

config_base = {
    "host": "localhost",
    "port": 3366,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}
config_final_dev = {**config_base, **config_desarrollo}

print(config_final_dev)
def conectar(host, port, debug, log_level="info"):
    print("Conectando...")
    print("Host:", host)
    print("Puerto:", port)
    print("Debug:", debug)
    print("Nivel de log:", log_level)
conectar(**config_final_dev)


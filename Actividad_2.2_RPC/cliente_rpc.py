import xmlrpc.client

# El proxy se encarga del marshaling y la conexión de red
proxy = xmlrpc.client.ServerProxy("http://localhost:8080/")

print("Prueba 1:", proxy.calcular_imc(70, 1.75))
print("Prueba 2:", proxy.calcular_imc(95, 1.80))

# Probando el caso de validación controlada
print("Prueba 3 (Error controlado):", proxy.calcular_imc(0, 1.75))

print("\nHistorial (Últimos cálculos persistidos):")
for item in proxy.historial():
    print("-", item)
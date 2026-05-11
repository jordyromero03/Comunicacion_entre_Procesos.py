from xmlrpc.server import SimpleXMLRPCServer

historial_calculos = []

def calcular_imc(peso_kg, altura_m):
    # Evitamos excepciones no controladas validando las entradas
    if peso_kg <= 0 or altura_m <= 0:
        return {"error": "El peso y la altura deben ser valores positivos mayores a cero."}
    
    imc = round(peso_kg / (altura_m ** 2), 2)
    
    if imc < 18.5:
        categoria = "Bajo peso"
    elif 18.5 <= imc < 24.9:
        categoria = "Normal"
    elif 25 <= imc < 29.9:
        categoria = "Sobrepeso"
    else:
        categoria = "Obesidad"
        
    resultado = {"peso": peso_kg, "altura": altura_m, "imc": imc, "categoria": categoria}
    
    # Manejo del historial en memoria
    historial_calculos.insert(0, resultado)
    if len(historial_calculos) > 5:
        historial_calculos.pop()
        
    return resultado

def historial():
    return historial_calculos

server = SimpleXMLRPCServer(("localhost", 8080), allow_none=True)
print("Servidor RPC ejecutándose en el puerto 8080...")
server.register_function(calcular_imc, "calcular_imc")
server.register_function(historial, "historial")
server.serve_forever()
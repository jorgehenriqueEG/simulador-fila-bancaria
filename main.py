clientes = [(25, 3), (70, 2), (40, 5), (65, 4), (30, 6)]

def organizar_fila(clientes):
    idosos = []
    jovens = []
    for c in clientes:
        if c[0] >= 60:
            idosos.append(c)
        else:
            jovens.append(c)
    return idosos + jovens

def calcular_espera(fila):
    tempo_total = 0
    tempo_acumulado = 0
    for cliente in fila:
        tempo_acumulado += cliente[1]
        tempo_total += tempo_acumulado - cliente[1]
    return tempo_total

fila_organizada = organizar_fila(clientes)
tempo_espera = calcular_espera(fila_organizada)
print(f"Tempo total de espera: {tempo_espera} minutos")
import heapq

def cruzar_puente(tiempos):
    """
    tiempos: lista de enteros con el tiempo de cruce de cada persona
    return: (tiempo_minimo, pasos)
    """

    tiempos = sorted(tiempos)
    n = len(tiempos)

    inicial = (0, frozenset(range(n)), frozenset(), True, [])  
    pq = [(0, inicial)]
    visitados = set()

    while pq:
        tiempo_actual, (t, origen, destino, linterna, pasos) = heapq.heappop(pq)

        if not origen:  # todos cruzaron
            return tiempo_actual, pasos

        if (origen, linterna) in visitados:
            continue
        visitados.add((origen, linterna))

        if linterna:
            # linterna en origen: mandar 1 o 2 personas
            for p1 in origen:
                for p2 in origen:
                    if p2 > p1:  
                        nuevos = origen - {p1, p2}
                        nuevo_tiempo = tiempo_actual + max(tiempos[p1], tiempos[p2])
                        nuevos_pasos = pasos + [f"Cruzan {tiempos[p1]} y {tiempos[p2]} → ({max(tiempos[p1], tiempos[p2])} min)"]
                        estado = (nuevo_tiempo, nuevos, destino | {p1, p2}, False, nuevos_pasos)
                        heapq.heappush(pq, (nuevo_tiempo, estado))
                # también puede ir uno solo
                nuevos = origen - {p1}
                nuevo_tiempo = tiempo_actual + tiempos[p1]
                nuevos_pasos = pasos + [f"Cruza {tiempos[p1]} solo → ({tiempos[p1]} min)"]
                estado = (nuevo_tiempo, nuevos, destino | {p1}, False, nuevos_pasos)
                heapq.heappush(pq, (nuevo_tiempo, estado))
        else:
            # linterna en destino: alguien regresa
            for p in destino:
                nuevos = origen | {p}
                nuevo_tiempo = tiempo_actual + tiempos[p]
                nuevos_pasos = pasos + [f"Regresa {tiempos[p]} ← ({tiempos[p]} min)"]
                estado = (nuevo_tiempo, nuevos, destino - {p}, True, nuevos_pasos)
                heapq.heappush(pq, (nuevo_tiempo, estado))

    return None, []


# PROGRAMA PRINCIPAL

entrada = input("Ingresa los tiempos de cruce separados por espacio: ")
personas = list(map(int, entrada.split()))

tiempo_min, pasos = cruzar_puente(personas)

print("\nTiempos de cruce:", personas)
print("Tiempo mínimo total:", tiempo_min, "minutos")
print("\nPasos óptimos:")
for i, paso in enumerate(pasos, 1):
    print(f"{i}. {paso}")
    

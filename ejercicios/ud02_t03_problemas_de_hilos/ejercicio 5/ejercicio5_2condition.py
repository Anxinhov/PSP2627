import threading
import time
import random
from collections import deque

CAPACIDAD = 5
buffer_compartido = deque(maxlen=CAPACIDAD)
candado_compartido = threading.Lock()
condicionEnsamblador = threading.Condition(candado_compartido) 
condicionEmpaquetador = threading.Condition(candado_compartido)
SENTINEL = None

def productor():
    for i in range(1, 11):
        time.sleep(random.uniform(0.1, 0.5))
        elemento = f"Producto_{i}"
        
        with condicionEnsamblador: 
            while len(buffer_compartido) == CAPACIDAD:
                print(f"[Productor] Buffer lleno ({CAPACIDAD}/{CAPACIDAD}). Esperando espacio...")
                condicionEnsamblador.wait()
            buffer_compartido.append(elemento)
            print(f"[Productor] Producido: {elemento}. Tamaño: {len(buffer_compartido)}")
            
            condicionEmpaquetador.notify()

    buffer_compartido.append(SENTINEL)
    buffer_compartido.append(SENTINEL)
def consumidor():
    while True:
        time.sleep(random.uniform(0.5, 1.5))

        with condicionEmpaquetador:
            while len(buffer_compartido) < 2:
                print(f"[Consumidor] Buffer con menos de dos productos. Esperando datos...")
                condicionEmpaquetador.wait()
            
            elemento = buffer_compartido.popleft()
            if(elemento == SENTINEL):
                break
            print(f"[Consumidor] Consumido: {elemento}. Tamaño: {len(buffer_compartido)}")
            elemento = buffer_compartido.popleft()
            if(elemento == SENTINEL):
                            break
            print(f"[Consumidor] Consumido: {elemento}. Tamaño: {len(buffer_compartido)}")
            condicionEnsamblador.notify() 
    print("Aplicacion terminada")

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor)
    h_cons1 = threading.Thread(target=consumidor)

    h_prod.start()
    h_cons1.start()
    
    h_prod.join()
    h_cons1.join()
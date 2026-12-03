import threading
import time
import random
from collections import deque

CAPACIDAD = 5
buffer_compartido = deque(maxlen=CAPACIDAD)


lock_buffer = threading.Lock() 


condicion = threading.Condition(lock_buffer) 

def productor():
    for i in range(1, 11):
        time.sleep(random.uniform(0.1, 0.5))
        elemento = f"Producto_{i}"
        
        with condicion: 
            while len(buffer_compartido) == CAPACIDAD:
                print(f"[Productor] Buffer lleno ({CAPACIDAD}/{CAPACIDAD}). Esperando espacio...")
                condicion.wait()
            buffer_compartido.append(elemento)
            print(f"[Productor] Producido: {elemento}. Tamaño: {len(buffer_compartido)}")
            
            condicion.notify()
    elemento = "fin"
    buffer_compartido.append(elemento)
    elemento = "fin 2"
    buffer_compartido.append(elemento)
def consumidor():
    while True:
        time.sleep(random.uniform(0.5, 1.5))

        with condicion:
            while len(buffer_compartido) < 2:
                print(f"[Consumidor] Buffer con menos de dos productos. Esperando datos...")
                condicion.wait()
            
            elemento = buffer_compartido.popleft()
            if(elemento == "fin"):
                break
            print(f"[Consumidor] Consumido: {elemento}. Tamaño: {len(buffer_compartido)}")
            elemento = buffer_compartido.popleft()
            if(elemento == "fin"):
                            break
            print(f"[Consumidor] Consumido: {elemento}. Tamaño: {len(buffer_compartido)}")
            condicion.notify() 
    print("Aplicacion terminada")

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor)
    h_cons1 = threading.Thread(target=consumidor)

    h_prod.start()
    h_cons1.start()
    
    h_prod.join()
    h_cons1.join()


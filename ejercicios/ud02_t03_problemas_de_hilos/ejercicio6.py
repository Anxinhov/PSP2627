import queue
import threading
import time
import random

CAPACIDAD = 5
buffer_compartido = queue.Queue(maxsize=CAPACIDAD)


lock_buffer = threading.Lock() 


condicion = threading.Condition(lock_buffer) 

def productor():
    for i in range(1, 51):
        time.sleep(random.uniform(0.1, 0.5))
        elemento = f"Producto_{i}"
        
        buffer_compartido.put(elemento)
        print(f"[Productor Q]  Producido: {elemento}. Tamaño actual: {buffer_compartido.qsize()}")

    elemento = "fin"
    buffer_compartido.put(elemento)
    elemento = "fin 2"
    buffer_compartido.put(elemento)
def consumidor():
    while True:
        time.sleep(random.uniform(0.5, 1.5))
        buffer_compartido.get()
        elemento=buffer_compartido.get()
        if(elemento == "fin"):
            break
        print(f"[Consumidor] Consumido: {elemento}. Tamaño: {buffer_compartido.qsize()}")
        elemento = buffer_compartido.get()
        if(elemento == "fin"):
            break
        print(f"[Consumidor] Consumido: {elemento}. Tamaño: {buffer_compartido.qsize()}") 
    print("Aplicacion terminada")

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor)
    h_cons1 = threading.Thread(target=consumidor)
    h_cons2 = threading.Thread(target=consumidor)
    h_cons3 = threading.Thread(target=consumidor)

    h_prod.start()
    h_cons1.start()
    h_cons2.start()
    h_cons3.start()
    
    h_prod.join()
    h_cons1.join()
    h_cons2.join()
    h_cons3.join()

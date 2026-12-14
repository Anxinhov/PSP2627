import threading
import time
import random
import queue
import multiprocessing

BUFFER_SIZE = 50
contador = 0
cola_segura = queue.Queue(maxsize=BUFFER_SIZE) 
lock= multiprocessing.Lock()

def productor_queue():
    for i in range(1, 51):
        time.sleep(random.uniform(0.1, 0.5)) 
        elemento = f"Tarea_{i}"
        
        cola_segura.put(elemento)
        print(f"[Productor Q]  Producido: {elemento}. Tamaño actual: {cola_segura.qsize()}") 

def consumidor_queue(id_cons):
    global contador
    while True:
        with lock:
            if (contador == 50):
                print(f"No quedan elementos por consumir. Terminé  [trabajador {id_cons}]")
                break

            print(f"[Consumidor Q_{id_cons}] Procesando: {cola_segura.get()}")
            time.sleep(random.uniform(0.1, 0.5))
            contador += 1
        
        

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor_queue, name="Prod")
    
    h_prod.start()

    trabajadores = [] 

    for i in range(1, 4):
        t = threading.Thread(target=consumidor_queue, args=(i,))
        t.start()
        trabajadores.append(t)

    for t in trabajadores:
        t.join()
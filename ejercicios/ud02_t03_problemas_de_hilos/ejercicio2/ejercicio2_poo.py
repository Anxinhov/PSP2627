import threading
import time
import random

semaforo = threading.Semaphore(3)
class Cliente(threading.Thread):
    def __init__(self, id):
        super().__init__()
        self.id = id  

    def run(self):
        print(f"[{self.id}] Esperando plaza...")
        with semaforo:  
            print(f"[{self.id}] Ha entrado (ocupando plaza).")
            time.sleep(random.uniform(0.5, 1.5))
            print(f"[{self.id}] Sale (libera plaza).")

if __name__ == "__main__":

    clientes = []

    for numero in range (1,9):
        hilo = Cliente(numero, )
        clientes.append(hilo)
        hilo.start()

    for numero in range (1,9):
        hilo.join()
    
    print("Todos han pasado por la región crítica.")

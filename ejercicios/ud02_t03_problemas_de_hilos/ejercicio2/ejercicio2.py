import threading
import time
import random

sem = threading.Semaphore(3)  

def cliente(id_cliente):
    print(f"[{id_cliente}] Esperando plaza...")
    with sem:  
        print(f"[{id_cliente}] Ha entrado (ocupando plaza).")
        time.sleep(random.uniform(0.5, 1.5))
        print(f"[{id_cliente}] Sale (libera plaza).")

if __name__ == "__main__":
    hilos = [threading.Thread(target=cliente, args=(i+1,)) for i in range(8)]
    for h in hilos: h.start()
    for h in hilos: h.join()
    print("Todos han pasado por la región crítica.")


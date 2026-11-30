
import threading
import time
import random

condition = threading.Condition()
start = False


def Juez():
    global start
    print("[Juez] Preparando el inicio de la carrera")
    time.sleep(5)  

    with condition:
        start = True
        print("[Juez] Carrera empezada. Avisando a los corredores")
        for i in range (5):
            condition.notify()      

def corredor(nombre):
    global start

    print(f"[corredor {nombre}] Preparado para correr")
    with condition:
        while not start:   
            print(f"[Corredor {nombre}] Carrera no empezada, esperando a que empiece")  

            condition.wait()
        print(f"[Corredor {nombre}] Ha recivido el aviso. Empieza a correr")

if __name__ == "__main__":
    hilos = [threading.Thread(target=corredor,args=(i+1, ))for i in range(5)]
    hilo_principal = threading.Thread(target=Juez)

    hilo_principal.start()
    for h in hilos: h.start()

    hilo_principal.join()
    for h in hilos: h.join()


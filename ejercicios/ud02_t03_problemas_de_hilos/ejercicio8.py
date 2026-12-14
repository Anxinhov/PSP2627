import threading

evento_inicio = threading.Event()
NUM_Satelites = 3

barrera_encuentro = threading.Barrier(NUM_Satelites)

def satelite():
    
    t = threading.Timer(10.0, reporte)
    t.start()
    t.join()

def reporte():
    try:
        barrera_encuentro.wait()
    except:
        pass
    print("Reportando posición")

if __name__ == "__main__":
    SatA = threading.Thread(target= satelite)
    SatB = threading.Thread(target= satelite)
    SatC = threading.Thread(target= satelite)
    
    SatA.start()
    SatB.start()
    SatC.start()

    SatA.join()
    SatB.join()
    SatC.join()
    print("[Main] Disparo")

    print("[Main] Programa finalizado.")
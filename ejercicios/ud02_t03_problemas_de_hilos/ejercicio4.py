import threading
import time

evento_inicio = threading.Event()


def Ejecutar_backup():
    print("Backup ejecutado")

def trabajo_en_curso():
    time.sleep(15)
    print("Trabajo finalizado")

if __name__ == "__main__":
    hilo1 = threading.Timer(10.0, Ejecutar_backup)
    
    hilo2 = threading.Thread(target=trabajo_en_curso)
    
    hilo1.start()
    hilo2.start()

    hilo1.join()
    hilo2.join()
    print("[Main] Programa finalizado.")
import threading
import time

# Evento que usaremos para bloquear al hilo "Esperador"
evento_inicio = threading.Event()
lock = threading.Lock()

def Ejecutar_backup():
    print("Backup ejecutado")

def trabajo_en_curso():
    lock.acquire()
    time.sleep(15)
    print("Trabajo finalizado")
    lock.release()

if __name__ == "__main__":
    hilo1 = threading.Timer(10.0, Ejecutar_backup)
    
    hilo2 = threading.Thread(target=trabajo_en_curso)
    
    hilo1.start()
    hilo2.start()

    hilo1.join()
    hilo2.join()
    print("[Main] Programa finalizado.")
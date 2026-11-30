import threading
import time

saldo_actual = 2000
lock = threading.Lock()

def retirar(cantidad, nombre):
    global saldo_actual
    lock.acquire()
    try:
        print(f"Leyendo el salario de {nombre}")
        temp = saldo_actual
        temp -= cantidad
        print(f"esperando a que el retiro de {cantidad}€ se efectue")
        time.sleep(0.1)
        if(temp < 0):
            print("Saldo insuficiente")
        else:
            saldo_actual = temp
            print("Saldo actual modificado")
    finally:
        lock.release()

def operacion(cantidad, nombre):
    for i in range(5):
        retirar(cantidad,nombre)
if __name__ == "__main__":
    hilo = threading.Thread(target=operacion, args=(300,"Yo"))
    hilo2 = threading.Thread(target=operacion, args=(100, "Cónyuge"))
    hilo.start()
    hilo2.start()
    hilo.join()
    hilo2.join()
    print("Valor final (acquire/release):", saldo_actual)


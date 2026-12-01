import threading
import time
import random


meses = ('Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre')

class Cuenta:

    def __init__(self, saldo=0):
        self.__saldo = saldo
        self.__candado = threading.Lock()

    def retirar(self, cantidad):
        with self.__candado:
            self.__saldo = self.__saldo -cantidad
            return self.__saldo

    def ingresar(self, cantidad):
        with self.__candado:
            self.__saldo = self.__saldo + cantidad

    @property
    def saldo(self):
        return self.__saldo


class Persona(threading.Thread):

    def __init__(self, nombre, cuenta, gastos_fijos):
        super().__init__()
        self.__cuenta = cuenta
        self.__gastos_fijos = gastos_fijos
        self.__nombre = nombre

    def run(self):
        for m in meses:
            print(f"Mes: {m}, saldo actual: {self.__cuenta.saldo}")
            time.sleep(random.uniform(0.2,0.8))
            if self.__gastos_fijos <= self.__cuenta.saldo:
                saldo_actualizado = self.__cuenta.retirar(self.__gastos_fijos)
                print(f"{self.__nombre} retiro {self.__gastos_fijos}, saldo actual {saldo_actualizado}")

if __name__ == '__main__':

    cuanta_corriente = Cuenta(10000)

    tacaño = Persona('Tacaño', cuanta_corriente, 100)

    piranha = Persona('Piraña', cuanta_corriente, 500)

    tacaño.start()
    piranha.start()

    tacaño.join()
    piranha.join()

    print(f'Estado final de la cuenta: {cuanta_corriente.saldo}')

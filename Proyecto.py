import time
class Caso:

    def __init__(self, numero_de_caso,):
        self.numero_de_caso = numero_de_caso
        self.creacion = time.time()
        self.expiracion = self.creacion + 48 * 3600
       
    def _is_expired(self):
        return time.time() > self.expiracion
    
caso = Caso(1)
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(caso.creacion)))
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(caso.expiracion)))

    
lista = []


numero_de_caso = int(input("Ingrese su número de caso: "))
lista.append(Caso(numero_de_caso))
print(lista[0].numero_de_caso)
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(lista[0].creacion)))
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(lista[0].expiracion)))
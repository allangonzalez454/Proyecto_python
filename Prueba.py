import time

class Caso:

    def __init__(self, numero_de_caso):
        self.numero_de_caso = numero_de_caso
        self.creacion = time.time()
        self.expiracion = self.creacion + 48 * 3600

    def _is_expired(self):
        return time.time() > self.expiracion


lista = []

opcion = 0

while opcion != 3:

    print("\n===== MENU =====")
    print("1. Agregar caso")
    print("2. Consultar casos fuera de SLA")
    print("3. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:

        numero = int(input("Ingrese el número de caso: "))

        nuevo_caso = Caso(numero)

        lista.append(nuevo_caso)

        print("\nCaso agregado correctamente")
        print("Número:", nuevo_caso.numero_de_caso)

        print("Creación:",
              time.strftime("%Y-%m-%d %H:%M:%S",
              time.localtime(nuevo_caso.creacion)))

        print("Expiración:",
              time.strftime("%Y-%m-%d %H:%M:%S",
              time.localtime(nuevo_caso.expiracion)))

    elif opcion == 2:

        print("\nCasos fuera de SLA")

        encontrados = False

        for caso in lista:

            if caso._is_expired():

                encontrados = True

                print("-------------------------")
                print("Caso:", caso.numero_de_caso)

                print("Creación:",
                      time.strftime("%Y-%m-%d %H:%M:%S",
                      time.localtime(caso.creacion)))

                print("Expiró:",
                      time.strftime("%Y-%m-%d %H:%M:%S",
                      time.localtime(caso.expiracion)))

        if encontrados == False:
            print("No hay casos fuera de SLA.")

    elif opcion == 3:
        print("Programa finalizado.")

    else:
        print("Opción inválida.")
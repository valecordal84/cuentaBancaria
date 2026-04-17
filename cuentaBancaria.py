class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente (Persona):
    def __init__(self, nombre, apellido, numero_cuenta, balance):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance
    
    def __str__(self):
        return f"El cliente de nombre {self.nombre} y apellido {self.apellido}, con numero de cuenta {self.numero_cuenta} tiene un balance de {self.balance}."
        
    def depositar(self, monto):
        self.balance += monto

    def retirar(self, monto):
        if(monto<=self.balance):
            self.balance -= monto
        else:
            return "no puedes retirar más de lo que tienes"
    
def crear_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    apellido = input("Ingrese el apellido del cliente: ")
    numero_cuenta = input("Ingrese el numero de cuenta del cliente: ")
    balance = float(input("Ingrese el balance inicial del cliente: "))
    return Cliente(nombre, apellido, numero_cuenta, balance)

def inicio():
    cliente = crear_cliente()
    while True:
        print("¿Qué operación desea realizar?")
        print("1. Depositar")
        print("2. Retirar")
        print("3. Salir")
        opcion = input("Ingrese el número de la opción: ")
        
        if opcion == "1":
            monto = float(input("Ingrese el monto a depositar: "))
            cliente.depositar(monto)
            print(f"Nuevo balance: {cliente.balance}")
        elif opcion == "2":
            monto = float(input("Ingrese el monto a retirar: "))
            resultado = cliente.retirar(monto)
            if resultado:
                print(resultado)
            else:
                print(f"Nuevo balance: {cliente.balance}")
        elif opcion == "3":
            print("Gracias por usar el sistema bancario.")
            break
        else:
            print("Opción no válida, por favor intente de nuevo.")
            
inicio()
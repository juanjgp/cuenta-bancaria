class Persona:

    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):

    def __init__(self, nombre, apellido, numero_cuenta, balance):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f"Nombre: {self.nombre}, apellido: {self.apellido}, balance de cuenta: {self.balance} €"
    
    def depositar(self):
        deposito = float(input("Dime la cantidad que quieres depositar en €: "))
        self.balance += deposito
        print(f"Has depositado {deposito} € y tienes en la cuenta {self.balance} €")
        return self.balance

    def retirar(self):
        retirada = float(input("Dime la cantidad que quieres retirar en €: "))
        if retirada > self.balance:
            print(f"No puedes retirar esa cantidad de dinero ya que en la cuenta tienes {self.balance} €")
            return self.balance
        else:
            self.balance -= retirada
            print(f"Has retirado {retirada} € y tienes en la cuenta {self.balance} €")
            return self.balance
        
def crear_cliente():
    nombre = input("Dime el nombre del cliente: ")
    apellido = input("Dime el apellido del cliente: ")
    numero_cuenta = input("Dime el número de cuenta del cliente: ")
    balance = float(input("Dime el saldo inicial en € de la cuenta del cliente (no puede ser negativo): "))
    while balance < 0:
        print("Saldo inicial incorrecto.")
        balance = float(input("Dime el saldo inicial en € de la cuenta del cliente (no puede ser negativo): "))
    mi_cliente = Cliente(nombre, apellido, numero_cuenta, balance)
    return mi_cliente

def inicio():
    print("BIENVENIDO AL SISTEMA DE CUENTA BANCARIA.")
    print("-----------------------------------------")
    mi_cliente = crear_cliente()
    print("Información de cliente: ")
    print(mi_cliente)
    input("PULSA ENTER PARA CONTINUAR")
    print("Elige una opción.")
    opcion = input("""
                    1 - Depositar en la cuenta.
                    2 - Retirar de la cuenta.
                    3 - Salir del programa.
                    Elige: """)
    while True:
        if opcion == "1":
            mi_cliente.depositar()
            print("Información de cliente: ")
            print(mi_cliente)
            input("PULSA ENTER PARA CONTINUAR")
            print("Elige una opción.")
            opcion = input("""
                    1 - Depositar en la cuenta.
                    2 - Retirar de la cuenta.
                    3 - Salir del programa.
                    Elige: """)
        elif opcion == "2":
            mi_cliente.retirar()
            print("Información de cliente: ")
            print(mi_cliente)
            input("PULSA ENTER PARA CONTINUAR")
            print("Elige una opción.")
            opcion = input("""
                    1 - Depositar en la cuenta.
                    2 - Retirar de la cuenta.
                    3 - Salir del programa.
                    Elige: """)
        elif opcion == "3":
            print("Saliendo del programa...")
            input("PULSA ENTER PARA CONTINUAR")
            break

inicio()
"""
Programa que permite registrar autenticar y gestionar usuarios, acceder si eres cliente a un menu, si eres administrador ver la lista de usuarios
distintos niveles de acceso dependiendo de si eres cliente o administrador
"""
"""Primer menu tendría:Registrar, Ingresar, Salir"""
#Crear las clases
class User:
    def __init__(self,name,password):
        self.name = name
        self.password= password
    def menu(self):
        pass

class Admin(User):
    def menu(self):
        while True:
            opcion = input(
                "\n--- Menú Administrador ---\n"
                "A. Modificar clientes\n"
                "B. Eliminar usuarios\n"
                "C. Cerrar sesión\n"
                "Seleccione una opción: "
            ).lower()

            if opcion == "a":
                print("Función modificar clientes (simulada)")
            elif opcion == "b":
                print("Función eliminar usuarios (simulada)")
            elif opcion == "c":
                print("Cerrando sesión de administrador...")
                break
            else:
                print("Opción no válida")


class Client(User):
    def menu(self):
        while True:
            opcion = input(
                "\n--- Menú Cliente ---\n"
                "A. Realizar compra\n"
                "B. Ver productos\n"
                "C. Cerrar sesión\n"
                "Seleccione una opción: "
            ).lower()

            if opcion == "a":
                print("Compra realizada (simulada)")
            elif opcion == "b":
                print("Mostrando productos (simulado)")
            elif opcion == "c":
                print("Cerrando sesión de cliente...")
                break
            else:
                print("Opción no válida")
#Menu principal
def menu_principal():
    
    while True:
        menup= input("Seleccione la opcion que desea realizar:\n A.Registrar cliente\nB.Ingresar\nC.Salir").lower()
        if menup == "a":
            regist_dic(all_users)
        elif menup == "b":
            login(all_users)
        elif menup == "c":
            print("Cerrando el programa")
            break
        else:
            print("Opcion no valida..")
           
#Registramos los usuarios y los guardamos en el diccionario
all_users={} 
def regist_dic(all_users):
    # Pedir nombre de usuario
    new = input("Introduzca un nombre: ")

    while new in all_users:
        print("Este nombre ya existe")
        new = input("Introduzca el nombre de nuevo: ")

    # Pedir contraseña
    pword = input("Introduzca la contraseña: ")

    # Pedir rol y normalizar
    rol = input("Introduzca el rol (admin / cliente): ").lower()

    if rol == "admin" or rol == "administrador":
        user = Admin(new, pword)
        all_users[new] = user

    elif rol == "client" or rol == "cliente":
        user = Client(new, pword)
        all_users[new] = user

    else:
        print("Rol no válido. Use 'admin' o 'cliente'.")
        return  # sale de la función sin guardar nada

    print("Usuario guardado correctamente")

#Hacemos el codigo de login
def login(all_users):
    name=input("Introduzca el nombre: ")
    while name not in all_users:
        name=input("El nombre no está en el registro, introduzca el nombre correcto: ")
    if name in all_users:
        log=input("Introduzca la contraseña: ")
        while log != all_users[name].password :
            print("Contraseña incorrecta")
            log=input("Introduzca la contraseña: ")
        print("Contraseña correcta")
        usuario = all_users[name]
        usuario.menu()

if __name__ == "__main__":
    menu_principal()
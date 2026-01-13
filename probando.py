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
        print("Este menu es de administrador")

class Client(User):
    def menu(self):
        print("Este menu es el de cliente")

 all_users={}    

#Registramos los usuarios y los guardamos en el diccionario
all_users={} 
def regist_dic(all_users):

    new= input("Introduzca un nombre: ")
    while new in all_users:
        print("Este nombre ya existe")
        new=input("Introduzca el nombre de nuevo: ")
    pword= input("Introduzca la contraseña: ")
    rol=input("Introduzca el rol: ")
    if rol == "Admin":
        user1= Admin(new,pword)
        all_users[new]= user1
        
    elif rol == "Client":
        user2= Client(new,pword)
        all_users[new]= user2
    print("Usuario guardado correctamente")
    print(all_users)
    
#Hacemos el codigo de login
name=input("Introduzca el nombre: ")
while name not in all_users:
    name=input("El nombre no está en el registro, introduzca el nombre correcto: ")
if name in all_users:
    log=input("Introduzca la contraseña: ")
    if log == all_users[name].log :
        

print("-----Bienvenido a LastPass---")   #mensaje de introduccion al sistema#

correo = input("Ingrese su correo electronico: ") #pedimos al usuario ingresar el correo generalmente asociado con su gmail para no solicitar clave#
while correo != "tanisa5tj@gmail.com": #pedimos la condicion mientras que no sea igual al gmail enlazado#
   print ("Correo electronico incorrecto") #muestra un mensaje de correo incorrecto#
   correo = input("Ingrese su correo electronico: ") #pide al usuario ingresar nuevamente el correo#

import random #para que el sistema nos de un password al azar
import string  #para obtener letras y números sin tener que escribirlos uno por uno

Lista = [] #para guardar contraseñas 

while True: #bucle

    print("\n--- MENU PRINCIPAL ---") #mensaje de menu
    print("1. Generar contraseña") 
    print("2. Consultar credenciales")
    print("3. Cerrar sesión")

    opcion = int(input("Seleccione una opción: ")) #se le pide al cliente ingresar opcion

    if opcion == 1: #si el cliente escribe opcion 1

        servicio = input("Ingrese el URL servicio: ") #el se le pedira el URL

        while not servicio.startswith("www.") or not servicio.endswith(".com"): #codigo mientras q no empiece con www y termine .com
            print("URL incorrecto")  # el cliente se le mostrara en pantalla url incorrecto
            servicio = input("Ingrese el URL correcto: ") # se le pedira que ingrese nuevamente el URL

        usuario = input("Ingrese su usuario: ") #una vez validada la informacion del URL, se le pedire ingrese usuario

        caracteres = string.ascii_letters + string.digits + "@#$%&*" #se crea una variable llamando a string para que el sistema nos de letras mayusculas y minusculas, digitos del 0-9 y caracteres

        contraseña = "".join(random.choice(caracteres) for i in range(12)) #se crea variable para q el sistema escoja al azar los caracteres en un rango de 12

        print(f"Su contraseña generada es: {contraseña}") #se le generada la contraseña al cliente

        print("¿Desea guardar su credencial? Si / No")#se le pregunta al cliente si desea guardar la credencial

        guardar_contraseña = input("").lower() #se crea un variable para que el cliente ingrese la opcion y si SI sI cualquiera de las formas se ha aceptada por el sistema

        if guardar_contraseña == "si": #se crea una condicion para si

            Lista.append([servicio, usuario, contraseña]) # se guarda en una lista las credenciales

            print("Contraseñas guardadas correctamente") #se le confirma al cliente q fueron guardadas

        else:

            print("Sus credenciales no fueron guardadas") #caso contrario se le mostrara que no 

    elif opcion == 2: #o si el cliente marca 2 como opcion

        print("\n--- CREDENCIALES GUARDADAS ---") # se le muestra introducion al menu

        if len(Lista) > 0: #se crea una condicion para comprobrar si existen registros mayores a  0
            print(Lista)# si hay, la lista de credenciales se mostrara

        else:
            print("No existen credenciales guardadas") # caso contrario se le mostrara un mensaje de no hay credenciales

    elif opcion == 3: #o si el cliente marca opcion 3

        print("Sesión cerrada. ¡Hasta pronto!") #se le mostrara mensaje session cerrada 
        break   #el ciclo del codigo se rompe

    else:

        print("Opción incorrecta. Intente nuevamente.") #caso contrario si el cliente no marca ninguna de las opcion validadas en el menu
                                                        #se le mostrara un mensaje de opcion incorrecta y el bucle se repite

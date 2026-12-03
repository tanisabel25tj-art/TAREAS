print("-----Bienvenido a LastPass---")   #mensaje de introduccion al sistema#

opcion1 = " 1. Generar contraseña " #variable 1 para llamarla luego#
opcion2 = " 2. Cerrar session "     #variable 2 para llamarla luego#

correo = input("Ingrese su correo electronico: ") #pedimos al usuario ingresar el correo generalmente asociado con su gmail para no solicitar clave#
while correo != "tanisa5tj@gmail.com": #pedimos la condicion mientras que no sea igual al gmail enlazado#
   print ("Correo electronico incorrecto") #muestra un mensaje de correo incorrecto#
   correo = input("Ingrese su correo electronico: ") #pide al usuario ingresar nuevamente el correo#

while True:  #Una vez validada la informacion del correo, entramos a un bucle#
         
         print (f"Seleccione una opcion: {opcion1} , {opcion2}") #mostramos el menu a seleccionar#
   
         opcion = int(input("Ingrese el número de la opción: ")) #pedimos al usuario seleccionar el numero de acuerdo al menu#

         if opcion == 1: #validamos primero si la opcion ingresada por el usuario es la correcta#
      
            servicio = input("Ingrese el URL servicio: ") #si es la correcta, el usuario debe ingresar el url#

            while not servicio.startswith("www.") or not servicio.endswith(".com"): #validamos que el url ingresado por el usuario sea el correcto#
              print ("URL incorrecto")      #si no lo es, mostrar mensaje#
              servicio = input("Ingrese el URL correcto: ")     #pedimos ingresar nuevamente el url#

            Usuario = input("Ingrese su usuario: ")      #una vez validada el url, pedimos al usuario ingresar usuario#
              
            while Usuario != "tanisa":                   #validamos el usuario si es el correcto#
             print ("Usuario incorrecto")                #si no lo es mensaje de incorrecto#
             Usuario = input("Ingrese correctamente su usuario: ")      #solicitamos nuevamente el usuario#
      
            else:
            
              contraseña = input("Ingrese la contraseña: ")    #despues de validar el usuario, solicitamos la contraseña a ingresar#
 
      
              while len(contraseña) < 8:                      #validamos la contraseña si es menor a 8 caracteres no entra#
                 print("La contraseña debe tener mínimo 8 caracteres")          #si el usuario ingresa 7 o menos, muestra mensaje#
      
                 contraseña = input("Ingrese nuevamente la contraseña: ")       #pedimos nuevamente ingresar la contraseña#

              print("Su contraseña ha sido generada con exito!!!")               #despues de validar la contraseña, mostramos mensaje de que fue generada#

    
         elif opcion == 2:              #si el usuario selecciona la opcion 2, mmuestra mensaje hasta pronto#
           print("------Hasta Pronto!!!!!-------")
           break                        #el codigo se rompe, finaliza
           
           

         else:
           print("Digite correctamente la opcion")    #si el usuario ingresa cualquier numero que no sea 1 o 2, el usuario se le mostrara un mensaje#

   



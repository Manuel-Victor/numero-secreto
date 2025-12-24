import random
def numero_secreto():
    #esta funcion nos creara un numero aleatorio del 1 al 10 
    return random.randint(1, 10)

def introduce_numero_usuario():
    #esta funcion permite que el usuario introdusca un numero que va del 1 al 10
    while True:
        try:
            numeroUsuario = int(input("Ingresa un número del 1 al 10: "))
            if 1 <= numeroUsuario <=10:
                return numeroUsuario
            else:
                print ("El número esta fuera del rango")
        except ValueError:
            print ("Ingresa un numero que este entre  1 y 10")
    
def indicaciones():
    #con esta funcion se le dan las indcaciones de juego 
    print("         ¡¡¡Hola!!!  \nBienvenido al juego 'Numero Secreto'\n"
    "Indicaciones\n"
    " - Introduce un numero del 1 al 10 \n - Tienes tres intentos para acertar\n"
    " - El jugo te ira guiando para saber si el número secreto es menor o mayor\n"
    " - En caso de no acertar en el tercer intento el juego termina\n "
    " - Ahora que conoces el juego, vamos a el...\n")



def juego():
    contador = 1 
    numeroComputadora = numero_secreto ()

    while contador <= 3:
        numeroUsuario = introduce_numero_usuario()
        if numeroUsuario == numeroComputadora:
            print (f"Has acertado en {contador}  {'intento'if contador ==1 else 'intentos'}")
            print ("¡¡FELICIDADES, HAS GANADO!!")
            break
        else:
            if numeroComputadora > numeroUsuario:
                if contador == 3:
                    print (f"El número secreto era {numeroComputadora}")
                    print ("Lo lamento el juego llego a su fin")
                    
                else:
                    print("El numero secreto es mayor")
            else:
                if contador == 3:
                    print (f"El numero secreto era {numeroComputadora}")
                    print ("Lo lamento el juego llego a su fin")
                else:
                    print("El número secreto es menor")
                    
        contador += 1 



def nuevo_juego():
    #esta funcion permitira preguntarle al usuario si desea o no volver a jugar 
    while True: 
        opcionReiniciar = (input("\ningresa 1 si deseas seguir jugando \ningresa 2 si deseas salir del juego "))

        if opcionReiniciar == "1":
            print("!!NUEVO INTENTO!!")
        elif opcionReiniciar == "2":
            print("Nos vemos pronto")
            break
        else:
            print("la opción que escogiste, no escorrecta")

def primer_juego():
    indicaciones()
    juego()



primer_juego()
nuevo_juego()


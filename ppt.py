nombre1 = input("Hola jugador 1, cual es tu nombre? ")
nombre2 = input("Hola jugador 2, cual es tu nombre? ")

nombre1= nombre1.lower()
nombre2= nombre2.lower()

jugador1 = input ("Hola " + nombre1 + ", que eliges? piedra, papel o tijera?  ")
jugador2 = input ("Hola " + nombre2 + ", que eliges? piedra, papel o tijera?  ")

condicion1= jugador1 == "piedra" and jugador2 == "tijera"
condicion2= jugador1 == "papel" and jugador2 == "piedra"
condicion3= jugador1 == "tijera" and jugador2 == "papel"

if jugador1 == jugador2:
    print ("Empate!")
elif condicion1 or condicion2 or condicion3:
    print ("Jugador 1 gana!")
else:
    print ("Jugador 2 gana!")

while True:
    repetir = input("Quieres jugar otra vez? (si/no): ").lower()
    if repetir == "si":
        jugador1 = input ("Hola " + nombre1 + ", que eliges? piedra, papel o tijera?  ")
        jugador2 = input ("Hola " + nombre2 + ", que eliges? piedra, papel o tijera?  ")

        condicion1= jugador1 == "piedra" and jugador2 == "tijera"
        condicion2= jugador1 == "papel" and jugador2 == "piedra"
        condicion3= jugador1 == "tijera" and jugador2 == "papel"
    
        if jugador1 == jugador2:
                print ("Empate!")
        elif condicion1 or condicion2 or condicion3:
                print ("Jugador 1 gana!")
        else:
                print ("Jugador 2 gana!")
    elif repetir == "no":
            print("Gracias por jugar. ¡Hasta luego!")
            break
    else:
            print("Por favor, responde con 'si' o 'no'.")  
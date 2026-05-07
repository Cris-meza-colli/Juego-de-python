import random
import time


vidas = 3
nivel = 1

print("Bienvenido a la garganta del diablo 👋,")
print(" ")

time.sleep(2)

nombre = input("¿Cuál es tu nombre? 🤷")
print(" ")

time.sleep(2)

print("Hola", nombre, "👋, solo para avisarte, ten cuidado con lo que haces o vas a estar como arturo con su internet de temu 🛜")
print(" ") 

time.sleep(2) 

while vidas > 0:
    time.sleep(2)
    print("Estas en el nivel", nivel, "y tienes", vidas, "vidas.") 
    time.sleep(2)

    if nivel == 1:
        decision = input("¿Quieres entrar en la garganta? (sí 👍/no 👎): ")
        if decision == "si":
            print("Entras a la garganta del diablo 🚶.")
            print(" ")
            nivel += 1
        else:
            print("Decides no entrar y encima pierdes una vida por ser un noobsito 👻")
            vidas -= 1
        if vidas == 0:
            print("Has perdido todas tus vidas por que sos un noobsito, game over :( 😭).")
            break
    elif nivel == 2:
        camino = input("Hay 2 caminos adelante de ti, uno a la izquierda y otro la derecha, Cual eliges? (izquierda ⬅️/derecha ➡️):")

        if camino == "izquierda":
            time.sleep(2)
            print("Has elegido el camino de la izquierda, pero es una trampa 🪤 y pierdes una vida 💔 por ser un noobsito ultra mega hiper super noobsito")
            vidas -= 1
        elif camino == "derecha":
            time.sleep(2)
            print("Has elegido el camino de la derecha, te encuentras un cheto 🍠 y te lo comes y ahora ya nunca tienes hambre 😋, avanzas al siguiente nivel.")
            print(" ")
            nivel += 1


#aqui empieza el nivel 3
    elif nivel == 3:
        time.sleep(2)
        print("En este nivel, te encuentras con un bug de python 🐛, y te dise noobsito. ")
        time.sleep(2)
        opcion = input("¿Qué haces? (huir como un noobsito 🏃‍➡️/luchar y ser un macho macho peludo ⚔️): ")
        
        if opcion == "luchar y ser un macho macho peludo":
            time.sleep(1)
            resultado = random.randint(1, 2)

            if resultado == 1:
                time.sleep(1)
                print("Has derrotado al bug de python con los poderes de ricardo rivera python ⚔️🐛💀, le llamas un noobsito de vuelta y avanzas al siguiente nivel.")
                print(" ")
                nivel += 1
            elif resultado == 2:
                time.sleep(1)
                print("El bug de python te ha derrotado por tu mal script ⚔️🐛👑, y te llama un noobsito mega hiper sigma super duper noobsito, pierdes una vida por ser un noobsito.")
                print(" ")
                vidas -= 1
        if opcion == "huir como un noobsito": 
            time.sleep
            resultado = random.randint(1, 2)

            if resultado == 1:
                time.sleep(1)
                print("El bug de python te alcanza y te hace un ataque doble sacandote 2 vidas 🏃‍➡️🐛⚔️ 💔💔")
                vidas -= 2

            elif resultado == 2:
                time.sleep(1)
                print("Enrealidad escapaste del bug y corres a la salida y nunca vuelves 🏁")
                print(" ")
                time.sleep(2)
                print("Final (ESCAPASTE) 🙌🏃‍➡️")
                time.sleep(4)
                break
    elif nivel == 4:
        time.sleep(1)
        print("La batalla sigma final contra el jefe final q se llama pedro el asesino 🥷")
        print(" ")
        while vidas > 0:

            vida_pedro = 1

            time.sleep(2)
            input("Presiona enter para bailar a pedro el asesino 🕺")

            dado_player = random.randint(1, 6)
            dado_pedro = random.randint(1, 6)

            print("Tu baile poder:", dado_player)
            print("Pedro baile poder:", dado_pedro)

            if dado_player > dado_pedro:
                vida_pedro -= 1
                print("Has bailado mas sigma a pedro 🕺, tienes", vidas, "vidas y", vida_pedro, "vidas de pedro" )
                print(" ")
                

            elif dado_player < dado_pedro:
                vidas -= 1
                print("Pedro bailo mas chetos que ti 🕺 y te sentis peor que arturo jugando minecraft con su internet, tienes", vidas, "vidas y", vida_pedro, "vidas de pedro")
                print(" ")

                
            else:
                print("Los dos bailes 🕺 fueron bastante chetos pero nadie gano ❌, continua")
                print(" ")
            if vida_pedro == 0:
                print("Felicidades 🎊 has ganado el juego y no sos un noobsito YAY-") 

















if vidas == 0:
    print("Has perdido todas tus vidas por ser un noobsito, game over 💀.")

jugarotravez = input("¿Quieres jugar otra vez❔ (sí/no): ")

if jugarotravez == "si":
    vidas = 3
    nivel = 1
    print("A bueno, directamente haz click a play otra vez 🤦.")
    time.sleep(2)
else:
    print("Gracias por jugar, adiós 😃!")
import random
import pokedex
import pokemon_clases

class Pokemon:
    def __init__(self, nombre, hp_maximo, energia_maxima):
        self.nombre = nombre
        self.__hp_actual = hp_maximo
        self.__hp_maximo = hp_maximo
        self.__energia_actual = energia_maxima
        self.__energia_maxima = energia_maxima
        self.paralizado = False


    @property
    def hp_maximo(self):
        return self.__hp_maximo
    
    @property
    def hp_actual(self):
        return self.__hp_actual
    
    @property
    def energia_actual(self):
        return self.__energia_actual
    
    @property
    def energia_maxima(self):
        return self.__energia_maxima
    
    @hp_actual.setter
    def hp_actual (valor):
        if valor < 0:
            Pokemon.__hp_actual = 0
        elif valor > Pokemon.hp_maximo:
            Pokemon.__actual = Pokemon.hp_maximo
        else:
            Pokemon.__energia_acual = 0

    @energia_actual.setter
    def energia_actual (valor):
        if valor < 0:
            Pokemon.__energia_maxima = 0
        elif valor > Pokemon.__energia_maxima:
            Pokemon.__energia_acual = Pokemon.__energia_maxima
        else:
            Pokemon.__energia_acual = 0
################
    def pokemon_activo():
        return hp_actual > 0

    def pokemon_defensa():
        costo_defensa = 5
        if energia_actual >= costo_defensa:
            energia_actual -= costo_defensa
            self.en_defensa = True
            print(f"{nombre} se pone en posicion defensiva")
        else:
            print("No tienes sufieicente EP para defender")
    def descansar():
        restauracion  = 20
        energia_actual += restauracion
        print(f"{nombre} descansa y recupera {restauracion}")


#########################################################
def crear_pokemon(numero_pokemon):
    datos = pokedex[numero_pokemon]
    tipo = datos["tipo"]

    if tipo == "Fuego":
        return pokemon_clases.PokemonFuego(datos["nombre"], datos["hp"], datos["ep"])
    elif tipo == "Agua":
        return pokemon_clases.PokemonAgua(datos["nombre"], datos["hp"], datos["ep"])
    elif tipo == "Planta":
        return pokemon_clases.PokemonPlanta(datos["nombre"], datos["hp"], datos["ep"])
    elif tipo == "Electrico":
        return pokemon_clases.PokemonElectrico(datos["nombre"], datos["hp"], datos["ep"])

def mostrar_catalogo():
    pokedex.mostrar_catalogo_disponible()

def elegir_pokemon(jugador):
    mostrar_catalogo()
    while True:
        try:
            opcion = int(input("Ingrese el pokemon que desea elegir:"))
            if not opcion in pokedex:
                print("Numero invalido intente de nuevo")
                continue
            return crear_pokemon(opcion)
        except:
            print ("Entrada invalida ingrese un numero.")

def accion_pokemon(pokemon):
    print(f"TURNO DE {pokemon.nombre}")
    print(f"[HP {hp_actual}/{hp_maxima}] | [EP: {energia_actual}/{energia_maxima}]")
    print("1. Atacar (Costo: 15 EP)\n 2. Defender (coato: 5 EP)\n 3. Decansar (Restaurar: 20 EP)")
    while True:
        try:
            opcion = int(input("> Opcion"))
            if opcion in (1, 2, 3):
                return opcion
            else:
                print("Ingrese una opcion valida.")
        except:
            print("Ingrese solo numeros del 1 al 3")

def accion_bot(pokemon):
    opcion = random.randint(1, 3)
    print(f"Tu adversario ha elegido: {opcion}")
    return opcion

def pelea(accion, atacante, defendo):
    if accion == 1:
        atacante.atacar(defensor)
    elif accion == 2:
        atacante.defender()
    elif accion == 3:
        atacante.descansar()

def turno(pokemon, bot, oponente):
    if pokemon.paralizado == True:
        print(f"{pokemon.nombre} esta paralizado, pierde su turno")
        pokemon.paralizado = False
        return
    if bot:
        accion = accion_bot(pokemon)
    else:
        accion = accion_pokemon(pokemon)
    
    #******

def batalla(pokemon1, pokemon2, modo):
    print("!COMIENZA LA BATALLA!")
    print(f"{pokemon1.nombre} vs {pokemon2.nombre}")
    while pokemon1.pokemon_activo() and pokemon2.pokemon_activo():
        turno(pokemon1, bot=False, oponente=pokemon2)
        if not pokemon2.pokemon_activo():
            break

        if modo == "PvE":
            turno(pokemon2, bot=True, oponente=pokemon1)
        else:
            turno(pokemon2, bot=False, oponente=pokemon1)

        if not pokemon1.pokemon_activo():
            break
    if pokemon1.pokemon_activo():
        print(f"{pokemon1.nombre} gana la batalla")
    else:
        print(f"{pokemon2.nombre} gana la batalla")

##############################################################
def ejecutar():

    print("Seleccione el Modo de Juego: ")
    print("1. Jugador vs Jugador")
    print("2. Jugador vz Computadora")

    while True:
        try:
            opcion_modo_juego = int(input("> Opcion: "))
            if opcion_modo_juego in [1, 2]:
                break
            print("opcion invalida")
        except:
                print("Ingrese una opcion valida")

        pokemon1 = elegir_pokemon("Jugador 1")
        print(f"Has seleccionado a {pokemon1.nombre}")

        if opcion_modo_juego == 2:
            print("Bot eligiendo contrincante.")
            numero_random = random.randint(1, len(pokedex))
            pokemon2 = elegir_pokemon(numero_random)
            print(f"El bot eligio a {pokemon2.nombre}")
            batalla(pokemon1, pokemon2, modo="PvE")
        else:
            pokemon2 = elegir_pokemon("Jugador 2")
            print(f"{pokemon2.nombre} listo!")
            batalla(pokemon1, pokemon2, modo="PvP")
                
            
                


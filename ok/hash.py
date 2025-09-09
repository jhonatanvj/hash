from datetime import datetime
import random
import time

primos = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
actual = datetime.now()
micro = actual.microsecond

def serie(recursiones_restantes):

    
    if recursiones_restantes <= 0:
        return

    primoaleatorio = random.choice(primos)

    lista = []
    contador = {i: 0 for i in range(21)} 

    for _ in range(500):
        actuala = datetime.now()
        microa = actuala.microsecond
        microf=micro-microa
        seg = actual.second
        numeroi = (microf * primoaleatorio + seg * 7) % 10000 
        eleccion = numeroi % 21
        lista.append(eleccion)
        contador[eleccion] += 1 
    if recursiones_restantes <= 1:

        if any(frecuencia == 0 for frecuencia in contador.values()):
            serie(1)
            return
        
        
        print("Frecuencia de cada número:")
        print(microf)
        for numero, frecuencia in sorted(contador.items()):
            print(f"Número {numero}: {frecuencia} veces")

    time.sleep(random.uniform(0.2, 0.5))  
    serie(recursiones_restantes - 1)


serie(3)

















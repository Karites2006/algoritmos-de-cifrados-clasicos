import numpy as np
import pandas as pd


def lacedemonio_cifrar(texto: str, circunferencia: int, longitud: int) -> str:
    import numpy as np
    """
    Dado un texto crea un cifrado de lacedemonio con un salto determinado y una longitud
    Pasa el texto a una matriz para luego leerla al reves

    texto: el texto por cifrar
    circunferencia: numero de filas de la matriz
    longitud: numero de columnas de la matriz
    """
    #creamos matriz
    matriz_aux = [["" for _ in range(longitud)] for _ in range(circunferencia)]
    cont: int = 0
    texto_aux = texto.replace(" ","")
    #llemanos matriz
    for i in range(circunferencia):
        for j in range(longitud):
            if cont >= len(texto_aux):
                matriz_aux[i][j] = "_"
            else:
                matriz_aux[i][j] = texto_aux[cont]
                cont += 1

    #leemos la matriz
    resultado = ""
    for i in range(longitud):
        for j in range(circunferencia):
            resultado = resultado + matriz_aux[j][i]

    return resultado

def lacedemonio_descifrar(texto: str, salto: int) -> str:
    """
    Funcion para descifrar textos de lacedemonio, donde el mensaje se obtiene haciendo saltos de 
    una letra a otra

    texto: el texto en un string con el texto cifrado
    salot: un entero del salto que hay que realizar
    """
    resultado: str = texto[0]
    for i in range(salto):
        x: int = salto+i
        while x < len(texto):
            resultado = resultado + texto[x]
            x += salto   
    return resultado

def cesar_cifrar(texto:str, salto: int)-> str:
    """
    Aplica el metodo de cifrado de cesar en un texto con un salto determinado

    texto: texto sin cifrar
    salto: un salto de valor menor que 27 ha de ser positivo
    """
    #valores iniciales
    abecedario = "abcdefghijklmnopqrstuvwxyz"
    resultado: str = ""
    #ciframos el texto
    for letra in texto:
        resultado += abecedario[(abecedario.find(letra)+salto)%26]

    return resultado

def cesar_descifrar(texto: str, salto: int) -> str:
    """
    Descifra un texto cifrado con el cifrado cesar

    texto: texto cifrado de forma cesar

    salto: salto del cifrado ha de ser positivo y menor que 26
    """
    #valores iniciales
    abecedario = "abcdefghijklmnopqrstuvwxyz"
    resultado: str = ""
    #ciframos el texto
    for letra in texto:
        resultado += abecedario[(abecedario.find(letra)-salto)%26]
    return resultado

def alberti_cifrar(texto: str, inicial: str, periodo: int, avance: int, direccion: bool=True) -> str:
    """
    Ejecuta un cifrado segun el disco de alberti

    texto: texto a cifrar
    inicial: marca la posicion inicial de como ha de colocarse el disco, tendra la sintaxis Aa
    periodo: cada cuantas letras realizara el avance
    avence: el numero de movimientos que realiza en disco cada vez ha de ser positivo
    direccion: si es True se realizada hacia la izquierda y si es false hacia la derecha
    """
    #discos iniciales
    disco_mayus ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    disco_minus ="abcdefghijklmnopqrstuvwxyz"
    #posiciones iniciales de los discos
    pos_arriba = disco_mayus.find(inicial[0])
    pos_abajo = disco_minus.find(inicial[1])
    cont=0
    resultado = ""
    for letra in texto:
        resultado += disco_minus[(((disco_mayus.find(letra)-pos_arriba)%26)+pos_abajo)%26]
        cont += 1
        if cont>=periodo:
            cont=0
            pos_abajo += avance if direccion else -avance
    return resultado

def alberti_descifrar(texto: str, inicial: str, periodo: int, avance: int, direccion: bool=True) -> str:
    """
    Ejecuta un descifrado segun el disco de alberti

    texto: texto a cifrar
    inicial: marca la posicion inicial de como ha de colocarse el disco, tendra la sintaxis Aa
    periodo: cada cuantas letras realizara el avance
    avence: el numero de movimientos que realiza en disco cada vez ha de ser positivo
    direccion: si es True se realizada hacia la izquierda y si es false hacia la derecha
    """
        #discos iniciales
    disco ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    #posiciones iniciales de los discos
    cont=0
    resultado = ""
    diferencia = -disco.find(inicial[0])+disco.find(inicial[1].upper())
    cambio=0
    for letra in texto:
        resultado+=disco[(disco.find(letra)-diferencia-cambio)%26]
        print(disco[(disco.find(letra)-diferencia-cambio)%26])
        cont += 1
        if cont>=periodo:
            cont=0
            cambio += avance if direccion else -avance
    return resultado

def contar_letras(texto: str) -> dict:
    diccionario = {}


    for letra in texto:
        if letra not in diccionario:
            diccionario[letra] = 0
        diccionario[letra] += 1
    return diccionario

def indice_coincidencia(texto: str) -> float:
    sumatorio = 0   
    diccionario = contar_letras(texto)

    for letra in diccionario:
        sumatorio += diccionario[letra]*(diccionario[letra]-1)

    return sumatorio/(len(texto)*(len(texto)-1))

def kullback(texto: str) -> tuple[float, float, float]:
    kr=0.0385
    kp=0.0667

    diccionario = {}
    sumatorio = 0

    for letra in texto:
        if letra not in diccionario:
            diccionario[letra] = 0
        diccionario[letra] += 1


    for letra in diccionario:
        sumatorio += diccionario[letra]*(diccionario[letra]-1)

    gamma_r=len(texto)*(len(texto)-1)*kr
    gamma_p=len(texto)*(len(texto)-1)*kp

    return (gamma_r,gamma_p,sumatorio)

def bellaso(texto: str,clave: str) -> str:
    """
    Se introduce el texto y la clave ambas en mayuscula
    Como la operacion de cifrado y descifrado de bellaso son inversas una de otra
    no hace falta una operacion opuesta a esta
    """
    avance = {
        'A': 0, 'B': 0, 'C': 1, 'D': 1, 'E': 2, 'F': 2,
        'G': 3, 'H': 3, 'I': 4, 'J': 4, 'K': 5, 'L': 5,
        'M': 6, 'N': 6, 'O': 7, 'P': 7, 'Q': 8, 'R': 8,
        'S': 9, 'T': 9, 'U': 10, 'V': 10, 'W': 11, 'X': 11,
        'Y': 12, 'Z': 12
    }
    abece_1="ABCDEFGHIJKLM"
    abece_2="NOPQRSTUVWXYZ"

    cont=0
    pos=0
    res=""
    while pos < len(texto):
        avance_ciclo = avance[clave[cont]]
        if texto[pos] in abece_1:
            res += abece_2[(abece_1.find(texto[pos])-avance_ciclo)%13]
        else:
            res += abece_1[(abece_2.find(texto[pos])+avance_ciclo)%13] 
        cont+=1
        if cont >= len(clave):
            cont=0           
        pos+=1    
        
    return res

def crear_virgenere():
    import pandas as pd

    alfabeto = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    matriz = []
    for i in range(len(alfabeto)):
        fila = alfabeto[i:] + alfabeto[:i]
        matriz.append(fila)

    vigenere = pd.DataFrame(matriz, index=alfabeto, columns=alfabeto)
    return vigenere

def vigenere_cifrar(texto: str, clave: str, modo=True) -> str:
    """
    Realiza un cifrado segun la tabla de virgene, si modo = true se ejecuta cifrado 
    key-autokey si modo =false text-autokey
    Usa pandas para la tabla de virgene
    """
    #creamos tabla de Virgene
    virgenere = crear_virgenere()
    if modo: 
        pos=0
        cont=0
        res=""
        while pos < len(texto):
            res += virgenere.loc[clave[cont],texto[pos]]
            cont = cont+1 if cont<len(clave)-1 else 0
            pos+=1
    else:
        pos=0
        cont=0
        res=""
        while pos < len(clave):
            res += virgenere.loc[clave[cont],texto[pos]]
            cont = cont+1 if cont<len(clave)-1 else 0
            pos+=1

        while pos < len(texto):
            clave = texto[pos-len(clave):pos]
            while cont < len(clave) and pos < len(texto):
                res += virgenere.loc[clave[cont],texto[pos]]
                cont = cont+1 if cont<len(clave)-1 else 0
                pos+=1
    
    return res

def vigenere_descifrar(texto: str, clave: str, modo=True)-> str:
    """
    descifra un cifrado segun la tabla de virgenere si modo =true se usa key-autotext
    y si modo=False text-autokey
    TODO
        hacer la forma text-autokey
    """
    virgenere = crear_virgenere()

    if modo:
        pos=0
        cont=0
        res=""
        while pos < len(texto):
            serie = virgenere.loc[clave[cont]]
            res += serie[serie==texto[pos]].index
            cont = cont+1 if cont<len(clave)-1 else 0
            pos+=1
    
    return res

def ver_orden(clave: str) -> str:
    abece="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    res=clave
    valor=1
    for i in abece:
        for j in range(len(clave)):
            if i == clave[j]:
                res=res.replace(clave[j],str(valor)+" ",1)
                valor += 1

    return res 

def descifrar_homofonico(clave: str, numeros: list[str]) -> str:
    res=""

    for numero in numeros:
        res = res + clave[(int(numero)-1)%len(clave)]

    return res

def crear_matriz_playfair(clave: str):
    import pandas as pd

    abcde="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for letra in clave:
        abcde=abcde.replace(letra,"")

    abcde=clave+abcde

    import numpy as np

    matriz = np.zeros((5,5),dtype=str)
    cont=0
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            matriz[i][j]=abcde[cont]
            cont+=1

    return pd.DataFrame(matriz)

def descifrar_playfair(texto: str, clave: str) ->  str:
    df = crear_matriz_playfair(clave)
    print(df)

    res = ""
    for i in range(len(texto)):
        if i%2==0:
            letra1 = texto[i]
            letra2= texto[i+1]
            valores1=np.where(df == letra1)
            valores2=np.where(df == letra2)

            if valores1[0] == valores2[0]:
                res = res + str(df.iloc[valores1[0],(valores1[1]+1)%5]) + str(df.iloc[valores2[0],(valores2[1]+1)%5])
            elif valores1[1] == valores2[1]:
                res = res + str(df.iloc[(valores1[0]+1)%5,valores1[1]])+ str(df.iloc[(valores2[0]+1)%5,valores2[1]])
            else:
                res = res + str(df.iloc[valores2[0], valores1[1]]) + str(df.iloc[valores1[0], valores2[1]])

    return res 


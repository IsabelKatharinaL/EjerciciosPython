# Escribe una función que reciba dos palabras (String) y retorne
# verdadero o falso (Bool) según sean o no anagramas.
# - Un Anagrama consiste en formar una palabra reordenando TODAS
#   las letras de otra palabra inicial.
# - NO hace falta comprobar que ambas palabras existan.
# - Dos palabras exactamente iguales no son anagrama.

def anagrama(palabras)-> bool:
    #separamos las palabras
    pal_list=palabras.split(' ', 1)
    pal1=pal_list[0]
    pal2=pal_list[1]

    dev=False
    list_aux=[]
    
    if pal1!=pal2:
        #analizamos si las palabras contienen las mismas letras
        for i in pal1:
            if not i in pal2:
                break
        else:
            dev=True
 
    return dev
        



def main():
    palabras=input('Escribe dos palabras separadas por un espacio:')
    res=anagrama(palabras)
    print(f'Resultado: {res}')

if __name__=="__main__":
    main()
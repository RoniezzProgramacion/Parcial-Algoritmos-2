def busqueda_secuencial(lista, elemento):
    posicion = 0

    while posicion < len(lista):
        if lista[posicion] == elemento:
            return posicion
        posicion = posicion + 1

    return -1


def main():
    lista = [15, 25, 35, 45, 55, 65, 75, 85, 95]
    elemento = 65

    resultado = busqueda_secuencial(lista, elemento)

    if resultado != -1:
        print("El elemento se encuentra en la posicion:", resultado + 1)
    else:
        print("El elemento no se encuentra en la lista")


main()
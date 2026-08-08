def busqueda_lineal(lista, elemento):
    posicion = 0

    for numero in lista:
        if numero == elemento:
            return posicion
        posicion = posicion + 1

    return -1


def main():
    lista = [12, 23, 35, 44, 56, 67, 78, 89, 90, 98]
    elemento = 56

    resultado = busqueda_lineal(lista, elemento)

    if resultado != -1:
        print("El elemento se encuentra en la posicion:", resultado + 1)
    else:
        print("El elemento no se encuentra en la lista")


main()
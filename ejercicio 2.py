def busqueda_binaria(lista, elemento):
    inicio = 0
    final = len(lista) - 1

    while inicio <= final:
        medio = (inicio + final) // 2

        if lista[medio] == elemento:
            return medio

        if lista[medio] < elemento:
            inicio = medio + 1
        else:
            final = medio - 1

    return -1


def main():
    lista = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    elemento = 90

    resultado = busqueda_binaria(lista, elemento)

    if resultado != -1:
        print("El elemento se encuentra en la posicion:", resultado + 1)
    else:
        print("El elemento no se encuentra en la lista")


main()
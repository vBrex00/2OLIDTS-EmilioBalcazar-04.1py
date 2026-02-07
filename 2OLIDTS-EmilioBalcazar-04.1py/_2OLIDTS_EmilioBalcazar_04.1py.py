maxf = 3
maxc = 3

def impresion(a):
    print("Los valores de la matriz son:")
    for f in range(maxf):
        for c in range(maxc):
            print(a[f][c], end=" ")
        print()

def captura_arreglo(a):
    for f in range(maxf):
        for c in range(maxc):
            while True:
                try:
                    print(f"Ingrese el valor para la posicion [{f+1}][{c+1}]: ", end="")
                    valor = int(input())
                    a[f][c] = valor
                    break
                except ValueError:
                    print("ERROR: Debe ingresar un numero entero.")
    return a

def suma_filas(a):
    print("\nSuma por filas:")
    for f in range(maxf):
        suma = sum(a[f])
        print(f"Fila {f+1}: {suma}")

def suma_columnas(a):
    print("\nSuma por columnas:")
    for c in range(maxc):
        suma = sum(a[f][c] for f in range(maxf))
        print(f"Columna {c+1}: {suma}")

def promedio_matriz(a):
    print("\nPromedio general:")
    valores = [a[f][c] for f in range(maxf) for c in range(maxc)]
    suma_total = sum(valores)
    promedio = suma_total / len(valores)
    print(f"Suma total: {suma_total}")
    print(f"Promedio: {promedio:.2f}")

def transpuesta(a):
    print("\nMatriz transpuesta:")
    for c in range(maxc):
        for f in range(maxf):
            print(a[f][c], end=" ")
        print()

def mostrar_menu():
    print("\n1. Ver matriz")
    print("2. Suma por filas")
    print("3. Suma por columnas")
    print("4. Promedio")
    print("5. Transpuesta")
    print("6. Salir")

def procesar_opcion(opcion, matriz):
    if opcion == 1:
        impresion(matriz)
        return True
    elif opcion == 2:
        suma_filas(matriz)
        return True
    elif opcion == 3:
        suma_columnas(matriz)
        return True
    elif opcion == 4:
        promedio_matriz(matriz)
        return True
    elif opcion == 5:
        transpuesta(matriz)
        return True
    elif opcion == 6:
        print("Adios")
        return False
    else:
        print("Opcion invalida")
        return True

def main():
    print("Captura de valores a una Matriz NxM")
    arreglo_bidimensional = [[0] * maxc for _ in range(maxf)]
    matriz_resultado = captura_arreglo(arreglo_bidimensional)
    impresion(matriz_resultado)
    
    continuar = True
    while continuar:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opcion: "))
            continuar = procesar_opcion(opcion, matriz_resultado)
        except ValueError:
            print("Debe ingresar un numero.")

if __name__ == "__main__":
    main()
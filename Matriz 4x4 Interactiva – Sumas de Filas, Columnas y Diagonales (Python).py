import random  # Librería para generar números aleatorios

# ============================================
# VARIABLES INICIALES
# ============================================
matriz = []             # Lista que contendrá nuestra matriz 4x4
sumaFila = 0            # Almacena la suma de una fila específica
sumaCol = 0             # Almacena la suma de una columna específica
sumaDp = 0              # Almacena la suma de la diagonal principal
sumaDi = 0              # Almacena la suma de la diagonal inversa
n = 4                   # Tamaño de la matriz (4 filas x 4 columnas)

# ============================================
# MENÚ INICIAL
# ============================================
# Se muestra el menú por primera vez y se guarda la opción elegida por el usuario
opc = int(input('''Digite opción a realizar:
               1. Llenar matriz
               2. Sumar una fila
               3. Sumar una columna
               4. Sumar y mostrar diagonal principal
               5. Sumar y mostrar diagonal inversa
               6. Salir
Ingrese opción: '''))

# ============================================
# BUCLE PRINCIPAL → Repite hasta que el usuario elija salir
# ============================================
while opc != 6:  # Mientras no sea la opción 6 (salir) seguirá repitiendo
    
    # OPCIÓN 1 → Llenar la matriz con números aleatorios
    if opc == 1:
        matriz = []  # Reinicia la matriz (en caso de que ya estuviera llena)
        print("\nMatriz generada:")
        for i in range(n):  # Recorre las filas (0 a 3)
            matriz.append([])  # Agrega una nueva fila vacía
            for j in range(n):  # Recorre las columnas (0 a 3)
                # Genera un número aleatorio entre 1 y 10 y lo agrega a la fila
                matriz[i].append(random.randint(1, 10))
                print(matriz[i][j], end=" ")  # Muestra el número generado en la misma línea
            print()  # Salto de línea después de cada fila
    
    # OPCIÓN 2 → Sumar una fila específica
    elif opc == 2:
        if matriz:  # Verifica que la matriz ya haya sido llenada
            fila = int(input("Digite fila a sumar (0-3): "))  # Pide número de fila
            if 0 <= fila < n:  # Verifica que el número esté dentro del rango
                sumaFila = 0  # Reinicia el acumulador
                for i in range(n):  # Recorre las columnas de esa fila
                    sumaFila += matriz[fila][i]  # Suma el valor
                print(f"La suma de la fila {fila} es: {sumaFila}")
            else:
                print("Fila no válida")  # Mensaje de error si la fila no existe
        else:
            print("Primero debe llenar la matriz (opción 1).")
    
    # OPCIÓN 3 → Sumar una columna específica
    elif opc == 3:
        if matriz:
            col = int(input("Digite columna a sumar (0-3): "))  # Pide número de columna
            if 0 <= col < n:  # Verifica que la columna exista
                sumaCol = 0  # Reinicia el acumulador
                for i in range(n):  # Recorre las filas sumando el valor de esa columna
                    sumaCol += matriz[i][col]
                print(f"La suma de la columna {col} es: {sumaCol}")
            else:
                print("Columna no válida")
        else:
            print("Primero debe llenar la matriz (opción 1).")
    
    # OPCIÓN 4 → Sumar y mostrar la diagonal principal
    elif opc == 4:
        if matriz:
            sumadiagonalprincipal = 0  # Reinicia acumulador
            print("Diagonal principal:", end=" ")
            for i in range(n):
                valor = matriz[i][i]  # Toma las posiciones [0,0], [1,1], [2,2], [3,3]
                print(valor, end=" ")  # Muestra el valor
                sumadiagonalprincipal += valor  # Acumula
            print(f"\nSuma de la diagonal principal: {sumadiagonalprincipal}")
        else:
            print("Primero debe llenar la matriz (opción 1).")
    
    # OPCIÓN 5 → Sumar y mostrar la diagonal inversa
    elif opc == 5:
        if matriz:
            sumadiagonalinversa = 0  # Reinicia acumulador
            print("Diagonal inversa:", end=" ")
            for i in range(n):
                valor = matriz[i][n - 1 - i]  # Toma [0,3], [1,2], [2,1], [3,0]
                print(valor, end=" ")  # Muestra el valor
                sumadiagonalinversa += valor  # Acumula
            print(f"\nSuma de la diagonal inversa: {sumadiagonalinversa}")
        else:
            print("Primero debe llenar la matriz (opción 1).")
    
    # Si la opción no es válida
    else:
        print("Opción inválida. Intente de nuevo.")
    
    # ============================================
    # Vuelve a pedir la opción después de cada operación
    # ============================================
    opc = int(input(
        "\nDigite opción a realizar:\n"
        "1. Llenar matriz\n"
        "2. Sumar una fila\n"
        "3. Sumar una columna\n"
        "4. Sumar y mostrar diagonal principal\n"
        "5. Sumar y mostrar diagonal inversa\n"
        "6. Salir\n\n"
    ))

# Mensaje final cuando se sale del bucle
print("Saliendo del programa... ¡Hasta luego!")

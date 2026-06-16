def imprimir(mat):
    for f in mat:
        print(f)
    print()


def validar(lab, res, f, c):

    if f < 0 or f >= len(lab):
        return False

    if c < 0 or c >= len(lab[0]):
        return False

    if lab[f][c] == 0:
        return False

    if res[f][c] == 1:
        return False

    return True


def laberinto(lab, res, f, c, vidas):

    if vidas <= 0:
        return False

    if f == 0 and c == 0:

        res[f][c] = 1

        print("Camino encontrado")
        imprimir(res)

        return True

    if validar(lab, res, f, c):

        res[f][c] = 1

        if lab[f][c] == -1:
            vidas = vidas - 1

        elif lab[f][c] == -2:
            vidas = vidas - 2

        if vidas <= 0:

            print("Sin vidas")
            res[f][c] = 0

            return False

        print("Vidas:", vidas)
        imprimir(res)

        if laberinto(lab, res, f + 1, c, vidas):      # Abajo
            return True

        elif laberinto(lab, res, f, c + 1, vidas):    # Derecha
            return True

        elif laberinto(lab, res, f - 1, c, vidas):    # Arriba
            return True

        elif laberinto(lab, res, f, c - 1, vidas):    # Izquierda
            return True

        else:

            res[f][c] = 0
            return False

    return False


lab = [
    [1,1,1,1,0,1,1,1,1],
    [-2,0,0,-1,0,1,0,1,0],
    [1,1,0,1,1,1,0,1,0],
    [0,1,0,-1,0,0,0,-1,0],
    [1,1,1,1,1,1,1,1,0],
    [-1,0,0,0,0,0,0,1,1],
    [1,1,1,1,-1,1,1,1,0],
    [1,0,0,1,0,1,0,1,0],
    [1,1,-1,1,1,1,0,1,1]
]

res = [[0 for _ in range(9)] for _ in range(9)]

print("LABERINTO ORIGINAL")
imprimir(lab)

if laberinto(lab, res, 8, 0, 3):

    print("Escapamos")
    print("Matriz solucion")
    imprimir(res)

else:

    print("SIN SALIDA")
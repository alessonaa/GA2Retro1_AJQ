# ---------------------------------------------------
#                A L E S S A N D R A
# ---------------------------------------------------

peso = input(" ¿Cual es tu peso en kg? : ")
estatura = input(" ¿Cual es tu estatura en m? : ")

imc = round( float(peso) / float(estatura) ** 2 , 2)
print( " Tu indice de masa corporal es " + str(imc))
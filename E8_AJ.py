# ---------------------------------------------------
#                A L E S S A N D R A
# ---------------------------------------------------

cantidad = float(input(" Cantidad que desea invertir : "))
intereses = float(input(" Ingrese interés porcentual anual :"))
anios = int(input(" Ingrese los años : "))
print("Capital final : " + str(round(cantidad * (intereses / 100 + 1) ** anios, 2)))

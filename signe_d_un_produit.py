nombre1=float(input("Entrez le premier nombre: "))
nombre2=float(input("Entrez le deuxième nombre: "))
if nombre1 == 0 and nombre2 == 0:
    print("le produit est nul")
elif (nombre1 > 0 and nombre2 > 0) or (nombre1 < 0 and nombre2 < 0):
    print("Produit positif")
else:
    print("Produit négatif")
    

note=float(input("Entrez la note: "))
if note < 0 or note > 20:
    print("Note invalide")
elif note >= 16:
    print("Très bien")
elif note >= 14:
    print("Bien")
elif note >= 12:
    print("Assez bien")
elif note>=10:
    print("Passable")
elif note <10:
    print("Non admis")
else:
    print("note invalide")
    


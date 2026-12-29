prix=float(input("prix au compteur: "))
heure=int(input("entrez l'heure: "))
if prix <0 or heure <0 or heure > 23:
    print("erreur")
elif heure >= 20 or heure < 6 :
 payer = prix * 1.5
 print(f"le prix à payer est: {payer:.2f} DH")
else: 
   payer= prix
   print(f"le prix à payer est: {payer:.2f} DH")
   


 
import math

#fonction saisir_Rayon

def saisir_Rayon():
    rayon=float(input("Rayon: "))
    while rayon<0:
        print("Veuiller reprendre")
        rayon=float(input("Rayon:"))
    return rayon

#Fonction Perimetre

def perimetre(rayon):
    return 2*math.pi*rayon

#Fonction surface

def surface(rayon):
    return math.pi*rayon*rayon

#Procedure affichage

def affiche_Resultat(rayon,p,s):
    print("\t-------RESULTAT------------")
    print("\n\tRAYON: ",rayon,"cm")
    print("\n\tPERIMETRE:", round(p,2),"cm")
    print("\n\tSURFACE:", round(s,2),"cm")

#PROGRAMME PRINCIPAL
def main():
    r=saisir_Rayon()
    p=perimetre(r)
    s=surface(r)
    affiche_Resultat(r,p,s)

main()



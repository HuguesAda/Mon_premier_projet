#       GESTION DES ETUDIANTS
print(">>>>>>>>>>>Le programme demarre<<<<<<<<<<<")
#LISTE PRICIPALE

etudiants=list()

#FONCTION DE SAISIE

def demander_nom():

    while 1:
        nom=input("Entrer votre nom et prenom: ").strip()
        if nom!="":
            return nom
        else:
            print("Erreur:Le nom ne peut pas etre vide.")
def demander_age():
    while 1:
        try:
            age=int(input("Entrer votre age: "))
            if age>0:
                return age
            else:
                print("L'age doit etre un entier positif")
        except:
            print("Veuiller entrer un nombre valide")


def demander_note():

    while 1:
        try:
            note=float(input("entrer votre note: "))
            if 0<=note<=20:
                return note
            else:
                print("Veuillez entrer un nombre compris entre 0 et 20.")
        except:
            print("Erreur:entrer un nombre.")
def calcul_mention(note):

    if note>=18:
        return "excellente"
    elif note>=16:
        return"Tres Bien"
    elif note>=14:
        return "Bien"
    elif note>=12:
        return "Assez Bien"
    elif note>=10:
        return "Passable"
    else:
        return "Insuffisante"

#Ajout etudiant dans la liste
def ajouter_etudiant():

    nom=demander_nom()
    age=demander_age()
    note=demander_note()
    mention=calcul_mention(note)

    etudiants.append((nom, age, note, mention))
    print("Etudiant ajouter avec succes.")

#affichage du tableau
def afficher_etudiant():
    if not etudiants:
        print("Aucun etudiant enregistrer.")
        return

    print("\n==================LISTE DES ETUDIANTS===================")
    
    print(f"{'NOM':<20}| {'AGE':<10}| {'NOTE':<10}| {'MENTION':<20}")
    print("==========================================================")
    for nom, age, note, mention in etudiants:
        print(f"{nom:<20} | {age:<10} | {note:<10} | {mention:<20}")
        print("==========================================================")



#MENU PRINCIPAL:execution
def menu():

    while 1:
        print("\n-----------------MENU-------------------")
        print("1.Ajouter un etudiant.")
        print("2.Afficher les etudiants.")
        print("3.Quitter")
        choix=input("Choix: ")
        if choix=="1":
            ajouter_etudiant()
        elif choix=="2":
            afficher_etudiant()
        elif choix=="3":
            print("Programme terminer.")
            break
        else:
            print("Choix invalide,veuiller taper en suivant les numero du menu.")
            input("apuie sur ENTREE: ")
            
menu()

sad
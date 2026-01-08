import uuid
apprenant = {}
details_apprennants = []
def ajout_apprenant():
    print("Saisis les informations de l'apprenant")
    nom = input("Nom : ")
    prenom = input("Prenom : ")
    promo= input("Promo : ")
    while not promo.isnumeric():
        print("Promo doit être un chiffre ou un nombre")
        promo= input("Promo : ")
    promo = int(promo)
    identifiant = uuid.uuid4()
    apprenant ={
        'Nom'    : nom,
        'Prenom' : prenom,
        'Promo'  : promo,
        'id'     : identifiant,
    }
    details_apprennants.append(apprenant)
    
    print("****************************************")
liste_presence = []
def presence():
    if details_apprennants:
        for element in details_apprennants:
            apprenant_present ={}
            nom = element["Nom"]
            prenom = element["Prenom"]
            present = input(f"{nom} {prenom} oui ou non pour marquer la présense: ")
            while present.lower() != "oui"and present.lower() != "non":
                print("Veillez enter oui ou non")
                present = input(f"{nom} {prenom} : ")
            if present == "oui":
                apprenant_present["nom"] = nom
                apprenant_present["prenom"] = prenom
                liste_presence.append(apprenant_present)
    else :
        print("**********************************")
        print("La liste des apprennant est vide")
        print("**********************************")
def afficher_presence():
    presence = []
    if liste_presence:
        for element in liste_presence:
            stockage_present = {}
            stockage_present["nom"] = element["nom"]
            stockage_present["prenom"] = element["prenom"]
            presence.append(stockage_present)
        print("****************************************")
        print("La liste des présences : ")
        for element in presence:
            print(f"{element["nom"]} {element["prenom"]}")
    else:
        print("**********************************")
        print("Présence pas encore enregistrée")
        print("**********************************")
def taux_de_presence():
    if liste_presence and details_apprennants:
        taux_presence = (len(liste_presence) / len(details_apprennants)) * 100
        print(f"Le taux de présence est {taux_presence}")
        print("**********************************")
    else:
        print("**********************************")
        print("Présence pas encore enregistrée")
        print("**********************************")
def menu():
    print("1. Ajouter un apprenant")
    print("2. Voir les apprenants")
    print("3. Gérer les présences")
    print("4. Afficher les apprenants présents")
    print("5. Afficher le taux de présence")
    return input("Choisis un numéro : ")
while True:
    choix = menu()
    match choix :
        case "1":
            ajout_apprenant()
            print("*********************************************")
        case "2":
            if details_apprennants:
                print(details_apprennants)
            else:
                print("**********************************")
                print("La liste des apprennant est vide")
                print("**********************************")
        case "3":
            presence()
        case "4":
            afficher_presence()
        case "5":
            taux_de_presence()
        case _:
            print("Choix invalide")
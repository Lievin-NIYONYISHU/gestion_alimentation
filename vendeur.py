import mysql.connector

# Connexion à la base MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
cursor = conn.cursor()

# Fonction pour ajouter un vendeur
def ajouter_vendeur():
    print("=== Ajouter un vendeur ===")
    nom_vendeur = input("Nom du vendeur : ")
    prenom_vendeur = input("Prénom du vendeur : ")
    telephone = input("Téléphone : ")

    sql = """INSERT INTO vendeur (nom_vendeur, prenom_vendeur, telephone) 
             VALUES (%s, %s, %s)"""
    valeurs = (nom_vendeur, prenom_vendeur, telephone)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✅ Vendeur ajouté avec succès !")

# Fonction pour afficher les vendeurs
def afficher_vendeurs():
    cursor.execute("SELECT * FROM vendeur")
    for ligne in cursor.fetchall():
        print(ligne)

# Fonction pour supprimer un vendeur
def supprimer_vendeur():
    print("=== Supprimer un vendeur ===")
    id_vendeur = input("ID du vendeur à supprimer : ")

    sql = "DELETE FROM vendeur WHERE id_vendeur = %s"
    cursor.execute(sql, (id_vendeur,))
    conn.commit()
    print("🗑️ Vendeur supprimé avec succès !")

# Fonction pour modifier un vendeur
def modifier_vendeur():
    print("=== Modifier un vendeur ===")
    id_vendeur = input("ID du vendeur à modifier : ")
    nouveau_nom = input("Nouveau nom du vendeur : ")
    nouveau_prenom = input("Nouveau prénom du vendeur : ")
    nouveau_telephone = input("Nouveau téléphone : ")

    sql = """UPDATE vendeur 
             SET nom_vendeur = %s, prenom_vendeur = %s, telephone = %s 
             WHERE id_vendeur = %s"""
    valeurs = (nouveau_nom, nouveau_prenom, nouveau_telephone, id_vendeur)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✏️ Vendeur modifié avec succès !")

# Menu simple
while True:
    print("\n=== MENU VENDEURS ===")
    print("1. Ajouter un vendeur")
    print("2. Afficher les vendeurs")
    print("3. Supprimer un vendeur")
    print("4. Modifier un vendeur")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_vendeur()
    elif choix == "2":
        afficher_vendeurs()
    elif choix == "3":
        supprimer_vendeur()
    elif choix == "4":
        modifier_vendeur()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
cursor.close()
conn.close()
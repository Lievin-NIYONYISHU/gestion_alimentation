import mysql.connector

# Connexion à la base MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
cursor = conn.cursor()

# Fonction pour ajouter un fournisseur
def ajouter_fournisseur():
    print("=== Ajouter un fournisseur ===")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    telephone = input("Téléphone : ")
    adresse = input("Adresse : ")
    email = input("Email : ")

    sql = """INSERT INTO fournisseur (nom, prenom, telephone, adresse, email) 
             VALUES (%s, %s, %s, %s, %s)"""
    valeurs = (nom, prenom, telephone, adresse, email)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✅ Fournisseur ajouté avec succès !")

# Fonction pour afficher les fournisseurs
def afficher_fournisseurs():
    cursor.execute("SELECT * FROM fournisseur")
    for ligne in cursor.fetchall():
        print(ligne)

# Fonction pour supprimer un fournisseur
def supprimer_fournisseur():
    print("=== Supprimer un fournisseur ===")
    id_fournisseur = input("ID du fournisseur à supprimer : ")

    sql = "DELETE FROM fournisseur WHERE id_fournisseur = %s"
    cursor.execute(sql, (id_fournisseur,))
    conn.commit()
    print("🗑️ Fournisseur supprimé avec succès !")

# Fonction pour modifier un fournisseur
def modifier_fournisseur():
    print("=== Modifier un fournisseur ===")
    id_fournisseur = input("ID du fournisseur à modifier : ")
    nouveau_nom = input("Nouveau nom : ")
    nouveau_prenom = input("Nouveau prénom : ")
    nouveau_telephone = input("Nouveau téléphone : ")
    nouvelle_adresse = input("Nouvelle adresse : ")
    nouvel_email = input("Nouvel email : ")

    sql = """UPDATE fournisseur 
             SET nom = %s, prenom = %s, telephone = %s, adresse = %s, email = %s 
             WHERE id_fournisseur = %s"""
    valeurs = (nouveau_nom, nouveau_prenom, nouveau_telephone, nouvelle_adresse, nouvel_email, id_fournisseur)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✏️ Fournisseur modifié avec succès !")

# Menu simple
while True:
    print("\n=== MENU FOURNISSEURS ===")
    print("1. Ajouter un fournisseur")
    print("2. Afficher les fournisseurs")
    print("3. Supprimer un fournisseur")
    print("4. Modifier un fournisseur")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_fournisseur()
    elif choix == "2":
        afficher_fournisseurs()
    elif choix == "3":
        supprimer_fournisseur()
    elif choix == "4":
        modifier_fournisseur()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
cursor.close()
conn.close()
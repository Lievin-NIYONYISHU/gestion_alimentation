import mysql.connector

# Connexion à la base MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
cursor = conn.cursor()

# Fonction pour ajouter un client
def ajouter_client():
    print("=== Ajouter un client ===")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    telephone = input("Téléphone : ")
    adresse = input("Adresse : ")

    sql = """INSERT INTO client (nom, prenom, telephone, adresse) 
             VALUES (%s, %s, %s, %s)"""
    valeurs = (nom, prenom, telephone, adresse)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✅ Client ajouté avec succès !")

# Fonction pour afficher les clients
def afficher_clients():
    cursor.execute("SELECT * FROM client")
    for ligne in cursor.fetchall():
        print(ligne)

# Fonction pour supprimer un client
def supprimer_client():
    print("=== Supprimer un client ===")
    id_client = input("ID du client à supprimer : ")

    sql = "DELETE FROM client WHERE id_client = %s"
    cursor.execute(sql, (id_client,))
    conn.commit()
    print("🗑️ Client supprimé avec succès !")

# Fonction pour modifier un client
def modifier_client():
    print("=== Modifier un client ===")
    id_client = input("ID du client à modifier : ")
    nouveau_nom = input("Nouveau nom : ")
    nouveau_prenom = input("Nouveau prénom : ")
    nouveau_telephone = input("Nouveau téléphone : ")
    nouvelle_adresse = input("Nouvelle adresse : ")

    sql = """UPDATE client 
             SET nom = %s, prenom = %s, telephone = %s, adresse = %s 
             WHERE id_client = %s"""
    valeurs = (nouveau_nom, nouveau_prenom, nouveau_telephone, nouvelle_adresse, id_client)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✏️ Client modifié avec succès !")

# Menu simple
while True:
    print("\n=== MENU CLIENTS ===")
    print("1. Ajouter un client")
    print("2. Afficher les clients")
    print("3. Supprimer un client")
    print("4. Modifier un client")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_client()
    elif choix == "2":
        afficher_clients()
    elif choix == "3":
        supprimer_client()
    elif choix == "4":
        modifier_client()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
cursor.close()
conn.close()
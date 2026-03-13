import mysql.connector

# Connexion à la base MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
cursor = conn.cursor()

# Fonction pour ajouter une catégorie
def ajouter_categorie():
    print("=== Ajouter une catégorie ===")
    nom_categorie = input("Nom de la catégorie : ")
    description = input("Description : ")

    sql = """INSERT INTO categorie (nom_categorie, description) 
             VALUES (%s, %s)"""
    valeurs = (nom_categorie, description)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✅ Catégorie ajoutée avec succès !")

# Fonction pour afficher les catégories
def afficher_categories():
    cursor.execute("SELECT * FROM categorie")
    for ligne in cursor.fetchall():
        print(ligne)

# Fonction pour supprimer une catégorie
def supprimer_categorie():
    print("=== Supprimer une catégorie ===")
    id_categorie = input("ID de la catégorie à supprimer : ")

    sql = "DELETE FROM categorie WHERE id_categorie = %s"
    cursor.execute(sql, (id_categorie,))
    conn.commit()
    print("🗑️ Catégorie supprimée avec succès !")

# Fonction pour modifier une catégorie
def modifier_categorie():
    print("=== Modifier une catégorie ===")
    id_categorie = input("ID de la catégorie à modifier : ")
    nouveau_nom = input("Nouveau nom de la catégorie : ")
    nouvelle_description = input("Nouvelle description : ")

    sql = """UPDATE categorie 
             SET nom_categorie = %s, description = %s 
             WHERE id_categorie = %s"""
    valeurs = (nouveau_nom, nouvelle_description, id_categorie)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✏️ Catégorie modifiée avec succès !")

# Menu simple
while True:
    print("\n=== MENU CATEGORIES ===")
    print("1. Ajouter une catégorie")
    print("2. Afficher les catégories")
    print("3. Supprimer une catégorie")
    print("4. Modifier une catégorie")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_categorie()
    elif choix == "2":
        afficher_categories()
    elif choix == "3":
        supprimer_categorie()
    elif choix == "4":
        modifier_categorie()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
cursor.close()
conn.close()
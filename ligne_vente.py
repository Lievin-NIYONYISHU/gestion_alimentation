import mysql.connector

# Connexion à la base MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
mycursor = mydb.cursor()

# Fonction pour ajouter une ligne de vente
def ajouter_ligne_vente():
    print("=== Ajouter une ligne de vente ===")
    id_produit = input("ID produit : ")
    quantite = int(input("Quantité : "))
    prix_unitaire = float(input("Prix unitaire : "))

    sql = """INSERT INTO ligne_vente (id_produit, quantite, prix_unitaire) 
             VALUES (%s, %s, %s)"""
    valeurs = (id_produit, quantite, prix_unitaire)
    mycursor.execute(sql, valeurs)
    mydb.commit()
    print("✅ Ligne de vente ajoutée avec succès !")

# Fonction pour afficher les lignes de vente
def afficher_lignes_vente():
    mycursor.execute("SELECT * FROM ligne_vente")
    for ligne in mycursor.fetchall():
        print(ligne)

# Fonction pour supprimer une ligne de vente
def supprimer_ligne_vente():
    print("=== Supprimer une ligne de vente ===")
    id_ligne = input("ID de la ligne de vente à supprimer : ")

    sql = "DELETE FROM ligne_vente WHERE id_ligne = %s"
    mycursor.execute(sql, (id_ligne,))
    mydb.commit()
    print("🗑️ Ligne de vente supprimée avec succès !")

# Fonction pour modifier une ligne de vente
def modifier_ligne_vente():
    print("=== Modifier une ligne de vente ===")
    id_ligne = input("ID de la ligne de vente à modifier : ")
    nouveau_id_produit = input("Nouveau ID produit : ")
    nouvelle_quantite = int(input("Nouvelle quantité : "))
    nouveau_prix_unitaire = float(input("Nouveau prix unitaire : "))

    sql = """UPDATE ligne_vente 
             SET id_produit = %s, quantite = %s, prix_unitaire = %s 
             WHERE id_ligne = %s"""
    valeurs = (nouveau_id_produit, nouvelle_quantite, nouveau_prix_unitaire, id_ligne)
    mycursor.execute(sql, valeurs)
    mydb.commit()
    print("✏️ Ligne de vente modifiée avec succès !")

# Menu simple
while True:
    print("\n=== MENU LIGNES DE VENTE ===")
    print("1. Ajouter une ligne de vente")
    print("2. Afficher les lignes de vente")
    print("3. Supprimer une ligne de vente")
    print("4. Modifier une ligne de vente")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_ligne_vente()
    elif choix == "2":
        afficher_lignes_vente()
    elif choix == "3":
        supprimer_ligne_vente()
    elif choix == "4":
        modifier_ligne_vente()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
mycursor.close()
mydb.close()
import mysql.connector

# Connexion à la base MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
cursor = conn.cursor()

# Fonction pour ajouter un produit
def ajouter_produit():
    print("=== Ajouter un produit ===")
    id_produit = input("ID produit : ")
    nom_produit = input("Nom du produit : ")
    prix_achat = float(input("Prix d'achat : "))
    prix_vente = float(input("Prix de vente : "))
    quantite_stock = int(input("Quantité en stock : "))
    date_expiration = input("Date d'expiration (YYYY-MM-DD) : ")
    id_categorie = input("ID catégorie : ")
    id_fournisseur = input("ID fournisseur : ")

    sql = """INSERT INTO produit 
             (id_produit, nom_produit, prix_achat, prix_vente, quantite_stock, date_expiration, id_categorie, id_fournisseur) 
             VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"""
    valeurs = (id_produit, nom_produit, prix_achat, prix_vente, quantite_stock, date_expiration, id_categorie, id_fournisseur)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✅ Produit ajouté avec succès !")

# Fonction pour afficher les produits
def afficher_produits():
    cursor.execute("SELECT * FROM produit")
    for ligne in cursor.fetchall():
        print(ligne)

# Fonction pour supprimer un produit
def supprimer_produit():
    print("=== Supprimer un produit ===")
    id_produit = input("ID du produit à supprimer : ")

    sql = "DELETE FROM produit WHERE id_produit = %s"
    cursor.execute(sql, (id_produit,))
    conn.commit()
    print("🗑️ Produit supprimé avec succès !")

# Fonction pour modifier un produit
def modifier_produit():
    print("=== Modifier un produit ===")
    id_produit = input("ID du produit à modifier : ")
    nouveau_nom = input("Nouveau nom du produit : ")
    nouveau_prix_achat = float(input("Nouveau prix d'achat : "))
    nouveau_prix_vente = float(input("Nouveau prix de vente : "))
    nouvelle_quantite = int(input("Nouvelle quantité en stock : "))
    nouvelle_date_expiration = input("Nouvelle date d'expiration (YYYY-MM-DD) : ")
    nouveau_id_categorie = input("Nouvel ID catégorie : ")
    nouveau_id_fournisseur = input("Nouvel ID fournisseur : ")

    sql = """UPDATE produit 
             SET nom_produit = %s, prix_achat = %s, prix_vente = %s, quantite_stock = %s, 
                 date_expiration = %s, id_categorie = %s, id_fournisseur = %s 
             WHERE id_produit = %s"""
    valeurs = (nouveau_nom, nouveau_prix_achat, nouveau_prix_vente, nouvelle_quantite,
               nouvelle_date_expiration, nouveau_id_categorie, nouveau_id_fournisseur, id_produit)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✏️ Produit modifié avec succès !")

# Menu simple
while True:
    print("\n=== MENU PRODUITS ===")
    print("1. Ajouter un produit")
    print("2. Afficher les produits")
    print("3. Supprimer un produit")
    print("4. Modifier un produit")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_produit()
    elif choix == "2":
        afficher_produits()
    elif choix == "3":
        supprimer_produit()
    elif choix == "4":
        modifier_produit()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
cursor.close()
conn.close()
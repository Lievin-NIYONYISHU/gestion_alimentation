import mysql.connector

# Connexion à la base MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gestion_alimentation"
)
cursor = conn.cursor()

# Fonction pour ajouter une vente
def ajouter_vente():
    print("=== Ajouter une vente ===")
    id_produit = input("ID produit : ")
    quantite = int(input("Quantité vendue : "))
    prix_unitaire = float(input("Prix unitaire : "))

    sql = """INSERT INTO vente (id_produit, quantite, prix_unitaire) 
             VALUES (%s, %s, %s)"""
    valeurs = (id_produit, quantite, prix_unitaire)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✅ Vente enregistrée avec succès !")

# Fonction pour afficher les ventes
def afficher_ventes():
    cursor.execute("SELECT * FROM vente")
    for ligne in cursor.fetchall():
        print(ligne)

# Fonction pour supprimer une vente
def supprimer_vente():
    print("=== Supprimer une vente ===")
    id_vente = input("ID de la vente à supprimer : ")

    sql = "DELETE FROM vente WHERE id_vente = %s"
    cursor.execute(sql, (id_vente,))
    conn.commit()
    print("🗑️ Vente supprimée avec succès !")

# Fonction pour modifier une vente
def modifier_vente():
    print("=== Modifier une vente ===")
    id_vente = input("ID de la vente à modifier : ")
    nouveau_id_produit = input("Nouveau ID produit : ")
    nouvelle_quantite = int(input("Nouvelle quantité : "))
    nouveau_prix_unitaire = float(input("Nouveau prix unitaire : "))

    sql = """UPDATE vente 
             SET id_produit = %s, quantite = %s, prix_unitaire = %s 
             WHERE id_vente = %s"""
    valeurs = (nouveau_id_produit, nouvelle_quantite, nouveau_prix_unitaire, id_vente)
    cursor.execute(sql, valeurs)
    conn.commit()
    print("✏️ Vente modifiée avec succès !")

# Menu simple
while True:
    print("\n=== MENU VENTES ===")
    print("1. Ajouter une vente")
    print("2. Afficher les ventes")
    print("3. Supprimer une vente")
    print("4. Modifier une vente")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_vente()
    elif choix == "2":
        afficher_ventes()
    elif choix == "3":
        supprimer_vente()
    elif choix == "4":
        modifier_vente()
    elif choix == "5":
        break
    else:
        print("Choix invalide.")

# Fermer la connexion
cursor.close()
conn.close()
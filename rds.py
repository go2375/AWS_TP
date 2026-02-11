import pymysql

# Connexion à la base de données
connection = pymysql.connect(
    host="mysql-1cg.c1w828ag46u3.eu-north-1.rds.amazonaws.com",
    user="admin_CG",
    password="isen2025_CG",
    database="cloud"
)

cursor = connection.cursor()

# Insérer une ligne
cursor.execute("INSERT INTO presta (nom, pays) VALUES ('Rack', 'France');")
connection.commit()  # Valider l'insertion

# Sélectionner toutes les lignes
cursor.execute("SELECT * FROM presta;")
for row in cursor.fetchall():
    print(row)

# Fermer la connexion
connection.close()

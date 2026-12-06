# Carnet de devoirs

Petit site pour noter ses devoirs (Flask + MySQL avec XAMPP).

## Préparer la base de données
1. Ouvrir XAMPP Control Panel et démarrer **Apache** et **MySQL**
2. Ouvrir http://localhost/phpmyadmin
3. Cliquer sur l'onglet **Importer**, choisir le fichier `schema.sql`, puis **Importer**
   (cela crée la base `carnet_devoirs` et la table `devoirs`)

## Lancer le projet
1. Installer Python
2. Double-cliquer sur `lancer.bat` (ou : `pip install flask pymysql` puis `python app.py`)
3. Ouvrir http://127.0.0.1:5000 dans le navigateur

## Fonctionnalités
- Ajouter un devoir (matière, titre, date limite)
- Marquer un devoir comme fait
- Supprimer un devoir

## Fichiers
- `app.py` : le code Flask et la connexion à MySQL
- `schema.sql` : création de la base et de la table
- `templates/index.html` : la page web
- `static/style.css` : le style

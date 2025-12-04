&nbsp;🚀 Pipeline ETL E-commerce avec Azure Data Factory



Projet de pipeline ETL (Extract, Transform, Load) pour analyser des données e-commerce, développé en Python avec migration future vers Azure Data Factory.



&nbsp;📋 Description



Ce projet simule un pipeline de données end-to-end pour une plateforme e-commerce, incluant :

\- Extraction de données transactionnelles

\- Transformations métier (nettoyage, calculs, segmentation clients)

\- Chargement dans des tables d'analyse optimisées



&nbsp;🎯 Objectifs



\- Démontrer la maîtrise des pipelines ETL

\- Préparer une migration vers Azure Data Factory

\- Créer des analyses business exploitables



&nbsp;🛠️ Technologies utilisées



\- \*\*Python 3.x\*\*

\- \*\*Pandas\*\* : Manipulation et analyse de données

\- \*\*Faker\*\* : Génération de données de test

\- \*\*SQLAlchemy\*\* : Connexion bases de données (future)



&nbsp;📊 Données générées



\- \*\*5000 transactions\*\* sur 6 mois

\- \*\*8 produits\*\* répartis en 6 catégories

\- \*\*500 clients uniques\*\* dans 4 pays

\- \*\*~5M€ de chiffre d'affaires total\*\*



&nbsp;📁 Structure du projet



etl-ecommerce-pipeline/

│

├── data/

│ ├── raw/  Données brutes

│ │ └── ecommerce\_transactions.csv

│ └── processed/  Données transformées

│ ├── transactions\_cleaned.csv

│ ├── sales\_by\_product.csv

│ ├── sales\_by\_month.csv

│ ├── top\_customers.csv

│ ├── sales\_by\_country.csv

│ └── category\_performance.csv

│

├── logs/  Logs d'exécution

│

├── generate\_data.py  Génération données

├── etl\_pipeline.py  Pipeline ETL principal

├── analyze\_results.py  Analyse des résultats

├── requirements.txt  Dépendances

└── README.md  Documentation





&nbsp;🚀 Installation



1\. \*\*Cloner le repository\*\*

git clone https://github.com/MarzoukOsama/etl-ecommerce-pipeline.git

cd etl-ecommerce-pipeline


2\. \*\*Créer un environnement virtuel\*\*

python -m venv venv

venv\\Scripts\\activate  Windows

source venv/bin/activate  Linux/Mac



3\. \*\*Installer les dépendances\*\*

pip install -r requirements.txt


&nbsp;▶️ Utilisation



&nbsp;1. Générer les données

python generate\_data.py



&nbsp;2. Exécuter le pipeline ETL

python etl\_pipeline.py



&nbsp;3. Analyser les résultats

python analyze\_results.py





&nbsp;📈 Résultats clés



\- \*\*Top produit\*\* : Laptop Dell XPS (1,43M€)

\- \*\*Catégorie leader\*\* : Ordinateurs (panier moyen 2314€)

\- \*\*Segment VIP\*\* : 20 clients > 5000€ de CA

\- \*\*Marché principal\*\* : France (26% du CA)



&nbsp;🔄 Pipeline ETL



&nbsp;Extract

\- Lecture fichier CSV brut

\- Conversion types de données

\- Validation structure



&nbsp;Transform

\- Calcul montant total (quantité × prix unitaire)

\- Suppression doublons et valeurs nulles

\- Enrichissement colonnes temporelles (année, mois, trimestre)

\- Segmentation clients (VIP, Premium, Standard)



&nbsp;Load

\- Sauvegarde dataset nettoyé

\- Création 5 tables analytiques agrégées

\- Export format CSV pour visualisation



&nbsp;🎯 Prochaines étapes



\- \[ ] Migration vers Azure Data Factory

\- \[ ] Intégration base de données PostgreSQL/Azure SQL

\- \[ ] Automatisation avec schedulers

\- \[ ] Dashboard Power BI pour visualisation

\- \[ ] API REST pour accès aux données



&nbsp;👨‍💻 Auteur



\*\*Oussama Marzouk\*\*  

Data Analyst | Python Developer  

\[GitHub](https://github.com/MarzoukOsama)



&nbsp;📝 Licence



Ce projet est développé à des fins de portfolio et d'apprentissage.








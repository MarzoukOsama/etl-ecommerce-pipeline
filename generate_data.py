import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta
import os

fake = Faker('fr_FR')
random.seed(42)

# Génération de 5000 transactions sur 6 mois
print("🔄 Génération des données e-commerce...")
transactions = []

products = [
    {'name': 'Laptop Dell XPS', 'category': 'Ordinateurs', 'price_range': (800, 1500)},
    {'name': 'iPhone 15', 'category': 'Smartphones', 'price_range': (700, 1200)},
    {'name': 'Samsung Galaxy Tab', 'category': 'Tablettes', 'price_range': (300, 600)},
    {'name': 'AirPods Pro', 'category': 'Audio', 'price_range': (200, 300)},
    {'name': 'Clavier Mécanique', 'category': 'Accessoires', 'price_range': (80, 200)},
    {'name': 'Souris Gaming', 'category': 'Accessoires', 'price_range': (40, 150)},
    {'name': 'Écran 27 pouces', 'category': 'Moniteurs', 'price_range': (250, 800)},
    {'name': 'Casque Sony WH-1000XM5', 'category': 'Audio', 'price_range': (300, 400)}
]

for i in range(5000):
    product = random.choice(products)
    quantity = random.randint(1, 3)
    unit_price = round(random.uniform(product['price_range'][0], product['price_range'][1]), 2)
    
    transactions.append({
        'transaction_id': f'TXN{i+1:05d}',
        'customer_id': f'CUST{random.randint(1, 500):04d}',
        'product_name': product['name'],
        'category': product['category'],
        'quantity': quantity,
        'unit_price': unit_price,
        'order_date': fake.date_between(start_date='-6M', end_date='today'),
        'country': random.choice(['France', 'Belgique', 'Suisse', 'Canada'])
    })

# Création du DataFrame
df = pd.DataFrame(transactions)

# Sauvegarde
os.makedirs('data/raw', exist_ok=True)
output_path = 'data/raw/ecommerce_transactions.csv'
df.to_csv(output_path, index=False)

print(f"✅ {len(df)} transactions générées")
print(f"📁 Fichier sauvegardé : {output_path}")
print(f"\n📊 Aperçu des données :")
print(df.head())
print(f"\n💰 Statistiques :")
print(f"  - Montant moyen : {(df['quantity'] * df['unit_price']).mean():.2f}€")
print(f"  - Total ventes : {(df['quantity'] * df['unit_price']).sum():.2f}€")

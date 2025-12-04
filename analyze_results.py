import pandas as pd

print("\n" + "="*70)
print("📊 ANALYSE DES RÉSULTATS DU PIPELINE ETL")
print("="*70 + "\n")

# 1. Top produits
print("🏆 TOP 5 PRODUITS PAR CHIFFRE D'AFFAIRES")
print("-" * 70)
products = pd.read_csv('data/processed/sales_by_product.csv')
print(products.head())
print()

# 2. Performance par catégorie
print("📦 PERFORMANCE PAR CATÉGORIE")
print("-" * 70)
categories = pd.read_csv('data/processed/category_performance.csv')
print(categories)
print()

# 3. Top clients
print("💎 TOP 5 CLIENTS VIP")
print("-" * 70)
customers = pd.read_csv('data/processed/top_customers.csv')
print(customers.head())
print()

# 4. Ventes par pays
print("🌍 VENTES PAR PAYS")
print("-" * 70)
countries = pd.read_csv('data/processed/sales_by_country.csv')
print(countries)
print()

# 5. Tendance mensuelle
print("📈 ÉVOLUTION MENSUELLE DES VENTES")
print("-" * 70)
monthly = pd.read_csv('data/processed/sales_by_month.csv')
print(monthly)
print()

print("="*70)
print("✅ Analyse terminée !")
print("="*70 + "\n")

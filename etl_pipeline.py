import pandas as pd
import os
from datetime import datetime

class EcommercePipeline:
    
    def __init__(self):
        self.raw_path = 'data/raw/ecommerce_transactions.csv'
        self.processed_path = 'data/processed/'
        
    def extract(self):
        """📥 Extraction des données brutes"""
        print("📥 Extraction des données...")
        df = pd.read_csv(self.raw_path)
        df['order_date'] = pd.to_datetime(df['order_date'])
        print(f"   ✅ {len(df)} lignes extraites")
        return df
    
    def transform(self, df):
        """🔄 Transformations et calculs métier"""
        print("\n🔄 Transformation des données...")
        
        # Calcul du montant total par transaction
        df['total_amount'] = df['quantity'] * df['unit_price']
        print(f"   ✅ Colonne 'total_amount' calculée")
        
        # Nettoyage : suppression doublons
        initial_count = len(df)
        df = df.drop_duplicates(subset=['transaction_id'])
        duplicates_removed = initial_count - len(df)
        print(f"   ✅ {duplicates_removed} doublons supprimés")
        
        # Suppression valeurs nulles
        df = df.dropna()
        
        # Ajout de colonnes temporelles pour analyses
        df['year'] = df['order_date'].dt.year
        df['month'] = df['order_date'].dt.month
        df['month_name'] = df['order_date'].dt.strftime('%B')
        df['quarter'] = df['order_date'].dt.quarter
        df['day_of_week'] = df['order_date'].dt.day_name()
        print(f"   ✅ Colonnes temporelles ajoutées")
        
        # Validation : montants positifs uniquement
        df = df[df['total_amount'] > 0]
        
        # Catégorisation des clients (segmentation)
        customer_spending = df.groupby('customer_id')['total_amount'].sum()
        df['customer_segment'] = df['customer_id'].map(
            lambda x: 'VIP' if customer_spending[x] > 5000 
                     else 'Premium' if customer_spending[x] > 2000 
                     else 'Standard'
        )
        print(f"   ✅ Segmentation clients effectuée")
        
        print(f"   ✅ {len(df)} lignes après nettoyage et transformation\n")
        return df
    
    def load(self, df):
        """💾 Chargement des données transformées"""
        print("💾 Chargement des données...")
        
        # Sauvegarde du dataset complet transformé
        output_file = f"{self.processed_path}transactions_cleaned.csv"
        df.to_csv(output_file, index=False)
        print(f"   ✅ Dataset principal sauvegardé : {output_file}")
        
        # Création de tables agrégées pour analyses
        self._create_aggregates(df)
        
        print(f"\n✅ Toutes les données sont chargées dans {self.processed_path}\n")
    
    def _create_aggregates(self, df):
        """📊 Création de tables d'analyse agrégées"""
        
        # 1. Ventes par produit
        product_sales = df.groupby(['product_name', 'category']).agg({
            'total_amount': 'sum',
            'quantity': 'sum',
            'transaction_id': 'count'
        }).rename(columns={'transaction_id': 'nb_orders'}).round(2)
        product_sales = product_sales.sort_values('total_amount', ascending=False)
        product_sales.to_csv(f"{self.processed_path}sales_by_product.csv")
        print(f"   ✅ Table 'sales_by_product.csv' créée ({len(product_sales)} produits)")
        
        # 2. Ventes mensuelles
        monthly_sales = df.groupby(['year', 'month', 'month_name']).agg({
            'total_amount': 'sum',
            'transaction_id': 'count',
            'customer_id': lambda x: x.nunique()
        }).rename(columns={
            'transaction_id': 'nb_orders',
            'customer_id': 'unique_customers'
        }).round(2)
        monthly_sales.to_csv(f"{self.processed_path}sales_by_month.csv")
        print(f"   ✅ Table 'sales_by_month.csv' créée")
        
        # 3. Top 20 clients
        top_customers = df.groupby('customer_id').agg({
            'total_amount': 'sum',
            'transaction_id': 'count',
            'customer_segment': 'first'
        }).rename(columns={'transaction_id': 'nb_orders'}).round(2)
        top_customers = top_customers.sort_values('total_amount', ascending=False).head(20)
        top_customers.to_csv(f"{self.processed_path}top_customers.csv")
        print(f"   ✅ Table 'top_customers.csv' créée (top 20)")
        
        # 4. Ventes par pays
        country_sales = df.groupby('country').agg({
            'total_amount': 'sum',
            'transaction_id': 'count',
            'customer_id': lambda x: x.nunique()
        }).rename(columns={
            'transaction_id': 'nb_orders',
            'customer_id': 'unique_customers'
        }).round(2).sort_values('total_amount', ascending=False)
        country_sales.to_csv(f"{self.processed_path}sales_by_country.csv")
        print(f"   ✅ Table 'sales_by_country.csv' créée")
        
        # 5. Performance par catégorie
        category_performance = df.groupby('category').agg({
            'total_amount': ['sum', 'mean'],
            'quantity': 'sum',
            'transaction_id': 'count'
        }).round(2)
        category_performance.columns = ['total_sales', 'avg_order_value', 'total_quantity', 'nb_orders']
        category_performance.to_csv(f"{self.processed_path}category_performance.csv")
        print(f"   ✅ Table 'category_performance.csv' créée")
    
    def run(self):
        """🚀 Exécution complète du pipeline ETL"""
        print("\n" + "="*70)
        print("🚀 DÉMARRAGE DU PIPELINE ETL E-COMMERCE")
        print("="*70 + "\n")
        start_time = datetime.now()
        
        try:
            # ETL Process
            df = self.extract()
            df = self.transform(df)
            self.load(df)
            
            # Résumé final
            duration = (datetime.now() - start_time).total_seconds()
            print("="*70)
            print(f"✨ PIPELINE TERMINÉ AVEC SUCCÈS EN {duration:.2f}s")
            print("="*70)
            print(f"\n📁 Fichiers générés dans '{self.processed_path}':")
            for file in os.listdir(self.processed_path):
                print(f"   - {file}")
            print()
            
        except Exception as e:
            print(f"\n❌ ERREUR : {e}")
            raise

if __name__ == "__main__":
    # Création structure dossiers si nécessaire
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    
    # Exécution du pipeline
    pipeline = EcommercePipeline()
    pipeline.run()

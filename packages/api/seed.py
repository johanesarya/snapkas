from app import create_app
from models import db, Category, PaymentMethod

app = create_app()

def seed_database():
    with app.app_context():
        # Add Default Categories
        categories = [
            {"name": "Makanan", "type": "expense", "icon_name": "restaurant", "theme_color": "primary"},
            {"name": "Transportasi", "type": "expense", "icon_name": "local_gas_station", "theme_color": "tertiary"},
            {"name": "Hiburan", "type": "expense", "icon_name": "movie", "theme_color": "secondary"},
            {"name": "Kebutuhan", "type": "expense", "icon_name": "shopping_cart", "theme_color": "primary-container"},
            {"name": "Tagihan", "type": "expense", "icon_name": "receipt_long", "theme_color": "error"},
            {"name": "Kesehatan", "type": "expense", "icon_name": "medical_services", "theme_color": "tertiary-container"},
            {"name": "Pendapatan", "type": "income", "icon_name": "payments", "theme_color": "primary"},
            {"name": "Bonus", "type": "income", "icon_name": "stars", "theme_color": "secondary"},
        ]

        # Add Default Payment Methods
        methods = [
            {"name": "Tunai", "type": "cash"},
            {"name": "BCA", "type": "bank"},
            {"name": "Mandiri", "type": "bank"},
            {"name": "GoPay", "type": "e-wallet"},
            {"name": "OVO", "type": "e-wallet"},
            {"name": "Kartu Kredit", "type": "credit"},
        ]

        print("Seeding Categories...")
        for cat_data in categories:
            existing = Category.query.filter_by(name=cat_data['name']).first()
            if not existing:
                category = Category(**cat_data)
                db.session.add(category)

        print("Seeding Payment Methods...")
        for method_data in methods:
            existing = PaymentMethod.query.filter_by(name=method_data['name']).first()
            if not existing:
                method = PaymentMethod(**method_data)
                db.session.add(method)

        db.session.commit()
        print("Database seeded successfully!")

if __name__ == "__main__":
    seed_database()

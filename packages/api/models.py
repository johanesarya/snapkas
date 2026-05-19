from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    telegram_id = db.Column(db.String(100), unique=True, index=True)
    username = db.Column(db.String(100))
    email = db.Column(db.String(120), unique=True, index=True)
    password_hash = db.Column(db.String(256))
    
    payment_methods = db.relationship('PaymentMethod', backref='user', lazy=True)
    transactions = db.relationship('Transaction', backref='user', lazy=True)

class PaymentMethod(db.Model):
    __tablename__ = 'payment_methods'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) # Nullable for default ones
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50), nullable=False) # e.g., bank, e-wallet, cash
    
class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50), nullable=False) # income or expense
    icon_name = db.Column(db.String(50))
    theme_color = db.Column(db.String(50))
    
class Transaction(db.Model):
    __tablename__ = 'transactions'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    method_id = db.Column(db.Integer, db.ForeignKey('payment_methods.id'), nullable=True)
    title = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    type = db.Column(db.String(50), nullable=False) # income or expense
    date = db.Column(db.DateTime, default=datetime.utcnow)
    receipt_image_url = db.Column(db.String(500))
    source = db.Column(db.String(50)) # e.g., telegram_text, telegram_ocr, web_dashboard
    notes = db.Column(db.Text)

    category = db.relationship('Category')
    method = db.relationship('PaymentMethod')

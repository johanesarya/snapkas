from flask import Blueprint, jsonify, request
from models import db, Transaction, Category, PaymentMethod
from datetime import datetime
from sqlalchemy import func

api_bp = Blueprint('api', __name__)

@api_bp.route('/transactions', methods=['GET'])
def get_transactions():
    transactions = Transaction.query.order_by(Transaction.date.desc()).all()
    
    result = []
    for tx in transactions:
        result.append({
            "id": tx.id,
            "title": tx.title,
            "amount": float(tx.amount),
            "type": tx.type,
            "date": tx.date.strftime("%Y-%m-%d %H:%M:%S"),
            "category": tx.category.name if tx.category else "Uncategorized",
            "icon_name": tx.category.icon_name if tx.category else "help",
            "theme_color": tx.category.theme_color if tx.category else "primary",
            "method": tx.method.name if tx.method else "Unknown",
            "receipt_image_url": tx.receipt_image_url,
            "source": tx.source
        })
    return jsonify(result)

@api_bp.route('/transactions', methods=['POST'])
def add_transaction():
    data = request.json
    
    new_tx = Transaction(
        title=data.get('title'),
        amount=data.get('amount'),
        type=data.get('type', 'expense'),
        category_id=data.get('category_id'),
        method_id=data.get('method_id'),
        source='web_dashboard',
        date=datetime.utcnow()
    )
    
    db.session.add(new_tx)
    db.session.commit()
    return jsonify({"message": "Transaction added successfully", "id": new_tx.id}), 201

@api_bp.route('/dashboard/summary', methods=['GET'])
def get_dashboard_summary():
    # Calculate Total Income
    total_income = db.session.query(func.sum(Transaction.amount)).filter(Transaction.type == 'income').scalar() or 0
    # Calculate Total Expense
    total_expense = db.session.query(func.sum(Transaction.amount)).filter(Transaction.type == 'expense').scalar() or 0
    
    total_balance = total_income - total_expense
    
    return jsonify({
        "total_balance": float(total_balance),
        "total_income": float(total_income),
        "total_expense": float(total_expense)
    })

@api_bp.route('/dashboard/expenses-by-category', methods=['GET'])
def get_expenses_by_category():
    expenses = db.session.query(
        Category.name, 
        Category.theme_color,
        func.sum(Transaction.amount).label('total')
    ).join(Transaction, Transaction.category_id == Category.id)\
     .filter(Transaction.type == 'expense')\
     .group_by(Category.name, Category.theme_color).all()
     
    result = [{"category": row.name, "theme_color": row.theme_color, "total": float(row.total)} for row in expenses]
    return jsonify(result)

@api_bp.route('/telegram/webhook', methods=['POST'])
def telegram_webhook():
    from services.telegram_service import handle_telegram_update
    update_data = request.json
    try:
        handle_telegram_update(update_data)
    except Exception as e:
        print(f"Error handling telegram update: {e}")
    return "OK", 200

@api_bp.route('/cron/cleanup-receipts', methods=['GET', 'POST'])
def cron_cleanup_receipts():
    from services.storage_service import delete_receipt_image
    from datetime import timedelta
    
    # Calculate date 30 days ago
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    
    # Find transactions older than 30 days with a receipt image
    old_txs = Transaction.query.filter(
        Transaction.date < thirty_days_ago,
        Transaction.receipt_image_url != None
    ).all()
    
    deleted_count = 0
    for tx in old_txs:
        # Delete from Supabase Storage
        success = delete_receipt_image(tx.receipt_image_url)
        if success:
            # Nullify the URL in the database
            tx.receipt_image_url = None
            deleted_count += 1
            
    db.session.commit()
    return jsonify({"message": f"Cleanup complete. Deleted {deleted_count} images."}), 200

import requests
from config import Config
from models import db, Transaction, Category, PaymentMethod, User
from services.ai_service import parse_transaction_text, parse_receipt_image
from services.storage_service import upload_receipt_image
from datetime import datetime

TELEGRAM_API_URL = f"https://api.telegram.org/bot{Config.TELEGRAM_BOT_TOKEN}"

def send_message(chat_id, text, reply_markup=None):
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown"
    }
    if reply_markup:
        payload["reply_markup"] = reply_markup
    requests.post(f"{TELEGRAM_API_URL}/sendMessage", json=payload)

def handle_telegram_update(update_data):
    if "message" not in update_data:
        return
        
    message = update_data["message"]
    chat_id = message["chat"]["id"]
    
    # Ensure user exists
    user = User.query.filter_by(telegram_id=str(chat_id)).first()
    if not user:
        user = User(telegram_id=str(chat_id), username=message["chat"].get("username", "User"))
        db.session.add(user)
        db.session.commit()

    # Handle /report command
    if "text" in message and message["text"] == "/report":
        handle_report(chat_id, user.id)
        return

    # Handle Photo (Receipt)
    if "photo" in message:
        handle_photo_message(chat_id, message["photo"], user.id)
        return

    # Handle Text Input (Natural Language)
    if "text" in message:
        handle_text_message(chat_id, message["text"], user.id)
        return

def handle_text_message(chat_id, text, user_id):
    categories = [{"id": c.id, "name": c.name, "type": c.type} for c in Category.query.all()]
    methods = [{"id": m.id, "name": m.name, "type": m.type} for m in PaymentMethod.query.all()]
    
    parsed_data = parse_transaction_text(text, categories, methods)
    
    if not parsed_data:
        send_message(chat_id, "❌ Gagal memproses teks. Coba gunakan format yang lebih jelas.")
        return
        
    save_and_notify(chat_id, user_id, parsed_data, source="telegram_text")

def handle_photo_message(chat_id, photo_array, user_id):
    send_message(chat_id, "⏳ Memproses struk belanja Anda...")
    
    # Get the highest resolution photo
    file_id = photo_array[-1]["file_id"]
    
    # Get File path from Telegram
    file_info_resp = requests.get(f"{TELEGRAM_API_URL}/getFile?file_id={file_id}").json()
    if not file_info_resp["ok"]:
        send_message(chat_id, "❌ Gagal mengunduh gambar dari Telegram.")
        return
        
    file_path = file_info_resp["result"]["file_path"]
    file_url = f"https://api.telegram.org/file/bot{Config.TELEGRAM_BOT_TOKEN}/{file_path}"
    
    # Download image bytes
    img_resp = requests.get(file_url)
    image_bytes = img_resp.content
    file_ext = "." + file_path.split('.')[-1]
    
    # 1. Upload to Supabase
    public_url = upload_receipt_image(image_bytes, file_ext)
    
    if not public_url:
        send_message(chat_id, "❌ Gagal mengupload struk ke storage.")
        return
        
    # 2. Analyze with Gemini Vision
    categories = [{"id": c.id, "name": c.name, "type": c.type} for c in Category.query.all()]
    methods = [{"id": m.id, "name": m.name, "type": m.type} for m in PaymentMethod.query.all()]
    
    # Determine mime type
    mime_type = "image/jpeg"
    if file_ext.lower() == ".png":
        mime_type = "image/png"
        
    parsed_data = parse_receipt_image(image_bytes, mime_type, categories, methods)
    
    if not parsed_data:
        send_message(chat_id, "❌ AI gagal mengekstrak data dari struk ini.")
        return
        
    save_and_notify(chat_id, user_id, parsed_data, source="telegram_ocr", receipt_url=public_url)

def save_and_notify(chat_id, user_id, parsed_data, source, receipt_url=None):
    new_tx = Transaction(
        user_id=user_id,
        title=parsed_data.get("title", "Unknown"),
        amount=parsed_data.get("amount", 0),
        type=parsed_data.get("type", "expense"),
        category_id=parsed_data.get("category_id"),
        method_id=parsed_data.get("method_id"),
        source=source,
        receipt_image_url=receipt_url,
        date=datetime.utcnow()
    )
    db.session.add(new_tx)
    db.session.commit()
    
    cat = Category.query.get(new_tx.category_id)
    cat_name = cat.name if cat else "Lainnya"
    
    amount_str = f"Rp {new_tx.amount:,.0f}".replace(",", ".")
    
    msg = f"✅ *Transaksi Berhasil Dicatat!*\n\n"
    msg += f"📝 *Item:* {new_tx.title}\n"
    msg += f"💰 *Nominal:* {amount_str}\n"
    msg += f"📂 *Kategori:* {cat_name}\n"
    msg += f"📈 *Tipe:* {'Pengeluaran' if new_tx.type == 'expense' else 'Pendapatan'}"
    
    send_message(chat_id, msg)

def handle_report(chat_id, user_id):
    # Fetch today's summary for the user
    today = datetime.utcnow().date()
    
    transactions = Transaction.query.filter(
        Transaction.user_id == user_id,
        db.func.date(Transaction.date) == today
    ).all()
    
    total_expense = sum([t.amount for t in transactions if t.type == 'expense'])
    total_income = sum([t.amount for t in transactions if t.type == 'income'])
    
    exp_str = f"Rp {total_expense:,.0f}".replace(",", ".")
    inc_str = f"Rp {total_income:,.0f}".replace(",", ".")
    
    msg = f"📊 *Ringkasan Hari Ini*\n\n"
    msg += f"📉 Pengeluaran: {exp_str}\n"
    msg += f"📈 Pemasukan: {inc_str}\n\n"
    msg += f"Total Transaksi: {len(transactions)}"
    
    send_message(chat_id, msg)

import os
import json
import google.generativeai as genai
from config import Config

# Configure Gemini API
genai.configure(api_key=Config.GEMINI_API_KEY)

# Use the latest pro model
model = genai.GenerativeModel('gemini-1.5-pro-latest')

def parse_transaction_text(text: str, categories: list, payment_methods: list) -> dict:
    """
    Takes natural language text and extracts transaction data as JSON.
    categories: list of dicts [{"id": 1, "name": "Makanan", "type": "expense"}, ...]
    payment_methods: list of dicts [{"id": 1, "name": "BCA", "type": "bank"}, ...]
    """
    
    prompt = f"""
    You are a smart financial assistant. Extract transaction details from the following user input.
    User Input: "{text}"
    
    Available Categories:
    {json.dumps(categories, indent=2)}
    
    Available Payment Methods:
    {json.dumps(payment_methods, indent=2)}
    
    Rules:
    1. Determine the 'title' of the transaction.
    2. Extract the 'amount' as an integer.
    3. Determine if it's an 'expense' or 'income'.
    4. Match the transaction to the most appropriate category_id from the Available Categories. If none match, return null for category_id.
    5. Match the transaction to the most appropriate method_id from the Available Payment Methods. If not specified, return the id for 'Tunai' or null.
    
    Return EXACTLY this JSON structure, nothing else:
    {{
        "title": "string",
        "amount": number,
        "type": "expense" | "income",
        "category_id": number | null,
        "method_id": number | null
    }}
    """
    
    try:
        response = model.generate_content(prompt)
        # Strip markdown json block if present
        result_text = response.text.strip()
        if result_text.startswith("```json"):
            result_text = result_text[7:-3]
            
        parsed_data = json.loads(result_text)
        return parsed_data
    except Exception as e:
        print(f"Error parsing text with Gemini: {e}")
        return None

def parse_receipt_image(image_bytes: bytes, mime_type: str, categories: list, payment_methods: list) -> dict:
    """
    Analyzes an uploaded receipt image and extracts transaction data.
    """
    prompt = f"""
    You are a smart financial assistant analyzing a receipt.
    Extract the transaction details from this image.
    
    Available Categories:
    {json.dumps(categories, indent=2)}
    
    Available Payment Methods:
    {json.dumps(payment_methods, indent=2)}
    
    Rules:
    1. Extract the merchant name or main item for the 'title'.
    2. Extract the TOTAL amount as an integer (do not include decimals or currency symbols).
    3. Type is always 'expense'.
    4. Match to the most appropriate category_id.
    5. Guess the method_id if possible (e.g., if it says VISA, use credit card id), otherwise null.
    
    Return EXACTLY this JSON structure, nothing else:
    {{
        "title": "string",
        "amount": number,
        "type": "expense",
        "category_id": number | null,
        "method_id": number | null
    }}
    """
    
    try:
        image_part = {
            "mime_type": mime_type,
            "data": image_bytes
        }
        response = model.generate_content([prompt, image_part])
        
        result_text = response.text.strip()
        if result_text.startswith("```json"):
            result_text = result_text[7:-3]
            
        parsed_data = json.loads(result_text)
        return parsed_data
    except Exception as e:
        print(f"Error parsing image with Gemini: {e}")
        return None

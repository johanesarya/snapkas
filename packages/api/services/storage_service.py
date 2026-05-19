import os
import uuid
from supabase import create_client, Client
from config import Config

# Initialize Supabase Client
supabase: Client = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)

BUCKET_NAME = "receipts"

def upload_receipt_image(file_bytes: bytes, file_ext: str) -> str:
    """
    Uploads a receipt image to Supabase Storage and returns the public URL.
    file_ext: e.g., '.jpg', '.png'
    """
    try:
        # Generate a unique filename
        filename = f"{uuid.uuid4()}{file_ext}"
        
        # Upload to Supabase Storage
        response = supabase.storage.from_(BUCKET_NAME).upload(
            file=file_bytes,
            path=filename,
            file_options={"content-type": f"image/{file_ext.strip('.')}"}
        )
        
        # Get public URL
        public_url = supabase.storage.from_(BUCKET_NAME).get_public_url(filename)
        return public_url
    except Exception as e:
        print(f"Error uploading image to Supabase: {e}")
        return None

def delete_receipt_image(image_url: str) -> bool:
    """
    Extracts the filename from the URL and deletes it from Supabase Storage.
    """
    try:
        # Extract filename from URL
        filename = image_url.split('/')[-1]
        
        response = supabase.storage.from_(BUCKET_NAME).remove([filename])
        return True
    except Exception as e:
        print(f"Error deleting image from Supabase: {e}")
        return False

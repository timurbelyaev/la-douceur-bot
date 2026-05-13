from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
PAYMENT_TOKEN: str = os.getenv("PAYMENT_TOKEN", "")
ADMIN_ID: int = int(os.getenv("ADMIN_ID", "0"))

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не задан в .env")
if not ADMIN_ID:
    raise ValueError("ADMIN_ID не задан в .env")

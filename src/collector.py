
import os
from dotenv import load_dotenv

load_dotenv()

def get_required_env(name):
    value = os.getenv('DB_Client_Id')
    if not value:
        raise RuntimeError(f"{name} fehlt in der .env oder ist leer")
    
    return value

client_id = get_required_env("DB_Client_Id")
client_secret = get_required_env("DB_Client_Secret")
print(client_id)



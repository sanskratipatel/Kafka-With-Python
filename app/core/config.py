import os 
from pathlib import Path 
from dotenv import load_dotenv 

BASE_DIR = Path(__file__).resolve().parents[2] 
ENV_FILE =BASE_DIR / ".env"  

load_dotenv(dotenv_path=ENV_FILE) 

class Settings: 
    APP_NAME = os.getenv("APP_NAME","Product Order API") 
    APP_ENV = os.getenv("APP_ENV", "development") 
    DB_HOST = os.getenv("DB_HOST", "localhost") 
    DB_PORT = os.getenv("DB_PORT" ,"5432")  
    DB_NAME = os.getenv("DB_NAME","product_order_db") 
    DB_USER = os.getenv("DB_USER","postgres") 
    DB_PASSWORD = os.getenv("DB_PASSWORD","password")  

    DB_MIN_CONNECTIONS = int(os.getenv("DB_MIN_CONNECTIONS","1")) 
    DB_MAX_CONNECTIONS = int(os.getenv("DB_MAX_CONNECTIONS","10")) 

    KAFKA_BOOTSTRAP_SERVERS = os.getenv(
        "KAFKA_BOOTSTRAP_SERVERS",
        "localhost:9092"
    )

    # Kafka topics
    KAFKA_ORDER_TOPIC = os.getenv(
        "KAFKA_ORDER_TOPIC",
        "product-orders"
    )



settings = Settings() 


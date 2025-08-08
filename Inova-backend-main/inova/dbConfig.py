from dotenv import load_dotenv, find_dotenv
import os
from pathlib import Path

# carregando o arquivo .env
#BASE_DIR = Path(__file__).resolve().parent
#load_dotenv(os.path.join(BASE_DIR, '.env'))
load_dotenv(find_dotenv())

# config banco de dados
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST', 'inova-db'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}
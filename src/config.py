import os

# Rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, 'data', 'database.sqlite3')
CUSTOM_CORPUS_PATH = os.path.join(BASE_DIR, 'data', 'custom_corpus.yml')

# Configuración del bot
BOT_CONFIG = {
    'name': 'CronosBot',
    'storage_adapter': 'chatterbot.storage.SQLStorageAdapter',
    'database_uri': f'sqlite:///{DATABASE_PATH}',
    'logic_adapters': [
        'chatterbot.logic.BestMatch',
        'src.adapters.cronos_ia.CronologiaIAAdapter'  # ← ACTIVADO
    ]
}
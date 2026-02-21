from chatterbot import ChatBot
from src.config import BOT_CONFIG

def create_bot():
    """
    Crea y retorna una instancia del chatbot
    """
    bot = ChatBot(**BOT_CONFIG)
    return bot

# Crear instancia global
chatbot = create_bot()
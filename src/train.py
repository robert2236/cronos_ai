from chatterbot.trainers import ChatterBotCorpusTrainer
from src.bot import chatbot
from src.config import CUSTOM_CORPUS_PATH
import os

def train_bot():
    """
    Entrena el chatbot con corpus en inglés y español
    """
    trainer = ChatterBotCorpusTrainer(chatbot)
    
    print("🔄 Entrenando con corpus en inglés...")
    trainer.train("chatterbot.corpus.english")
    
    print("🔄 Entrenando con corpus en español...")
    trainer.train("chatterbot.corpus.spanish")
    
    # Entrenar con corpus personalizado si existe
    if os.path.exists(CUSTOM_CORPUS_PATH):
        print("🔄 Entrenando con corpus personalizado...")
        trainer.train(CUSTOM_CORPUS_PATH)
    
    print("✅ Entrenamiento completado!")

if __name__ == "__main__":
    train_bot()
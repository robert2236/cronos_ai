# train_completo.py
import os
import sys
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

print("="*50)
print("🚀 ENTRENAMIENTO COMPLETO DE CRONOS BOT")
print("="*50)

# Crear un bot temporal para entrenamiento
print("\n1. Creando bot temporal...")
chatbot = ChatBot(
    'CronosBotTemp',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///data/database.sqlite3'
)

# Crear trainer
print("2. Inicializando trainer...")
trainer = ChatterBotCorpusTrainer(chatbot)

# Ruta a los corpus
corpus_base = r'C:\Users\Roberto\anaconda3\envs\cronos_ia\lib\site-packages\chatterbot_corpus\data'

print(f"\n📁 Usando corpus de: {corpus_base}")

# 3. Entrenar con inglés (archivos específicos)
print("\n" + "="*50)
print("🇬🇧 ENTRENANDO CON INGLÉS")
print("="*50)

english_files = [
    'english/greetings.yml',
    'english/conversations.yml',
    'english/trivia.yml',
    'english/history.yml',
    'english/science.yml',
    'english/computers.yml',
    'english/emotion.yml',
    'english/food.yml',
    'english/health.yml',
    'english/linguistics.yml',
    'english/literature.yml',
    'english/money.yml',
    'english/politics.yml',
    'english/psychology.yml',
    'english/sports.yml'
]

for file in english_files:
    file_path = os.path.join(corpus_base, file)
    if os.path.exists(file_path):
        print(f"   📚 Entrenando: {file}")
        try:
            trainer.train(file_path)
            print(f"   ✅ Completado: {file}")
        except Exception as e:
            print(f"   ❌ Error en {file}: {e}")
    else:
        print(f"   ⚠️  No encontrado: {file}")

# 4. Entrenar con español
print("\n" + "="*50)
print("🇪🇸 ENTRENANDO CON ESPAÑOL")
print("="*50)

spanish_files = [
    'spanish/greetings.yml',
    'spanish/conversations.yml',
    'spanish/trivia.yml',
    'spanish/history.yml',
    'spanish/science.yml',
    'spanish/computers.yml',
    'spanish/emotion.yml',
    'spanish/food.yml',
    'spanish/health.yml'
]

for file in spanish_files:
    file_path = os.path.join(corpus_base, file)
    if os.path.exists(file_path):
        print(f"   📚 Entrenando: {file}")
        try:
            trainer.train(file_path)
            print(f"   ✅ Completado: {file}")
        except Exception as e:
            print(f"   ❌ Error en {file}: {e}")
    else:
        print(f"   ⚠️  No encontrado: {file}")

# 5. Entrenar con corpus personalizado
custom_path = os.path.join(os.path.dirname(__file__), 'data', 'custom_corpus.yml')
if os.path.exists(custom_path):
    print("\n" + "="*50)
    print("📝 ENTRENANDO CON CORPUS PERSONALIZADO")
    print("="*50)
    try:
        trainer.train(custom_path)
        print("✅ Corpus personalizado entrenado")
    except Exception as e:
        print(f"❌ Error: {e}")

print("\n" + "="*50)
print("✅ ENTRENAMIENTO COMPLETADO")
print("="*50)

# 6. Prueba de verificación
print("\n🔍 PRUEBA DE VERIFICACIÓN")
print("="*50)

pruebas = [
    ("Hello", "inglés"),
    ("How are you?", "inglés"),
    ("Hola", "español"),
    ("¿Cómo estás?", "español")
]

for pregunta, idioma in pruebas:
    try:
        respuesta = chatbot.get_response(pregunta)
        print(f"\n🗣️  [{idioma}] P: {pregunta}")
        print(f"🤖 R: {respuesta}")
    except Exception as e:
        print(f"❌ Error con '{pregunta}': {e}")
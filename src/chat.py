from src.bot import chatbot

def chat():
    """
    Interfaz de línea de comandos para chatear con el bot
    """
    print("=" * 50)
    print("🤖 Chatbot Cronos - Escribe 'salir' para terminar")
    print("=" * 50)
    
    while True:
        user_input = input("\nTú: ")
        
        if user_input.lower() in ['salir', 'exit', 'quit']:
            print("👋 ¡Hasta luego!")
            break
        
        try:
            response = chatbot.get_response(user_input)
            print(f"Bot: {response}")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    chat()
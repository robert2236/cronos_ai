#!/usr/bin/env python
"""
main.py - Punto de entrada principal para el chatbot Cronos
Ubicación: raíz del proyecto
"""

import sys
import os
import argparse
from datetime import datetime

# Asegurar que podemos importar desde src
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def print_banner():
    """Muestra el banner de inicio"""
    banner = """
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║   🧠  CRONOS - Chatbot de Historia de la IA             ║
    ║                                                          ║
    ║   "Conoce la evolución de la Inteligencia Artificial"   ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """
    print(banner)
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"🐍 Python: {sys.version.split()[0]}")
    print()

def inicializar_bot():
    """Inicializa el bot y verifica la configuración"""
    try:
        from src.bot import chatbot
        from src.config import BOT_CONFIG, DATABASE_PATH
        
        print("✅ Bot inicializado correctamente")
        print(f"🤖 Nombre: {BOT_CONFIG['name']}")
        print(f"💾 Base de datos: {DATABASE_PATH}")
        
        # Verificación simplificada (sin usar .logic)
        try:
            # Probar una respuesta simple para verificar que funciona
            test_response = chatbot.get_response("test")
            print("✅ Bot respondiendo correctamente")
        except:
            print("⚠️  El bot está inicializado pero no se pudo probar")
            
        return chatbot
        
    except ImportError as e:
        print(f"❌ Error importando módulos: {e}")
        return None
    except Exception as e:
        print(f"❌ Error inicializando bot: {e}")
        return None

def modo_chat():
    """Inicia el modo chat interactivo"""
    chatbot = inicializar_bot()
    if not chatbot:
        return
    
    print("\n" + "="*50)
    print("💬 MODO CHAT INTERACTIVO")
    print("="*50)
    print("Comandos especiales:")
    print("  /salir  - Terminar la conversación")
    print("  /help   - Mostrar ayuda")
    print("="*50 + "\n")
    
    while True:
        try:
            user_input = input("Tú: ")
            
            if user_input.lower() in ['/salir', 'salir', 'exit', 'quit']:
                print("👋 ¡Hasta luego!")
                break
            elif user_input.lower() == '/help':
                print("\n📋 COMANDOS DISPONIBLES:")
                print("  /salir  - Terminar la conversación")
                print("  /help   - Mostrar esta ayuda")
                print("\n💡 PREGUNTAS DE EJEMPLO:")
                print("  • Qué pasó en 1956?")
                print("  • Quién fue Alan Turing?")
                print("  • Qué es IA débil?")
                print("  • Precursores de la IA")
                print("  • Dime sobre John McCarthy\n")
                continue
            
            respuesta = chatbot.get_response(user_input)
            print(f"🤖 {respuesta}\n")
            
        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error: {e}\n")

def modo_entrenamiento():
    """Entrena el bot con los corpus disponibles"""
    print("🎓 MODO ENTRENAMIENTO")
    print("-"*30)
    
    try:
        from src.train import train_bot
        train_bot()
    except Exception as e:
        print(f"❌ Error durante entrenamiento: {e}")

def modo_info():
    """Muestra información del proyecto"""
    print("📊 INFORMACIÓN DEL PROYECTO")
    print("-"*30)
    
    try:
        from src.config import BOT_CONFIG, DATABASE_PATH, CUSTOM_CORPUS_PATH
        
        print(f"\n📁 **Configuración**")
        print(f"  Bot: {BOT_CONFIG['name']}")
        print(f"  Base datos: {DATABASE_PATH}")
        print(f"  Corpus personalizado: {CUSTOM_CORPUS_PATH}")
        
        # Información de la BD
        if os.path.exists(DATABASE_PATH):
            size = os.path.getsize(DATABASE_PATH) / 1024  # KB
            print(f"  Tamaño BD: {size:.2f} KB")
            
            # Contar statements (opcional)
            try:
                import sqlite3
                conn = sqlite3.connect(DATABASE_PATH)
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM statement")
                count = cursor.fetchone()[0]
                conn.close()
                print(f"  Statements: {count}")
            except:
                pass
        
        # Intentar cargar el adaptador para ver estadísticas
        try:
            from src.adapters.cronos_ia import CronologiaIAAdapter
            from src.bot import chatbot
            
            adapter = CronologiaIAAdapter(chatbot)
            
            # Contar elementos en las bases de conocimiento
            print(f"\n📚 **Base de conocimiento**")
            print(f"  • Hitos históricos: {len(adapter.hitos_ia)}")
            print(f"  • Conceptos clave: {len(adapter.conceptos_clave)}")
            print(f"  • Aplicaciones: {len(adapter.aplicaciones_actuales)}")
            print(f"  • Antecedentes: {len(adapter.antecedentes)}")
            
            # Si existe la sección de precursores
            if hasattr(adapter, 'precursores'):
                print(f"  • Precursores: {len(adapter.precursores)}")
            if hasattr(adapter, 'alan_turing'):
                print(f"  • Alan Turing: Información detallada")
                
        except Exception as e:
            print(f"\n⚠️  No se pudo cargar información del adaptador: {e}")
        
    except Exception as e:
        print(f"❌ Error obteniendo información: {e}")

def modo_test():
    """Ejecuta las pruebas del adaptador"""
    print("🧪 MODO TEST")
    print("-"*30)
    
    try:
        # Importar y ejecutar test_cronos.py
        import subprocess
        result = subprocess.run([sys.executable, 'test_cronos.py'], 
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("❌ Errores:", result.stderr)
    except Exception as e:
        print(f"❌ Error ejecutando tests: {e}")

def main():
    """Función principal"""
    print_banner()
    
    parser = argparse.ArgumentParser(description='Cronos - Chatbot de Historia de la IA')
    parser.add_argument('--modo', '-m', 
                       choices=['chat', 'train', 'info', 'test'],
                       default='chat',
                       help='Modo de ejecución (default: chat)')
    parser.add_argument('--pregunta', '-p',
                       help='Hacer una pregunta directa y salir')
    
    args = parser.parse_args()
    
    # Si hay pregunta directa
    if args.pregunta:
        chatbot = inicializar_bot()
        if chatbot:
            print(f"\n👤 Pregunta: {args.pregunta}")
            respuesta = chatbot.get_response(args.pregunta)
            print(f"🤖 Respuesta: {respuesta}")
        return
    
    # Modos de ejecución
    if args.modo == 'train':
        modo_entrenamiento()
    elif args.modo == 'info':
        modo_info()
    elif args.modo == 'test':
        modo_test()
    else:  # chat mode
        modo_chat()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego!")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
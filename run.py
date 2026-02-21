#!/usr/bin/env python
"""
run.py - Script simplificado para ejecutar el chatbot
Ubicación: raíz del proyecto

Uso:
  python run.py          # Inicia chat
  python run.py --train  # Entrena el bot
  python run.py --info   # Muestra información
"""

import os
import sys
import argparse

def main():
    """Función principal simplificada"""
    
    parser = argparse.ArgumentParser(description='Cronos Chatbot - Script de ejecución')
    parser.add_argument('--train', action='store_true', help='Entrenar el bot')
    parser.add_argument('--info', action='store_true', help='Mostrar información')
    parser.add_argument('--test', action='store_true', help='Ejecutar pruebas')
    parser.add_argument('--pregunta', '-p', help='Hacer una pregunta directa')
    
    args = parser.parse_args()
    
    # Construir comando para main.py
    cmd = [sys.executable, 'main.py']
    
    if args.train:
        cmd.extend(['--modo', 'train'])
    elif args.info:
        cmd.extend(['--modo', 'info'])
    elif args.test:
        cmd.extend(['--modo', 'test'])
    elif args.pregunta:
        cmd.extend(['--pregunta', args.pregunta])
    else:
        cmd.extend(['--modo', 'chat'])
    
    # Ejecutar main.py con los argumentos
    os.system(' '.join(cmd))

def comandos_utiles():
    """Muestra comandos útiles"""
    print("""
📋 **COMANDOS ÚTILES**

Ejecutar chatbot:
  python run.py              # Modo chat
  python run.py --train      # Entrenar bot
  python run.py --info       # Ver información
  python run.py --test       # Ejecutar pruebas

Hacer preguntas directas:
  python run.py -p "Qué pasó en 1956?"
  python run.py -p "Qué es IA débil?"

Atajos:
  python run.py --help       # Ver ayuda
""")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        # Si no hay argumentos, mostrar comandos útiles
        comandos_utiles()
        respuesta = input("\n¿Quieres iniciar el chat? (s/n): ")
        if respuesta.lower() == 's':
            main()
    else:
        main()
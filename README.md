# 🧠 CRONOS-AI: El Museo Interactivo de la Inteligencia Artificial

Un asistente conversacional bilingüe para explorar la historia, conceptos y aplicaciones de la IA desarrollado en Python.

![Python](https://img.shields.io/badge/python-3.9%2B-blue) 
![License](https://img.shields.io/badge/license-MIT-green) 
![ChatterBot](https://img.shields.io/badge/chatterbot-1.0.4-orange) 
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

---

## 📋 DESCRIPCIÓN DEL PROYECTO

**Cronos-AI** es un asistente interactivo que funciona como un museo virtual de la Inteligencia Artificial. Permite a los usuarios explorar de manera conversacional los hitos, personajes y conceptos que han definido esta disciplina a lo largo de más de 80 años de historia.

### Características Principales

- **🌎 Bilingüe automático:** Detecta si preguntas en español o inglés y responde en el mismo idioma.
- **📅 Línea del tiempo:** Cobertura completa desde 1943 hasta 2024 con más de 30 hitos históricos.
- **👥 Biografías:** Información detallada de pioneros como Alan Turing, John McCarthy, Marvin Minsky y Frank Rosenblatt.
- **🧠 Conceptos clave:** Explicaciones sobre IA débil, IA fuerte, Machine Learning, Deep Learning y lógica proposicional.
- **🏥 Aplicaciones actuales:** Análisis de uso de IA en salud, educación, transporte, procesamiento de lenguaje y visión por computadora.
- **🏗️ Arquitectura robusta:** Basado en Programación Orientada a Objetos (POO) y lógica proposicional.
- **📚 Referencias académicas:** Citas verificables en formato APA 7ª edición.

---

## 🚀 TECNOLOGÍAS UTILIZADAS

| Tecnología | Versión | Propósito |
| :--- | :--- | :--- |
| Python | 3.9+ | Lenguaje principal de programación |
| ChatterBot | 1.0.4 | Motor de diálogo conversacional |
| ChatterBot-corpus | 1.2.0 | Corpus lingüísticos inglés/español |
| SQLite3 | - | Base de datos para almacenamiento de conversaciones |
| Regex (re) | - | Detección de años y patrones en consultas |
| POO | - | Programación Orientada a Objetos para estructura modular |
| Anaconda | - | Gestión de entornos virtuales y dependencias |

---

## 📁 ESTRUCTURA DEL PROYECTO

```text
cronos-ai/
├── src/
│   ├── __init__.py
│   ├── config.py              # Configuración del bot
│   ├── bot.py                 # Inicialización del chatbot
│   ├── train.py               # Entrenamiento del bot
│   ├── chat.py                # Interfaz de chat
│   └── adapters/
│       ├── __init__.py
│       └── cronos_ia.py       # 🧠 ADAPTADOR PRINCIPAL (bilingüe)
├── data/
│   ├── database.sqlite3       # Base de datos (auto-generada)
│   └── custom_corpus.yml      # Corpus personalizado (opcional)
├── notebooks/                  # Jupyter notebooks para pruebas
├── tests/                      # Tests unitarios
├── main.py                     # Punto de entrada principal
├── run.py                      # Script simplificado de ejecución
├── test_cronos.py              # Pruebas del adaptador
├── environment.yml             # Dependencias conda
├── requirements.txt            # Dependencias pip
├── .gitignore                  # Archivos ignorados por git
└── README.md                   # Este archivo

🧠 ARQUITECTURA DEL ADAPTADOR
El corazón del proyecto es la clase CronologiaIAAdapter que:

Detecta el idioma de la consulta (español/inglés)

Analiza palabras clave para identificar el tema

Busca en la base de conocimiento estructurada en diccionarios

Genera respuestas en el mismo idioma de la pregunta

python
# Ejemplo simplificado de la detección de idioma
def detectar_idioma(self, texto):
    ingles = ['what', 'who', 'the', 'is']
    espanol = ['qué', 'quién', 'el', 'es']
    # Análisis comparativo
    return 'en' if cont_ingles >= cont_espanol else 'es'
🤝 CONTRIBUIR
¡Las contribuciones son bienvenidas! Puedes ayudar de varias formas:

🐛 Reportar bugs - Abre un issue

💡 Sugerir características - Comparte tus ideas

📚 Ampliar conocimiento - Añade más hitos o precursores

🌐 Mejorar traducciones - Ayuda con el soporte bilingüe

📖 Documentación - Mejora este README

Pasos para contribuir
bash
# 1. Fork el repositorio
# 2. Clona tu fork
git clone https://github.com/tu-usuario/cronos-ai.git

# 3. Crea una rama
git checkout -b feature/nueva-funcionalidad

# 4. Haz tus cambios y commit
git commit -m "Añade nueva funcionalidad"

# 5. Push a tu fork
git push origin feature/nueva-funcionalidad

# 6. Abre un Pull Request
📄 LICENCIA
Este proyecto está bajo la licencia MIT. Ver el archivo LICENSE para más detalles.

📖 REFERENCIAS ACADÉMICAS (APA 7ª ed.)
Turing, A. M. (1950). Computing machinery and intelligence. Mind, 59(236), 433-460.

McCarthy, J., Minsky, M., Shannon, C. E., & Rochester, N. (1955). A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence.

Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. Psychological Review, 65(6), 386-408.

Searle, J. R. (1980). Minds, brains, and programs. Behavioral and Brain Sciences, 3(3), 417-424.

LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. Nature, 521(7553), 436-444.

Russell, S., & Norvig, P. (2020). Artificial Intelligence: A Modern Approach (4th ed.). Pearson.

👨‍💻 AUTOR
Roberto Cuberos
INGENIERIA EN INTELIGENCIA ARTIFICIAL - INSTITUTO PROFESIONAL DE LIDERES
robertocuberos@gmail.com


🙏 AGRADECIMIENTOS
A los pioneros de la Inteligencia Artificial cuyo trabajo documentamos

A la comunidad open source de Python y ChatterBot


Al Instituto Profesional IPL por el apoyo académico

⭐ ¡DALE UNA ESTRELLA!
Si este proyecto te fue útil, considera darle una estrella en GitHub. ¡Gracias!

<div align="center">
Cronos-AI - Preservando la historia de la Inteligencia Artificial, un diálogo a la vez

"El futuro de la IA se construye sobre los hombros de gigantes"

</div> ```

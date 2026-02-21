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

🧠 ARQUITECTURA DEL ADAPTADOR
-----------------------------

El corazón del proyecto es la clase CronologiaIAAdapter. Este componente actúa como el cerebro lógico que procesa la entrada del usuario antes de consultar la base de datos:

   Detección de idioma: Identifica si la consulta es en español o inglés.
   Análisis de palabras clave: Escanea el texto para identificar el tema (año, persona, concepto o aplicación).
   Búsqueda estructurada: Consulta la base de conocimiento organizada en diccionarios y SQLite.
   Generación de respuesta: Construye la salida en el idioma detectado originalmente.

 Ejemplo simplificado de la detección de idioma
    def detectaridioma(self, texto):
        ingles = ['what', 'who', 'the', 'is']
        espanol = ['qué', 'quién', 'el', 'es']

-----------------------------
    
---

## 🤝 CONTRIBUIR

¡Las contribuciones son bienvenidas! Puedes ayudar a que **Cronos-AI** crezca de las siguientes formas:

* **🐛 Reportar bugs:** Abre un *issue* detallando el error y cómo reproducirlo.
* **💡 Sugerir características:** Comparte tus ideas para nuevas funcionalidades o diálogos.
* **📚 Ampliar conocimiento:** Añade más hitos históricos o precursores a la base de datos.
* **🌐 Mejorar traducciones:** Ayuda a perfeccionar el soporte bilingüe (ES/EN).
* **📖 Documentación:** Mejora este archivo README o los comentarios técnicos del código.

### Pasos para contribuir

1.  **Fork** el repositorio.
2.  **Clona** tu fork localmente:
    ```bash
    git clone [https://github.com/tu-usuario/cronos-ai.git](https://github.com/tu-usuario/cronos-ai.git)
    ```
3.  Crea una **rama** para tu funcionalidad:
    ```bash
    git checkout -b feature/nueva-funcionalidad
    ```
4.  Realiza tus **cambios** y haz un commit descriptivo:
    ```bash
    git commit -m "Añade [funcionalidad/hito]: descripción breve"
    ```
5.  Sube los cambios a tu repositorio (**Push**):
    ```bash
    git push origin feature/nueva-funcionalidad
    ```
6.  Abre un **Pull Request** desde GitHub.

---

## 📄 LICENCIA

Este proyecto está bajo la **Licencia MIT**. Puedes consultar el archivo [LICENSE](LICENSE) para más detalles.

---

## 📖 REFERENCIAS ACADÉMICAS (APA 7ª ed.)

* **Turing, A. M. (1950).** *Computing machinery and intelligence*. Mind, 59(236), 433-460.
* **McCarthy, J., Minsky, M., Shannon, C. E., & Rochester, N. (1955).** *A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence*.
* **Rosenblatt, F. (1958).** *The perceptron: A probabilistic model for information storage and organization in the brain*. Psychological Review, 65(6), 386-408.
* **Searle, J. R. (1980).** *Minds, brains, and programs*. Behavioral and Brain Sciences, 3(3), 417-424.
* **LeCun, Y., Bengio, Y., & Hinton, G. (2015).** *Deep learning*. Nature, 521(7553), 436-444.
* **Russell, S., & Norvig, P. (2020).** *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.

---

## 👨‍💻 AUTOR

**Roberto Cuberos** *Ingeniería en Inteligencia Artificial* **Instituto Profesional de Líderes** 📧 [robertocuberos@gmail.com](mailto:robertocuberos@gmail.com)

---

## 🙏 AGRADECIMIENTOS

* A los pioneros de la Inteligencia Artificial cuyo trabajo documentamos en este museo virtual.
* A la comunidad *open source* de Python y a los desarrolladores de **ChatterBot**.
* Al **Instituto Profesional IPL** por el apoyo académico y la guía estratégica en este proyecto.

---

> "El futuro de la IA se construye sobre los hombros de gigantes."

**Cronos-AI** — *Preservando la historia de la Inteligencia Artificial, un diálogo a la vez.*

⭐ **¿Te resultó útil?** ¡Considera darle una estrella a este repositorio en GitHub para apoyar el proyecto!

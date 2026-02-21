"""
Adaptador especializado en la historia, conceptos y evolución de la Inteligencia Artificial
Versión BILINGÜE COMPLETA - Detecta el idioma y responde en el mismo idioma
"""
from chatterbot.logic import LogicAdapter
from chatterbot.conversation import Statement
import re
from datetime import datetime

class CronologiaIAAdapter(LogicAdapter):
    """
    Adaptador que implementa un modelo de conocimiento sobre IA con soporte bilingüe:
    - Detecta automáticamente si la pregunta es en inglés o español
    - Responde en el mismo idioma de la pregunta
    """
    
    def __init__(self, chatbot, **kwargs):
        super().__init__(chatbot, **kwargs)
        
        # ============================================================
        # CONCEPTOS CLAVE DE IA (Bilingüe)
        # ============================================================
        self.conceptos_clave = {
            'ia_debil': {
                'nombre_es': 'IA DÉBIL',
                'nombre_en': 'WEAK AI',
                'definicion_es': 'Sistemas de IA diseñados para tareas específicas sin conciencia real',
                'definicion_en': 'AI systems designed for specific tasks without real consciousness',
                'ejemplos_es': ['Siri', 'Alexa', 'Chatbots', 'Reconocimiento facial'],
                'ejemplos_en': ['Siri', 'Alexa', 'Chatbots', 'Facial recognition'],
                'autores': ['Searle', '1980'],
                'referencia': 'Searle, J. R. (1980). Minds, brains, and programs. Behavioral and Brain Sciences.'
            },
            'ia_fuerte': {
                'nombre_es': 'IA FUERTE',
                'nombre_en': 'STRONG AI',
                'definicion_es': 'Sistemas con conciencia real y capacidad de razonamiento general',
                'definicion_en': 'Systems with real consciousness and general reasoning ability',
                'ejemplos_es': ['AGI (Inteligencia Artificial General)', 'Sistemas hipotéticos'],
                'ejemplos_en': ['AGI (Artificial General Intelligence)', 'Hypothetical systems'],
                'autores': ['Kurzweil', '2005'],
                'referencia': 'Kurzweil, R. (2005). The Singularity is Near. Viking Press.'
            },
            'machine_learning': {
                'nombre_es': 'MACHINE LEARNING',
                'nombre_en': 'MACHINE LEARNING',
                'definicion_es': 'Subcampo de IA que permite a máquinas aprender sin programación explícita',
                'definicion_en': 'Subfield of AI that allows machines to learn without explicit programming',
                'ejemplos_es': ['Supervisado', 'No supervisado', 'Refuerzo'],
                'ejemplos_en': ['Supervised', 'Unsupervised', 'Reinforcement'],
                'autores': ['Samuel', '1959', 'Mitchell', '1997'],
                'referencia': 'Mitchell, T. M. (1997). Machine Learning. McGraw-Hill.'
            },
            'deep_learning': {
                'nombre_es': 'DEEP LEARNING',
                'nombre_en': 'DEEP LEARNING',
                'definicion_es': 'Redes neuronales profundas con múltiples capas de procesamiento',
                'definicion_en': 'Deep neural networks with multiple processing layers',
                'ejemplos_es': ['CNN', 'RNN', 'Transformers'],
                'ejemplos_en': ['CNN', 'RNN', 'Transformers'],
                'autores': ['LeCun', 'Bengio', 'Hinton', '2015'],
                'referencia': 'LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. Nature.'
            },
            'logica_proposicional': {
                'nombre_es': 'LÓGICA PROPOSICIONAL',
                'nombre_en': 'PROPOSITIONAL LOGIC',
                'definicion_es': 'Sistema formal para representar y razonar sobre proposiciones lógicas',
                'definicion_en': 'Formal system for representing and reasoning about logical propositions',
                'ejemplos_es': ['AND', 'OR', 'NOT', 'IF-THEN'],
                'ejemplos_en': ['AND', 'OR', 'NOT', 'IF-THEN'],
                'autores': ['Aristóteles', 'Boole', '1847'],
                'referencia': 'Boole, G. (1847). The Mathematical Analysis of Logic.'
            },
            'poo_aplicada_ia': {
                'nombre_es': 'POO EN IA',
                'nombre_en': 'OOP IN AI',
                'definicion_es': 'Paradigma de programación utilizado en sistemas de IA para modularidad',
                'definicion_en': 'Programming paradigm used in AI systems for modularity',
                'ejemplos_es': ['Clases para agentes', 'Herencia en redes neuronales', 'Encapsulación'],
                'ejemplos_en': ['Agent classes', 'Inheritance in neural networks', 'Encapsulation'],
                'autores': ['Gamma et al.', '1994'],
                'referencia': 'Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). Design Patterns.'
            }
        }

        # ============================================================
        # CRONOLOGÍA COMPLETA DE LA IA (Bilingüe)
        # ============================================================
        self.hitos_ia = {
            # DÉCADA DE 1940
            '1943': {
                'evento_es': 'Modelo de neurona artificial de McCulloch-Pitts',
                'evento_en': 'McCulloch-Pitts artificial neuron model',
                'descripcion_es': 'Warren McCulloch y Walter Pitts crean el primer modelo matemático de una neurona',
                'descripcion_en': 'Warren McCulloch and Walter Pitts create the first mathematical model of a neuron',
                'importancia_es': 'Base matemática de las redes neuronales',
                'importancia_en': 'Mathematical foundation of neural networks',
                'autores': ['McCulloch', 'Pitts'],
                'referencia': 'McCulloch, W. S., & Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity.'
            },
            # DÉCADA DE 1950
            '1950': {
                'evento_es': 'Test de Turing',
                'evento_en': 'Turing Test',
                'descripcion_es': 'Alan Turing propone un método para evaluar la inteligencia de las máquinas',
                'descripcion_en': 'Alan Turing proposes a method to evaluate machine intelligence',
                'importancia_es': 'Primer marco filosófico para la IA',
                'importancia_en': 'First philosophical framework for AI',
                'autores': ['Turing'],
                'referencia': 'Turing, A. M. (1950). Computing machinery and intelligence. Mind.'
            },
            '1951': {
                'evento_es': 'Primera red neuronal funcional (SNARC)',
                'evento_en': 'First functional neural network (SNARC)',
                'descripcion_es': 'Marvin Minsky construye el primer simulador de red neuronal',
                'descripcion_en': 'Marvin Minsky builds the first neural network simulator',
                'importancia_es': 'Primera implementación práctica de redes neuronales',
                'importancia_en': 'First practical implementation of neural networks',
                'autores': ['Minsky'],
                'referencia': 'Minsky, M. (1951). Neural networks and the brain model problem. Princeton University.'
            },
            '1956': {
                'evento_es': 'Conferencia de Dartmouth - NACIMIENTO OFICIAL DE LA IA',
                'evento_en': 'Dartmouth Conference - BIRTH OF AI',
                'descripcion_es': 'John McCarthy acuña el término "Inteligencia Artificial"',
                'descripcion_en': 'John McCarthy coins the term "Artificial Intelligence"',
                'importancia_es': 'Fundación de la IA como disciplina académica',
                'importancia_en': 'Founding of AI as an academic discipline',
                'autores': ['McCarthy', 'Minsky', 'Shannon', 'Rochester'],
                'referencia': 'McCarthy, J., Minsky, M., Shannon, C. E., & Rochester, N. (1955). A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence.'
            },
            '1958': {
                'evento_es': 'Perceptrón de Rosenblatt',
                'evento_en': 'Rosenblatt\'s Perceptron',
                'descripcion_es': 'Frank Rosenblatt desarrolla el perceptrón, primer algoritmo de aprendizaje supervisado',
                'descripcion_en': 'Frank Rosenblatt develops the perceptron, first supervised learning algorithm',
                'importancia_es': 'Base del aprendizaje automático moderno',
                'importancia_en': 'Foundation of modern machine learning',
                'autores': ['Rosenblatt'],
                'referencia': 'Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain.'
            },
            # DÉCADA DE 1960
            '1965': {
                'evento_es': 'ELIZA - Primer chatbot de la historia',
                'evento_en': 'ELIZA - First chatbot in history',
                'descripcion_es': 'Joseph Weizenbaum crea ELIZA, el primer programa de procesamiento de lenguaje natural',
                'descripcion_en': 'Joseph Weizenbaum creates ELIZA, the first natural language processing program',
                'importancia_es': 'Inicio de la conversación hombre-máquina',
                'importancia_en': 'Beginning of human-machine conversation',
                'autores': ['Weizenbaum'],
                'referencia': 'Weizenbaum, J. (1966). ELIZA - A computer program. Communications of the ACM.'
            },
            '1968': {
                'evento_es': 'SHRDLU - Comprensión del lenguaje natural',
                'evento_en': 'SHRDLU - Natural language understanding',
                'descripcion_es': 'Terry Winograd desarrolla SHRDLU, sistema que entiende y manipula bloques virtuales',
                'descripcion_en': 'Terry Winograd develops SHRDLU, a system that understands and manipulates virtual blocks',
                'importancia_es': 'Avance en comprensión contextual',
                'importancia_en': 'Advance in contextual understanding',
                'autores': ['Winograd'],
                'referencia': 'Winograd, T. (1971). Procedures as a representation for data in a computer program for understanding natural language.'
            },
            # DÉCADA DE 1970
            '1973': {
                'evento_es': 'Primer invierno de la IA - Informe Lighthill',
                'evento_en': 'First AI winter - Lighthill Report',
                'descripcion_es': 'Gobierno británico reduce drásticamente financiamiento por falta de resultados prácticos',
                'descripcion_en': 'British government drastically reduces funding due to lack of practical results',
                'importancia_es': 'Lección sobre expectativas realistas en IA',
                'importancia_en': 'Lesson about realistic expectations in AI',
                'autores': ['Lighthill'],
                'referencia': 'Lighthill, J. (1973). Artificial Intelligence: A General Survey.'
            },
            '1974': {
                'evento_es': 'Backpropagation (descubrimiento)',
                'evento_en': 'Backpropagation (discovery)',
                'descripcion_es': 'Paul Werbos descubre el algoritmo de retropropagación',
                'descripcion_en': 'Paul Werbos discovers the backpropagation algorithm',
                'importancia_es': 'Fundamento del entrenamiento de redes profundas',
                'importancia_en': 'Foundation of deep network training',
                'autores': ['Werbos'],
                'referencia': 'Werbos, P. (1974). Beyond Regression: New Tools for Prediction and Analysis in the Behavioral Sciences.'
            },
            # DÉCADA DE 1980
            '1980': {
                'evento_es': 'Habitación China de Searle',
                'evento_en': 'Searle\'s Chinese Room',
                'descripcion_es': 'John Searle propone el experimento mental contra la IA fuerte',
                'descripcion_en': 'John Searle proposes thought experiment against strong AI',
                'importancia_es': 'Debate filosófico sobre conciencia en IA',
                'importancia_en': 'Philosophical debate about consciousness in AI',
                'autores': ['Searle'],
                'referencia': 'Searle, J. R. (1980). Minds, brains, and programs.'
            },
            '1986': {
                'evento_es': 'Renacimiento del conexionismo',
                'evento_en': 'Connectionism renaissance',
                'descripcion_es': 'Rumelhart, Hinton y Williams popularizan backpropagation',
                'descripcion_en': 'Rumelhart, Hinton and Williams popularize backpropagation',
                'importancia_es': 'Revolución de redes neuronales',
                'importancia_en': 'Neural network revolution',
                'autores': ['Rumelhart', 'Hinton', 'Williams'],
                'referencia': 'Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. Nature.'
            },
            # DÉCADA DE 1990
            '1997': {
                'evento_es': 'Deep Blue vs Kasparov',
                'evento_en': 'Deep Blue vs Kasparov',
                'descripcion_es': 'IBM Deep Blue derrota al campeón mundial de ajedrez Garry Kasparov',
                'descripcion_en': 'IBM Deep Blue defeats world chess champion Garry Kasparov',
                'importancia_es': 'Primera victoria de IA sobre humano en juego complejo',
                'importancia_en': 'First AI victory over human in complex game',
                'autores': ['Campbell', 'Hoane', 'Hsu'],
                'referencia': 'Campbell, M., Hoane, A. J., & Hsu, F. H. (2002). Deep Blue. Artificial Intelligence.'
            },
            # DÉCADA DE 2000
            '2006': {
                'evento_es': 'Deep Learning (nombre acuñado)',
                'evento_en': 'Deep Learning (term coined)',
                'descripcion_es': 'Geoffrey Hinton acuña "Deep Learning" para redes profundas',
                'descripcion_en': 'Geoffrey Hinton coins "Deep Learning" for deep networks',
                'importancia_es': 'Inicio de la era del deep learning',
                'importancia_en': 'Beginning of deep learning era',
                'autores': ['Hinton', 'Salakhutdinov'],
                'referencia': 'Hinton, G. E., & Salakhutdinov, R. R. (2006). Reducing the dimensionality of data with neural networks. Science.'
            },
            # DÉCADA DE 2010
            '2012': {
                'evento_es': 'AlexNet gana ImageNet',
                'evento_en': 'AlexNet wins ImageNet',
                'descripcion_es': 'Krizhevsky, Sutskever y Hinton ganan ImageNet con red profunda CNN',
                'descripcion_en': 'Krizhevsky, Sutskever and Hinton win ImageNet with deep CNN',
                'importancia_es': 'Demostración del poder del deep learning',
                'importancia_en': 'Demonstration of deep learning power',
                'autores': ['Krizhevsky', 'Sutskever', 'Hinton'],
                'referencia': 'Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. NeurIPS.'
            },
            '2016': {
                'evento_es': 'AlphaGo vence a Lee Sedol',
                'evento_en': 'AlphaGo beats Lee Sedol',
                'descripcion_es': 'DeepMind derrota al campeón mundial de Go',
                'descripcion_en': 'DeepMind defeats world Go champion',
                'importancia_es': 'Hito en aprendizaje por refuerzo profundo',
                'importancia_en': 'Milestone in deep reinforcement learning',
                'autores': ['Silver', 'et al.'],
                'referencia': 'Silver, D., et al. (2016). Mastering the game of Go with deep neural networks and tree search. Nature.'
            },
            '2017': {
                'evento_es': 'Transformers - Attention is All You Need',
                'evento_en': 'Transformers - Attention is All You Need',
                'descripcion_es': 'Google Brain publica arquitectura Transformer',
                'descripcion_en': 'Google Brain publishes Transformer architecture',
                'importancia_es': 'Revolución en procesamiento de lenguaje natural',
                'importancia_en': 'Revolution in natural language processing',
                'autores': ['Vaswani', 'et al.'],
                'referencia': 'Vaswani, A., et al. (2017). Attention is all you need. NeurIPS.'
            },
            # DÉCADA DE 2020
            '2020': {
                'evento_es': 'GPT-3 de OpenAI',
                'evento_en': 'GPT-3 from OpenAI',
                'descripcion_es': 'Modelo con 175 mil millones de parámetros',
                'descripcion_en': 'Model with 175 billion parameters',
                'importancia_es': 'Demostración de capacidades emergentes',
                'importancia_en': 'Demonstration of emergent capabilities',
                'autores': ['Brown', 'et al.'],
                'referencia': 'Brown, T., et al. (2020). Language models are few-shot learners. NeurIPS.'
            },
            '2022': {
                'evento_es': 'ChatGPT - Democratización de la IA',
                'evento_en': 'ChatGPT - AI Democratization',
                'descripcion_es': 'Lanzamiento público de ChatGPT, 100M usuarios en 2 meses',
                'descripcion_en': 'Public launch of ChatGPT, 100M users in 2 months',
                'importancia_es': 'Masificación del acceso a IA conversacional',
                'importancia_en': 'Massification of access to conversational AI',
                'autores': ['OpenAI'],
                'referencia': 'OpenAI. (2022). ChatGPT: Optimizing language models for dialogue.'
            },
            '2023': {
                'evento_es': 'GPT-4 y modelos multimodales',
                'evento_en': 'GPT-4 and multimodal models',
                'descripcion_es': 'Modelos capaces de procesar texto, imágenes y más',
                'descripcion_en': 'Models capable of processing text, images and more',
                'importancia_es': 'Avance hacia inteligencia artificial general',
                'importancia_en': 'Progress toward artificial general intelligence',
                'autores': ['OpenAI'],
                'referencia': 'OpenAI. (2023). GPT-4 Technical Report.'
            }
        }

        # ============================================================
        # APLICACIONES ACTUALES DE IA (Bilingüe)
        # ============================================================
        self.aplicaciones_actuales = {
            'salud': {
                'nombre_es': 'SALUD',
                'nombre_en': 'HEALTHCARE',
                'descripcion_es': 'Diagnóstico médico, descubrimiento de fármacos, medicina personalizada',
                'descripcion_en': 'Medical diagnosis, drug discovery, personalized medicine',
                'ejemplos_es': ['AlphaFold', 'IBM Watson Oncology', 'DeepMind Health'],
                'ejemplos_en': ['AlphaFold', 'IBM Watson Oncology', 'DeepMind Health'],
                'referencia': 'Jumper, J., et al. (2021). Highly accurate protein structure prediction with AlphaFold. Nature.'
            },
            'educacion': {
                'nombre_es': 'EDUCACIÓN',
                'nombre_en': 'EDUCATION',
                'descripcion_es': 'Tutoría personalizada, adaptación de contenido, evaluación automática',
                'descripcion_en': 'Personalized tutoring, content adaptation, automatic assessment',
                'ejemplos_es': ['Chatbots educativos', 'Sistemas adaptativos', 'CronosBot'],
                'ejemplos_en': ['Educational chatbots', 'Adaptive systems', 'CronosBot'],
                'referencia': 'Luckin, R., et al. (2016). Intelligence Unleashed: An argument for AI in Education.'
            },
            'vehiculos_autonomos': {
                'nombre_es': 'VEHÍCULOS AUTÓNOMOS',
                'nombre_en': 'AUTONOMOUS VEHICLES',
                'descripcion_es': 'Coches autónomos, sistemas de asistencia a conducción',
                'descripcion_en': 'Self-driving cars, driver assistance systems',
                'ejemplos_es': ['Waymo', 'Tesla Autopilot', 'Cruise'],
                'ejemplos_en': ['Waymo', 'Tesla Autopilot', 'Cruise'],
                'referencia': 'Bojarski, M., et al. (2016). End to End Learning for Self-Driving Cars. arXiv:1604.07316.'
            },
            'procesamiento_lenguaje': {
                'nombre_es': 'PROCESAMIENTO DE LENGUAJE',
                'nombre_en': 'LANGUAGE PROCESSING',
                'descripcion_es': 'Traducción, resumen, generación de texto, análisis de sentimientos',
                'descripcion_en': 'Translation, summarization, text generation, sentiment analysis',
                'ejemplos_es': ['ChatGPT', 'Google Translate', 'Claude', 'Gemini'],
                'ejemplos_en': ['ChatGPT', 'Google Translate', 'Claude', 'Gemini'],
                'referencia': 'Vaswani, A., et al. (2017). Attention is all you need. NeurIPS.'
            },
            'vision_computadora': {
                'nombre_es': 'VISIÓN POR COMPUTADORA',
                'nombre_en': 'COMPUTER VISION',
                'descripcion_es': 'Reconocimiento facial, análisis de imágenes, detección de objetos',
                'descripcion_en': 'Facial recognition, image analysis, object detection',
                'ejemplos_es': ['Sistemas de vigilancia', 'Diagnóstico por imágenes', 'Filtros AR'],
                'ejemplos_en': ['Surveillance systems', 'Medical imaging', 'AR filters'],
                'referencia': 'Krizhevsky, A., et al. (2012). ImageNet classification with deep convolutional neural networks. NeurIPS.'
            }
        }

        # ============================================================
        # ANTECEDENTES SIMILARES (Chatbots educativos) - Bilingüe
        # ============================================================
        self.antecedentes = {
            'eliza': {
                'nombre': 'ELIZA (1966)',
                'descripcion_es': 'Primer chatbot, simulaba psicoterapeuta',
                'descripcion_en': 'First chatbot, simulated psychotherapist',
                'relevancia_es': 'Base histórica de este proyecto',
                'relevancia_en': 'Historical basis of this project',
                'autores': ['Weizenbaum'],
                'referencia': 'Weizenbaum, J. (1966). ELIZA - A computer program. Communications of the ACM.'
            },
            'alice': {
                'nombre': 'ALICE (1995)',
                'descripcion_es': 'Chatbot ganador del Loebner Prize',
                'descripcion_en': 'Loebner Prize winning chatbot',
                'relevancia_es': 'Introdujo AIML (lenguaje para chatbots)',
                'relevancia_en': 'Introduced AIML (language for chatbots)',
                'autores': ['Wallace'],
                'referencia': 'Wallace, R. S. (2003). The elements of AIML style.'
            },
            'smarterchild': {
                'nombre': 'SmarterChild (2001)',
                'descripcion_es': 'Chatbot en AIM y MSN Messenger',
                'descripcion_en': 'Chatbot on AIM and MSN Messenger',
                'relevancia_es': 'Antecesor de asistentes modernos',
                'relevancia_en': 'Predecessor of modern assistants',
                'autores': ['ActiveBuddy'],
                'referencia': 'ActiveBuddy, Inc. (2001). SmarterChild: Intelligent conversation for instant messaging.'
            }
        }

        # ============================================================
        # ALAN TURING - BIOGRAFÍA Y APORTES (Bilingüe)
        # ============================================================
        self.alan_turing = {
            'biografia': {
                'nombre_completo': 'Alan Mathison Turing',
                'nacimiento': '23 de junio de 1912, Londres, Reino Unido',
                'fallecimiento': '7 de junio de 1954, Wilmslow, Reino Unido',
                'educacion': 'King\'s College, Cambridge; Universidad de Princeton',
                'profesion_es': 'Matemático, lógico, criptógrafo, científico de la computación',
                'profesion_en': 'Mathematician, logician, cryptographer, computer scientist',
                'resumen_es': 'Considerado el padre de la ciencia de la computación y la inteligencia artificial.',
                'resumen_en': 'Considered the father of computer science and artificial intelligence.'
            },
            'aportes_principales': {
                'maquina_turing': {
                    'titulo_es': 'Máquina de Turing (1936)',
                    'titulo_en': 'Turing Machine (1936)',
                    'descripcion_es': 'Modelo abstracto que define los límites de la computación',
                    'descripcion_en': 'Abstract model that defines the limits of computation',
                    'importancia_es': 'Fundamento de la teoría de la computación',
                    'importancia_en': 'Foundation of computation theory',
                    'referencia': 'Turing, A. M. (1936). On Computable Numbers.'
                },
                'test_turing': {
                    'titulo_es': 'Test de Turing (1950)',
                    'titulo_en': 'Turing Test (1950)',
                    'descripcion_es': 'Prueba para evaluar si una máquina puede exhibir comportamiento inteligente',
                    'descripcion_en': 'Test to evaluate whether a machine can exhibit intelligent behavior',
                    'importancia_es': 'Primer marco filosófico para evaluar la IA',
                    'importancia_en': 'First philosophical framework to evaluate AI',
                    'referencia': 'Turing, A. M. (1950). Computing machinery and intelligence. Mind.'
                },
                'criptografia': {
                    'titulo_es': 'Enigma y Bletchley Park',
                    'titulo_en': 'Enigma and Bletchley Park',
                    'descripcion_es': 'Lideró el equipo que descifró el código Enigma durante la Segunda Guerra Mundial',
                    'descripcion_en': 'Led the team that deciphered the Enigma code during World War II',
                    'importancia_es': 'Contribución crucial a la victoria aliada',
                    'importancia_en': 'Crucial contribution to Allied victory',
                    'referencia': 'Hodges, A. (1983). Alan Turing: The Enigma.'
                }
            },
            'reconocimientos': {
                'indulto_real_es': 'Recibió indulto real póstumo en 2013',
                'indulto_real_en': 'Received posthumous royal pardon in 2013',
                'billete_es': 'Aparece en el billete de £50 desde 2021',
                'billete_en': 'Appears on the £50 note since 2021',
                'legado_es': 'El premio Turing es el "Nobel de la computación"',
                'legado_en': 'The Turing Award is the "Nobel Prize of computing"'
            }
        }

        # ============================================================
        # PRECURSORES DE LA IA (Bilingüe)
        # ============================================================
        self.precursores = {
            'john_mccarthy': {
                'nombre': 'John McCarthy',
                'fechas': '1927-2011',
                'nacionalidad_es': 'Estadounidense',
                'nacionalidad_en': 'American',
                'logros_es': [
                    'Acuñó el término "Inteligencia Artificial" en 1956',
                    'Organizó la Conferencia de Dartmouth',
                    'Desarrolló LISP (1958)',
                    'Premio Turing 1971'
                ],
                'logros_en': [
                    'Coined the term "Artificial Intelligence" in 1956',
                    'Organized the Dartmouth Conference',
                    'Developed LISP (1958)',
                    'Turing Award 1971'
                ],
                'contribucion_es': 'Padre fundador de la IA',
                'contribucion_en': 'Founding father of AI',
                'frase_es': '"La IA no es un sustituto de la inteligencia humana"',
                'frase_en': '"AI is not a substitute for human intelligence"'
            },
            'marvin_minsky': {
                'nombre': 'Marvin Minsky',
                'fechas': '1927-2016',
                'nacionalidad_es': 'Estadounidense',
                'nacionalidad_en': 'American',
                'logros_es': [
                    'Cofundador del Laboratorio de IA del MIT',
                    'Construyó la primera red neuronal funcional (SNARC, 1951)',
                    'Premio Turing 1969'
                ],
                'logros_en': [
                    'Co-founder of MIT AI Laboratory',
                    'Built first functional neural network (SNARC, 1951)',
                    'Turing Award 1969'
                ],
                'contribucion_es': 'Pionero en redes neuronales',
                'contribucion_en': 'Pioneer in neural networks',
                'frase_es': '"La pregunta no es si las máquinas pueden pensar"',
                'frase_en': '"The question is not whether machines can think"'
            },
            'frank_rosenblatt': {
                'nombre': 'Frank Rosenblatt',
                'fechas': '1928-1971',
                'nacionalidad_es': 'Estadounidense',
                'nacionalidad_en': 'American',
                'logros_es': [
                    'Creó el Perceptrón (1958)',
                    'Primer algoritmo de aprendizaje supervisado',
                    'Desarrolló el Mark I Perceptron'
                ],
                'logros_en': [
                    'Created the Perceptron (1958)',
                    'First supervised learning algorithm',
                    'Developed Mark I Perceptron'
                ],
                'contribucion_es': 'Padre del conexionismo moderno',
                'contribucion_en': 'Father of modern connectionism',
                'frase_es': '"El perceptrón ilustra propiedades de sistemas inteligentes"',
                'frase_en': '"The perceptron illustrates properties of intelligent systems"'
            },
            'claude_shannon': {
                'nombre': 'Claude Shannon',
                'fechas': '1916-2001',
                'nacionalidad_es': 'Estadounidense',
                'nacionalidad_en': 'American',
                'logros_es': [
                    'Fundador de la teoría de la información',
                    'Creó el concepto de bit',
                    'Desarrolló el primer jugador automático de ajedrez'
                ],
                'logros_en': [
                    'Founder of information theory',
                    'Created the bit concept',
                    'Developed first automatic chess player'
                ],
                'contribucion_es': 'Bases matemáticas de la comunicación',
                'contribucion_en': 'Mathematical foundations of communication',
                'frase_es': '"La información es reducción de incertidumbre"',
                'frase_en': '"Information is reduction of uncertainty"'
            }
        }

        # ============================================================
        # PALABRAS CLAVE PARA ACTIVACIÓN (Bilingüe)
        # ============================================================
        self.palabras_clave = [
            # Historia y cronología
            'historia', 'cronología', 'evolución', 'history', 'timeline', 'evolution',
            'quién inventó', 'cuándo se creó', 'who invented', 'when was created',
            
            # Conceptos clave
            'ia débil', 'ia fuerte', 'weak ai', 'strong ai',
            'machine learning', 'deep learning', 'aprendizaje automático',
            'red neuronal', 'neural network', 'lógica proposicional', 'propositional logic',
            'poo', 'oop', 'programación orientada a objetos', 'object oriented programming',
            
            # Aplicaciones
            'aplicaciones', 'applications', 'usos', 'uses', 'para qué sirve',
            'salud', 'health', 'educación', 'education', 'vehículos autónomos', 'autonomous vehicles',
            
            # Años
            r'19\d{2}', r'20\d{2}', r'años \d+', r'year \d+',
            
            # Autores
            'turing', 'mccarthy', 'minsky', 'rosenblatt', 'shannon', 'hinton',
            
            # Antecedentes
            'eliza', 'alice', 'smarterchild', 'chatbot',
            
            # Precursores
            'precursores', 'pioneros', 'padres de la ia', 'precursors', 'pioneers', 'fathers of ai'
        ]

    def detectar_idioma(self, texto):
        """
        Detecta si el texto está en inglés o español
        """
        texto_lower = texto.lower()
        
        # Palabras características de preguntas en inglés
        ingles_preguntas = ['what', 'who', 'when', 'where', 'why', 'how', 'is', 'are', 'was', 'were', 'the']
        # Palabras características de preguntas en español
        espanol_preguntas = ['qué', 'quién', 'cuándo', 'dónde', 'por qué', 'cómo', 'es', 'son', 'fue', 'eran', 'el', 'la']
        
        cont_ingles = sum(1 for p in ingles_preguntas if f' {p} ' in f' {texto_lower} ')
        cont_espanol = sum(1 for p in espanol_preguntas if f' {p} ' in f' {texto_lower} ')
        
        return 'en' if cont_ingles >= cont_espanol else 'es'

    def can_process(self, statement):
        """
        Determina si el adaptador puede procesar la entrada
        """
        texto = statement.text.lower()
        
        for palabra in self.palabras_clave:
            if isinstance(palabra, str) and palabra in texto:
                return True
        
        if re.search(r'(en|during|in|desde|durante) (19|20)\d{2}', texto):
            return True
        
        autores = ['turing', 'mccarthy', 'minsky', 'rosenblatt', 'shannon']
        for autor in autores:
            if autor in texto:
                return True
        
        return False

    def process(self, statement, additional_response_selection_parameters=None):
        """
        Procesa la entrada y genera respuesta en el mismo idioma
        """
        texto = statement.text.lower()
        idioma = self.detectar_idioma(texto)
        respuesta = ""
        
        # ======================================================
        # 1. BUSCAR POR AÑO ESPECÍFICO
        # ======================================================
        match_ano = re.search(r'19\d{2}|20\d{2}', texto)
        if match_ano:
            ano = match_ano.group()
            if ano in self.hitos_ia:
                hito = self.hitos_ia[ano]
                if idioma == 'en':
                    respuesta = f"📅 **{ano}: {hito['evento_en']}**\n\n"
                    respuesta += f"📝 **Description:** {hito['descripcion_en']}\n\n"
                    respuesta += f"✨ **Importance:** {hito['importancia_en']}\n\n"
                    respuesta += f"👥 **People:** {', '.join(hito['autores'])}\n\n"
                    respuesta += f"📚 **Reference:** {hito['referencia']}"
                else:
                    respuesta = f"📅 **{ano}: {hito['evento_es']}**\n\n"
                    respuesta += f"📝 **Descripción:** {hito['descripcion_es']}\n\n"
                    respuesta += f"✨ **Importancia:** {hito['importancia_es']}\n\n"
                    respuesta += f"👥 **Autores:** {', '.join(hito['autores'])}\n\n"
                    respuesta += f"📚 **Referencia:** {hito['referencia']}"
        
        # ======================================================
        # 2. BUSCAR POR CONCEPTO CLAVE
        # ======================================================
        elif any(p in texto for p in ['ia débil', 'ia fuerte', 'weak ai', 'strong ai']):
            if 'débil' in texto or 'weak' in texto:
                concepto = self.conceptos_clave['ia_debil']
                if idioma == 'en':
                    respuesta = f"🤖 **{concepto['nombre_en']}**\n\n"
                    respuesta += f"📚 **Definition:** {concepto['definicion_en']}\n\n"
                    respuesta += f"💡 **Examples:** {', '.join(concepto['ejemplos_en'])}\n\n"
                    respuesta += f"📖 **Reference:** {concepto['referencia']}"
                else:
                    respuesta = f"🤖 **{concepto['nombre_es']}**\n\n"
                    respuesta += f"📚 **Definición:** {concepto['definicion_es']}\n\n"
                    respuesta += f"💡 **Ejemplos:** {', '.join(concepto['ejemplos_es'])}\n\n"
                    respuesta += f"📖 **Referencia:** {concepto['referencia']}"
            elif 'fuerte' in texto or 'strong' in texto:
                concepto = self.conceptos_clave['ia_fuerte']
                if idioma == 'en':
                    respuesta = f"🧠 **{concepto['nombre_en']}**\n\n"
                    respuesta += f"📚 **Definition:** {concepto['definicion_en']}\n\n"
                    respuesta += f"💡 **Examples:** {', '.join(concepto['ejemplos_en'])}\n\n"
                    respuesta += f"📖 **Reference:** {concepto['referencia']}"
                else:
                    respuesta = f"🧠 **{concepto['nombre_es']}**\n\n"
                    respuesta += f"📚 **Definición:** {concepto['definicion_es']}\n\n"
                    respuesta += f"💡 **Ejemplos:** {', '.join(concepto['ejemplos_es'])}\n\n"
                    respuesta += f"📖 **Referencia:** {concepto['referencia']}"
        
        # ======================================================
        # 3. BUSCAR POR APLICACIONES
        # ======================================================
        elif any(p in texto for p in ['aplicaciones', 'applications', 'usos', 'uses']):
            if idioma == 'en':
                respuesta = "🔍 **CURRENT AI APPLICATIONS**\n\n"
                for area, datos in self.aplicaciones_actuales.items():
                    respuesta += f"🏥 **{datos['nombre_en']}**\n"
                    respuesta += f"📌 {datos['descripcion_en']}\n"
                    respuesta += f"💻 Examples: {', '.join(datos['ejemplos_en'])}\n"
                    respuesta += f"📚 Ref: {datos['referencia']}\n\n"
            else:
                respuesta = "🔍 **APLICACIONES ACTUALES DE IA**\n\n"
                for area, datos in self.aplicaciones_actuales.items():
                    respuesta += f"🏥 **{datos['nombre_es']}**\n"
                    respuesta += f"📌 {datos['descripcion_es']}\n"
                    respuesta += f"💻 Ejemplos: {', '.join(datos['ejemplos_es'])}\n"
                    respuesta += f"📚 Ref: {datos['referencia']}\n\n"
        
        # ======================================================
        # 4. BUSCAR POR ANTECEDENTES
        # ======================================================
        elif any(p in texto for p in ['antecedentes', 'background', 'eliza', 'alice']):
            if idioma == 'en':
                respuesta = "🕰️ **EDUCATIONAL CHATBOT PRECEDENTS**\n\n"
                for ant, datos in self.antecedentes.items():
                    respuesta += f"🔹 **{datos['nombre']}**\n"
                    respuesta += f"📌 {datos['descripcion_en']}\n"
                    respuesta += f"🎯 Relevance: {datos['relevancia_en']}\n"
                    respuesta += f"📚 Ref: {datos['referencia']}\n\n"
            else:
                respuesta = "🕰️ **ANTECEDENTES DE CHATBOTS EDUCATIVOS**\n\n"
                for ant, datos in self.antecedentes.items():
                    respuesta += f"🔹 **{datos['nombre']}**\n"
                    respuesta += f"📌 {datos['descripcion_es']}\n"
                    respuesta += f"🎯 Relevancia: {datos['relevancia_es']}\n"
                    respuesta += f"📚 Ref: {datos['referencia']}\n\n"
        
        # ======================================================
        # 5. BUSCAR POR ALAN TURING
        # ======================================================
        elif any(p in texto for p in ['alan turing', 'turing', 'enigma']):
            if any(p in texto for p in ['quién fue', 'who was', 'biografía', 'biography']):
                t = self.alan_turing['biografia']
                if idioma == 'en':
                    respuesta = f"👤 **{t['nombre_completo']}**\n\n"
                    respuesta += f"📅 **Born:** {t['nacimiento']}\n"
                    respuesta += f"⚰️ **Died:** {t['fallecimiento']}\n"
                    respuesta += f"🎓 **Education:** {t['educacion']}\n"
                    respuesta += f"💼 **Profession:** {t['profesion_en']}\n\n"
                    respuesta += f"📝 **Summary:** {t['resumen_en']}"
                else:
                    respuesta = f"👤 **{t['nombre_completo']}**\n\n"
                    respuesta += f"📅 **Nacimiento:** {t['nacimiento']}\n"
                    respuesta += f"⚰️ **Fallecimiento:** {t['fallecimiento']}\n"
                    respuesta += f"🎓 **Educación:** {t['educacion']}\n"
                    respuesta += f"💼 **Profesión:** {t['profesion_es']}\n\n"
                    respuesta += f"📝 **Resumen:** {t['resumen_es']}"
            
            elif 'test' in texto or 'prueba' in texto:
                aporte = self.alan_turing['aportes_principales']['test_turing']
                if idioma == 'en':
                    respuesta = f"🧪 **{aporte['titulo_en']}**\n\n"
                    respuesta += f"📝 {aporte['descripcion_en']}\n\n"
                    respuesta += f"✨ **Importance:** {aporte['importancia_en']}\n\n"
                    respuesta += f"📚 **Reference:** {aporte['referencia']}"
                else:
                    respuesta = f"🧪 **{aporte['titulo_es']}**\n\n"
                    respuesta += f"📝 {aporte['descripcion_es']}\n\n"
                    respuesta += f"✨ **Importancia:** {aporte['importancia_es']}\n\n"
                    respuesta += f"📚 **Referencia:** {aporte['referencia']}"
            
            else:
                if idioma == 'en':
                    respuesta = f"👤 **ALAN TURING (1912-1954)**\n\n"
                    respuesta += f"{self.alan_turing['biografia']['resumen_en']}\n\n"
                    respuesta += f"**Main contributions:**\n"
                    respuesta += f"• 💻 Turing Machine (1936)\n"
                    respuesta += f"• 🧪 Turing Test (1950)\n"
                    respuesta += f"• 🔐 Enigma code breaking (1940-1945)\n\n"
                    respuesta += f"💡 **Ask about:** 'Who was Turing?', 'What is the Turing Test?'"
                else:
                    respuesta = f"👤 **ALAN TURING (1912-1954)**\n\n"
                    respuesta += f"{self.alan_turing['biografia']['resumen_es']}\n\n"
                    respuesta += f"**Principales aportes:**\n"
                    respuesta += f"• 💻 Máquina de Turing (1936)\n"
                    respuesta += f"• 🧪 Test de Turing (1950)\n"
                    respuesta += f"• 🔐 Descifrado de Enigma (1940-1945)\n\n"
                    respuesta += f"💡 **Pregunta sobre:** '¿Quién fue Turing?', '¿Qué es el test de Turing?'"
        
        # ======================================================
        # 6. BUSCAR POR PRECURSORES
        # ======================================================
        elif any(p in texto for p in ['mccarthy', 'minsky', 'rosenblatt', 'shannon', 'precursor', 'pioneer']):
            for key, p in self.precursores.items():
                if key.split('_')[1] in texto or p['nombre'].lower() in texto:
                    if idioma == 'en':
                        respuesta = f"👤 **{p['nombre']} ({p['fechas']})** - {p['nacionalidad_en']}\n\n"
                        respuesta += f"📌 **Main contribution:** {p['contribucion_en']}\n\n"
                        respuesta += f"🏆 **Key achievements:**\n"
                        for logro in p['logros_en']:
                            respuesta += f"• {logro}\n"
                        respuesta += f"\n💬 *{p['frase_en']}*"
                    else:
                        respuesta = f"👤 **{p['nombre']} ({p['fechas']})** - {p['nacionalidad_es']}\n\n"
                        respuesta += f"📌 **Contribución principal:** {p['contribucion_es']}\n\n"
                        respuesta += f"🏆 **Logros destacados:**\n"
                        for logro in p['logros_es']:
                            respuesta += f"• {logro}\n"
                        respuesta += f"\n💬 *{p['frase_es']}*"
                    break
            else:
                if idioma == 'en':
                    respuesta = "👥 **AI PRECURSORS**\n\n"
                    for p in self.precursores.values():
                        respuesta += f"• **{p['nombre']}** ({p['fechas']})\n"
                    respuesta += "\n💡 **Ask about each one: 'Who was John McCarthy?'**"
                else:
                    respuesta = "👥 **PRECURSORES DE LA IA**\n\n"
                    for p in self.precursores.values():
                        respuesta += f"• **{p['nombre']}** ({p['fechas']})\n"
                    respuesta += "\n💡 **Pregunta sobre cada uno: '¿Quién fue John McCarthy?'**"
        
        # ======================================================
        # 7. RESPUESTA POR DEFECTO (Cronología)
        # ======================================================
        else:
            if idioma == 'en':
                respuesta = "📚 **COMPLETE AI HISTORY**\n\n"
                decadas = {}
                for ano, datos in self.hitos_ia.items():
                    decada = ano[:3] + '0'
                    if decada not in decadas:
                        decadas[decada] = []
                    decadas[decada].append((ano, datos))
                
                for decada in sorted(decadas.keys())[:5]:  # Solo últimas 5 décadas
                    respuesta += f"\n📅 **{decada}s**\n"
                    for ano, datos in sorted(decadas[decada])[:2]:  # Solo 2 hitos por década
                        respuesta += f"   • **{ano}:** {datos['evento_en']}\n"
                
                respuesta += "\n💡 **For more details, ask: 'What happened in 1956?'**"
            else:
                respuesta = "📚 **CRONOLOGÍA COMPLETA DE LA IA**\n\n"
                decadas = {}
                for ano, datos in self.hitos_ia.items():
                    decada = ano[:3] + '0'
                    if decada not in decadas:
                        decadas[decada] = []
                    decadas[decada].append((ano, datos))
                
                for decada in sorted(decadas.keys())[:5]:
                    respuesta += f"\n📅 **DÉCADA DE {decada}**\n"
                    for ano, datos in sorted(decadas[decada])[:2]:
                        respuesta += f"   • **{ano}:** {datos['evento_es']}\n"
                
                respuesta += "\n💡 **Para más detalles, pregunta: '¿Qué pasó en 1956?'**"
        
        response_statement = Statement(text=respuesta)
        response_statement.confidence = 0.9
        return response_statement

    def get_referencias_apa(self, categoria=None):
        """
        Método auxiliar para obtener referencias en formato APA
        """
        referencias = []
        
        if categoria == 'hitos' or categoria is None:
            for ano, datos in self.hitos_ia.items():
                if len(ano) == 4:
                    ref = f"{datos['autores'][0]}, {ano}. {datos['referencia']}"
                    referencias.append(ref)
        
        if categoria == 'conceptos' or categoria is None:
            for concepto, datos in self.conceptos_clave.items():
                referencias.append(datos['referencia'])
        
        if categoria == 'aplicaciones' or categoria is None:
            for app, datos in self.aplicaciones_actuales.items():
                referencias.append(datos['referencia'])
        
        return sorted(list(set(referencias)))[:10]  # Top 10 referencias
# AI Text Analyzer

Aplicación de análisis de texto con inteligencia artificial, construida con Python, Streamlit y la API de Claude (Anthropic).

## Tech Stack

- **Python 3.11+**
- **Streamlit** — interfaz web interactiva
- **Anthropic SDK** — integración con Claude AI
- **Claude Haiku** — modelo de IA rápido y eficiente

## Funcionalidades

| Modo | Descripción |
|------|-------------|
| 📝 Resumen | Resume texto largo en 3-5 oraciones |
| 😊 Sentimiento | Detecta si el tono es positivo, negativo o neutro |
| 🔑 Palabras clave | Extrae los términos más relevantes |
| ✍️ Mejorar redacción | Reescribe el texto con mejor estilo |
| 🌐 Traducir al inglés | Traducción natural al inglés |
| ❓ Preguntas de comprensión | Genera 5 preguntas con respuestas |
| 🐛 Revisar código | Detecta bugs y sugiere mejoras |

## Instalación

```bash
git clone https://github.com/ulietellez21/ai-text-analyzer.git
cd ai-text-analyzer
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # agrega tu API key
streamlit run app.py
```

## API Key

Necesitas una API Key de [Anthropic](https://console.anthropic.com/). Puedes:
- Agregarla en el archivo `.env`
- O ingresarla directamente en el panel lateral de la app

---

Desarrollado por **Ulises Téllez Landón**

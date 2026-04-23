import streamlit as st
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Text Analyzer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main { padding-top: 2rem; }
    .stTextArea textarea { font-size: 15px; }
    .result-box { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 1.25rem; margin-top: 0.75rem; }
    .metric-card { background: white; border: 1px solid #e2e8f0; border-radius: 10px; padding: 1rem; text-align: center; }
</style>
""", unsafe_allow_html=True)

ANALYSIS_MODES = {
    "📝 Resumen": "Haz un resumen conciso y claro del siguiente texto en 3-5 oraciones. Preserva las ideas principales.",
    "😊 Sentimiento": "Analiza el sentimiento del siguiente texto. Indica si es positivo, negativo o neutro, explica por qué y da un porcentaje de confianza. Sé específico.",
    "🔑 Palabras clave": "Extrae las 8-10 palabras clave o frases más importantes del siguiente texto. Preséntala como lista y explica brevemente la relevancia de cada una.",
    "✍️ Mejorar redacción": "Mejora la redacción del siguiente texto: hazlo más claro, profesional y fluido. Mantén el significado original. Presenta la versión mejorada y explica los cambios principales.",
    "🌐 Traducir al inglés": "Traduce el siguiente texto al inglés de forma natural y precisa, preservando el tono y registro del original.",
    "❓ Preguntas de comprensión": "Genera 5 preguntas de comprensión sobre el siguiente texto, con sus respectivas respuestas basadas en el contenido.",
    "🐛 Revisar código": "Eres un experto en programación. Revisa el siguiente código: identifica bugs, sugiere mejoras de rendimiento, legibilidad y buenas prácticas. Sé específico con líneas y correcciones.",
}

def get_client() -> anthropic.Anthropic | None:
    api_key = os.getenv("ANTHROPIC_API_KEY") or st.session_state.get("api_key", "")
    if not api_key:
        return None
    return anthropic.Anthropic(api_key=api_key)

def analyze(text: str, mode: str, client: anthropic.Anthropic) -> str:
    prompt = ANALYSIS_MODES[mode]
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=[{"role": "user", "content": f"{prompt}\n\n---\n\n{text}"}],
    )
    return message.content[0].text

with st.sidebar:
    st.title("🧠 AI Text Analyzer")
    st.caption("Powered by Claude AI · Anthropic")
    st.divider()

    if not os.getenv("ANTHROPIC_API_KEY"):
        st.subheader("🔑 API Key")
        api_key_input = st.text_input("Anthropic API Key", type="password", placeholder="sk-ant-...")
        if api_key_input:
            st.session_state["api_key"] = api_key_input
        st.caption("Tu clave se usa solo en esta sesión y nunca se almacena.")
        st.divider()

    st.subheader("⚙️ Modo de análisis")
    mode = st.radio("Selecciona qué hacer con el texto:", list(ANALYSIS_MODES.keys()), label_visibility="collapsed")

    st.divider()
    st.subheader("📊 Estadísticas")
    placeholder_stats = st.empty()

st.title("AI Text Analyzer")
st.caption("Analiza, resume, mejora y traduce texto con inteligencia artificial.")

text_input = st.text_area(
    "Ingresa tu texto aquí:",
    height=220,
    placeholder="Pega aquí el texto que quieres analizar...",
    label_visibility="collapsed",
)

words = len(text_input.split()) if text_input.strip() else 0
chars = len(text_input)
with placeholder_stats:
    col1, col2 = st.columns(2)
    col1.metric("Palabras", words)
    col2.metric("Caracteres", chars)

col_btn, col_clear = st.columns([3, 1])
with col_btn:
    analyze_btn = st.button(f"Analizar con {mode}", type="primary", use_container_width=True, disabled=not text_input.strip())
with col_clear:
    if st.button("Limpiar", use_container_width=True):
        st.rerun()

if analyze_btn:
    if not text_input.strip():
        st.warning("Por favor ingresa algún texto.")
    else:
        client = get_client()
        if not client:
            st.error("⚠️ Se requiere una API Key de Anthropic. Agrégala en el panel lateral.")
        else:
            with st.spinner(f"Analizando con Claude AI..."):
                try:
                    result = analyze(text_input, mode, client)
                    st.success("✅ Análisis completado")
                    st.subheader(f"Resultado — {mode}")
                    st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
                    st.download_button(
                        "⬇️ Descargar resultado",
                        data=result,
                        file_name=f"analisis_{mode.split()[1].lower()}.txt",
                        mime="text/plain",
                    )
                except anthropic.AuthenticationError:
                    st.error("❌ API Key inválida. Verifica tu clave de Anthropic.")
                except Exception as e:
                    st.error(f"❌ Error: {e}")

with st.expander("ℹ️ ¿Cómo usar esta app?"):
    st.markdown("""
    1. **Agrega tu API Key** de Anthropic en el panel lateral (si no está en `.env`)
    2. **Pega el texto** que quieres analizar en el campo principal
    3. **Selecciona el modo** de análisis: resumen, sentimiento, palabras clave, etc.
    4. Haz clic en **Analizar** y espera el resultado
    5. Puedes **descargar** el resultado como archivo de texto

    > Esta app usa el modelo **Claude Haiku** de Anthropic para velocidad y eficiencia.
    """)

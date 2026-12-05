import os
from dotenv import load_dotenv
import streamlit as st
from google import genai
from google.genai import types

load_dotenv()
st.set_page_config(page_title="Scan Agro IA", page_icon="🌱", layout="wide")
st.markdown("""
<style>
.stApp {background:linear-gradient(180deg,#f2fbf4 0%,#fff 55%);}
.hero {background:linear-gradient(120deg,#14532d,#2e8b57);padding:1.5rem;border-radius:18px;color:white}
.hero h1 {color:white;margin:0}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🌱 SCAN AGRO IA</h1><p>Escanea tu cultivo · Detecta señales · Recibe orientación</p></div>', unsafe_allow_html=True)
st.write("Herramienta orientativa de revisión de cultivos por fotografía. No sustituye el diagnóstico de un técnico agrónomo.")
with st.sidebar:
    st.header("Configuración")
    api_key=st.text_input("Clave API de Gemini",type="password",value=os.getenv("GEMINI_API_KEY",""))
    st.caption("No compartas tu clave API.")
crop=st.selectbox("Cultivo",["Papa","Quinua","Haba","Otro cultivo"])
if crop=="Otro cultivo":
    crop=st.text_input("Nombre del cultivo",placeholder="Ej. cebada, oca, trigo")
photo=st.file_uploader("Sube una foto clara de la planta u hoja",type=["jpg","jpeg","png"])
if photo:
    st.image(photo,caption="Foto para análisis",use_container_width=True)
    if st.button("🔍 Analizar mi cultivo",type="primary",use_container_width=True):
        if not api_key.strip():
            st.error("Ingresa tu clave API en el panel Configuración.")
        elif not crop.strip():
            st.warning("Indica el cultivo.")
        else:
            try:
                client=genai.Client(api_key=api_key.strip())
                prompt=f"""Revisa esta foto del cultivo {crop} para un agricultor peruano. Responde en español sencillo.
Incluye: (1) observaciones visibles; (2) estado aparente: sano, señales de alerta o foto insuficiente;
(3) problemas posibles y confianza estimada; (4) causas posibles, sin asegurar; (5) recomendaciones de cuidado y prevención de bajo riesgo;
(6) qué observar los siguientes días; (7) cuándo consultar a un técnico agrónomo.
Distingue claramente lo que observas de tus hipótesis. No sugieras dosis ni mezclas de pesticidas.
Si no se puede identificar, dilo con claridad."""
                with st.spinner("Analizando la foto..."):
                    response=client.models.generate_content(
                        model="gemini-3.8-flash",
                        contents=[prompt,types.Part.from_bytes(data=photo.getvalue(),mime_type=photo.type)]
                    )
                st.subheader("Resultado del análisis")
                st.markdown(response.text or "No se recibió texto de respuesta.")
                st.info("Este resultado es orientativo; confirma con un técnico antes de aplicar tratamientos.")
            except Exception as e:
                st.error("Falló el análisis. Verifica conexión, clave API y disponibilidad del modelo.")
                st.code(str(e))
st.divider()
st.subheader("Consejos para tomar la foto")
st.write("• Enfoca la hoja o zona afectada. • Evita sombras fuertes. • Toma una foto nítida. • Si puedes, añade otra de la planta completa.")
st.caption("Prototipo académico Scan Agro IA.")

# Scan Agro IA

Aplicación web académica hecha con Streamlit y Gemini.

## Publicar gratis con Streamlit Community Cloud

1. Crea una cuenta en GitHub y entra en https://github.com.
2. Crea un repositorio nuevo llamado `scan-agro-ia`.
3. Sube a ese repositorio estos tres archivos: `app.py`, `requirements.txt` y `.gitignore`.
4. Entra en https://share.streamlit.io/ e inicia sesión con GitHub.
5. Selecciona **Create app** y el repositorio `scan-agro-ia`.
6. En **Main file path**, escribe `app.py`; luego selecciona **Deploy**.
7. Cuando termine, Streamlit mostrará una dirección pública `https://....streamlit.app`.

## Uso de Gemini

La aplicación solicita la clave API de Gemini en el panel lateral. Cada persona que use el análisis con IA debe introducir una clave propia. No subas claves API al repositorio, ni las guardes en `app.py`, `.env` o archivos públicos.

## Importante

- La URL pública permite que otras personas accedan a la aplicación.
- La publicación del código en un repositorio público permite que cualquiera vea y copie el código.
- Si quieres mantener el código privado, crea un repositorio privado y comprueba que tu cuenta de Streamlit Community Cloud permita conectarlo.
- El análisis requiere conexión a internet y una clave válida de Gemini.
- El resultado es orientativo y no reemplaza el diagnóstico de un técnico agrónomo.

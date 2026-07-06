"""
Auditor ATS — Prototipo de script suelto (versión Gemini Flash)
Compara un CV contra una oferta laboral y devuelve gap analysis.

Por qué Gemini: tiene capa gratuita real (sin tarjeta de crédito),
alcanza y sobra para esta tarea.

Uso:
    1. Conseguí tu API key gratis en https://aistudio.google.com/apikey
    2. Configurala como variable de entorno GEMINI_API_KEY
    3. Pegá tu CV y la oferta en las variables CV_TEXTO y OFERTA_TEXTO abajo
    4. Corré: python auditor_ats.py
"""

import os
import google.generativeai as genai

MODELO = "gemini-2.0-flash"  # gratis, rápido, alcanza para esta tarea


def construir_prompt(cv_texto: str, oferta_texto: str) -> str:
    return f"""Sos un experto en reclutamiento y sistemas ATS (Applicant Tracking System).
Tu tarea es comparar un CV contra una oferta laboral y dar un análisis honesto y accionable.

CV DEL CANDIDATO:
{cv_texto}

OFERTA LABORAL:
{oferta_texto}

Devolvé tu análisis en este formato exacto:

1. PALABRAS CLAVE AUSENTES
Listá las palabras clave o tecnologías que pide la oferta y que NO aparecen en el CV.
Si sospechás que el candidato podría tenerlas pero no las mencionó, indicalo como sugerencia,
nunca las agregues vos como si ya estuvieran.

2. LOGROS REESCRITOS CON IMPACTO
Tomá hasta 3 frases del CV que describan tareas de forma plana (sin métrica) y reescribilas
mostrando impacto. Si no hay forma honesta de estimar una métrica, decilo explícitamente
en vez de inventar un número.

3. PORCENTAJE DE MATCH ESTIMADO
Un número aproximado (no una ciencia exacta) con una justificación breve de 2-3 líneas.

4. RIESGOS Y ADVERTENCIAS
Si el CV parece flojo para esta oferta, decilo directamente. No inventes experiencia
que el candidato no mencionó. Sé honesto aunque el mensaje no sea el que el usuario
quiere escuchar.

Restricciones:
- No inventes datos que no estén en el CV o la oferta.
- No uses relleno motivacional genérico ("¡vos podés!"). Sé concreto y útil.
"""


def analizar_cv(cv_texto: str, oferta_texto: str) -> str:
    genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
    modelo = genai.GenerativeModel(MODELO)

    prompt = construir_prompt(cv_texto, oferta_texto)
    respuesta = modelo.generate_content(prompt)

    return respuesta.text


if __name__ == "__main__":
    # --- DATOS DE PRUEBA (reemplazar por texto real al testear) ---
    CV_TEXTO = """
    Juan Pérez
    Analista de datos con 3 años de experiencia.
    - Hacía reportes en Excel para el área comercial.
    - Trabajé con bases de datos SQL para extraer información.
    - Uso de Python para automatizar tareas repetitivas.
    """

    OFERTA_TEXTO = """
    Buscamos Data Analyst Semi Senior.
    Requisitos:
    - Experiencia con SQL y Python.
    - Conocimientos de Power BI o Tableau.
    - Experiencia en pipelines de datos (Airflow es un plus).
    - Buena comunicación con áreas de negocio.
    """
    # ----------------------------------------------------------------

    if not os.environ.get("GEMINI_API_KEY"):
        print("⚠️  Falta configurar la variable de entorno GEMINI_API_KEY")
        print("   Conseguila gratis en: https://aistudio.google.com/apikey")
    else:
        resultado = analizar_cv(CV_TEXTO, OFERTA_TEXTO)
        print(resultado)

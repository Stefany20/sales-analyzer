# app_ventas_final.py
# VERSIÓN FINAL - TODO FUNCIONA CORRECTAMENTE

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# ============================================================================
# CONFIGURACIÓN
# ============================================================================
st.set_page_config(
    page_title="Analizador de Ventas | Stefany",
    page_icon="📊",
    layout="wide"
)

# ============================================================================
# CSS MEJORADO
# ============================================================================
st.markdown("""
<style>
    /* Estilos generales */
    .st-emotion-cache-1y4p8pa {
        padding: 1rem;
    }
    
    /* Header personalizado */
    .header-custom {
        background: linear-gradient(135deg, #4F46E5, #7C3AED);
        padding: 40px 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(79, 70, 229, 0.2);
    }
    
    /* Tarjeta de plan */
    .card-plan {
        background: white;
        border-radius: 12px;
        padding: 30px;
        margin: 20px auto;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
        border: 2px solid #E5E7EB;
        max-width: 500px;
    }
    
    .price-large {
        font-size: 3rem;
        font-weight: 800;
        color: #4F46E5;
        text-align: center;
        margin: 10px 0;
    }
    
    /* Botones */
    .stButton > button {
        background: linear-gradient(135deg, #4F46E5, #7C3AED) !important;
        color: white !important;
        border: none !important;
        padding: 12px 30px !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# HEADER
# ============================================================================
st.markdown("""
<div class="header-custom">
    <h1 style="font-size: 2.8rem; font-weight: 800; margin-bottom: 10px;">
        📊 Analizador de Ventas Inteligente
    </h1>
    <p style="font-size: 1.2rem; opacity: 0.9;">
        Sube tu archivo y obtén análisis profesionales al instante
    </p>
    <div style="font-size: 1rem; background: rgba(255,255,255,0.2); 
                padding: 10px 20px; border-radius: 20px; display: inline-block;">
        🚀 Sin conocimientos técnicos necesarios
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# PLAN DE PAGO - VERSIÓN SIMPLE Y FUNCIONAL
# ============================================================================
st.subheader("💎 Tu Plan de Acceso")

# Usamos columnas para centrar
col_left, col_center, col_right = st.columns([1, 2, 1])

with col_center:
    # Tarjeta del plan - SIN HTML COMPLEJO
    st.markdown("""
    <div class="card-plan">
        <div style="text-align: center;">
            <span style="background: #10B981; color: white; padding: 6px 15px; 
                        border-radius: 20px; font-size: 0.9rem; font-weight: bold;">
                🔥 MÁS POPULAR
            </span>
            <h2 style="color: #374151; margin: 15px 0;">Plan Completo</h2>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # PRECIO GRANDE
    st.markdown('<p class="price-large">$12 USD</p>', unsafe_allow_html=True)
    
    # Duración
    st.markdown("<p style='text-align: center; color: #6B7280;'>Acceso por 4 meses • Pago único</p>", 
                unsafe_allow_html=True)
    
    st.markdown("---")
    
    # BENEFICIOS usando markdown de Streamlit (esto SÍ funciona)
    st.markdown("#### ✅ **Todo lo que incluye:**")
    
    # Lista de beneficios en markdown simple
    beneficios = """
    - **Análisis completo de ventas** - Dashboard automático
    - **Gráficos profesionales** - Visualizaciones listas para presentar
    - **Reportes PDF descargables** - Exporta tus resultados
    - **Soporte por email prioritario** - Respuesta en 24h
    - **Video-tutorial paso a paso** - Aprende a sacar el máximo provecho
    - **Plantillas Excel premium** - Para organizar tus datos
    """
    
    st.markdown(beneficios)
    
    st.markdown("---")
    
    # Botón de compra
    if st.button("🎯 **COMPRAR ACCESO POR $12 USD**", 
                 key="comprar_plan", 
                 use_container_width=True,
                 type="primary"):
        st.success("""
        ### ¡Perfecto! Para completar tu compra:
        
        1. **Visita:** https://ko-fi.com/tu-pagina
        2. **Selecciona:** "Plan Completo - $12 USD"
        3. **Recibirás:** Tu clave de acceso por email en minutos
        
        📧 **¿Preguntas?** stefany.data.analyst@gmail.com
        """)

# ============================================================================
# SECCIÓN DE PRUEBA
# ============================================================================
st.markdown("---")
st.subheader("🎯 Prueba el Analizador Gratis")

tab1, tab2 = st.tabs(["📁 **Subir tu archivo**", "✨ **Ver demo**"])

with tab1:
    uploaded_file = st.file_uploader(
        "Selecciona tu archivo CSV o Excel",
        type=['csv', 'xlsx', 'xls']
    )
    
    if uploaded_file:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.success(f"✅ Archivo cargado: {uploaded_file.name}")
            
            # Mostrar datos
            st.dataframe(df.head(), use_container_width=True)
            
            # Métricas simples
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Registros", len(df))
            with col2:
                st.metric("Columnas", len(df.columns))
                
        except Exception as e:
            st.error(f"Error: {str(e)}")

with tab2:
    # Datos de ejemplo
    data = pd.DataFrame({
        'Mes': ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo'],
        'Ventas': [15000, 18000, 22000, 19000, 25000],
        'Producto': ['Laptop', 'Smartphone', 'Tablet', 'Monitor', 'Auriculares']
    })
    
    st.dataframe(data)
    
    # Gráfico de ejemplo
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(data['Mes'], data['Ventas'], color=['#4F46E5', '#7C3AED', '#8B5CF6', '#A78BFA', '#C4B5FD'])
    ax.set_title('Ventas Mensuales - Ejemplo')
    ax.set_ylabel('Ventas ($)')
    st.pyplot(fig)

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6B7280; padding: 20px;">
    <p><strong>📊 Analizador de Ventas</strong></p>
    <p>Desarrollado por Stefany • Data Analyst</p>
    <p>📧 stefany.data.analyst@gmail.com</p>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown("### 👋 ¡Hola! Soy Stefany")
    st.markdown("""
    Data Analyst de Venezuela.
    
    **📍 Valencia, Venezuela**
    **🎓 Bootcamp Data Science**
    **💼 Creando herramientas útiles**
    """)
    
    st.markdown("---")
    st.markdown("### 💬 Contacto")
    st.markdown("""
    **Email:** stefany.data.analyst@gmail.com
    **GitHub:** github.com/Stefany20
    
    ⏰ Respuesta en 24-48 horas
    """)
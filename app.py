import streamlit as st
import pandas as pd

# 1. Configuración de la interfaz Premium Dark
st.set_page_config(
    page_title="StockIntel Pro - SaaS Panel",
    page_icon="⚡",
    layout="wide"
)

# Estilo Ultra-Minimalista Premium Dark
st.markdown("""
    <style>
    .stApp { background-color: #0A0B0D; color: #E2E8F0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
    h1, h2, h3, h4 { color: #FFFFFF; font-weight: 600; letter-spacing: -0.5px; }
    .stFileUploader { background-color: #14161A; border: 1px solid #242933; border-radius: 8px; padding: 15px; }
    .stDataFrame { background-color: #14161A; border: 1px solid #242933; border-radius: 6px; }
    .stButton>button { background-color: #14161A; color: #66FCF1; border: 1px solid #242933; border-radius: 5px; padding: 8px 20px; font-size: 14px; font-weight: bold; transition: all 0.2s; }
    .stButton>button:hover { background-color: #1F232B; border-color: #66FCF1; box-shadow: 0px 0px 8px rgba(102, 252, 241, 0.4); }
    .stTextInput>div>div>input { background-color: #14161A; color: #FFFFFF; border: 1px solid #242933; border-radius: 5px; }
    hr { border: 0; height: 1px; background: #242933; margin: 25px 0; }
    .metric-box { background-color: #14161A; border: 1px solid #242933; border-radius: 8px; padding: 15px; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# MÓDULO DE LOGIN DEL SAAS (SISTEMA DE PAGOS)
# ==========================================
def verificar_password():
    """Devuelve True si el usuario ingresó la contraseña correcta."""
    if "autenticado" not in st.session_state:
        st.session_state["autenticado"] = False

    if st.session_state["autenticado"]:
        return True

    # Pantalla de acceso restringido
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.center = st.markdown("<h2 style='text-align: center;'>🔒 SISTEMA RESTRINGIDO</h2>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #888;'>Ingresá tu clave de suscripción mensual para activar los módulos de auditoría.</p>", unsafe_allow_html=True)
        
        # Podés cambiar 'NicoSaaS2026' por la contraseña que quieras darle a tus clientes
        password_cliente = st.text_input("Clave de Licencia:", type="password")
        boton_ingresar = st.button("Activar Panel Pro")
        
        if boton_ingresar:
            if password_cliente == "NicoSaaS2026":
                st.session_state["autenticado"] = True
                st.rerun()
            else:
                st.error("❌ Clave de licencia inválida o vencida. Contactá al administrador del software.")
        
        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; font-size: 12px; color: #45A29E;'>Desarrollado por StockIntel Tech - Todos los derechos reservados.</p>", unsafe_allow_html=True)
    return False

# Si no pasa el login, frena la ejecución de la app acá
if verificar_password():

    # ==========================================
    # INTERFAZ PRINCIPAL DEL SOFTWARE DESBLOQUEADO
    # ==========================================
    st.title("⚡ STOCKINTEL PRO - CONTROL DE FALTANTES")
    st.write("Panel de auditoría comercial activo. Cargá el reporte del local para procesar stock e impacto financiero.")

    archivo_cargado = st.file_uploader("Arrastrá acá tu archivo Excel (.xlsx) o CSV", type=["csv", "xlsx"])

    if archivo_cargado is not None:
        try:
            if archivo_cargado.name.endswith('.csv'):
                df = pd.read_csv(archivo_cargado)
            else:
                df = pd.read_excel(archivo_cargado)
            
            df.columns = df.columns.str.strip()
            columnas_base = ['Producto', 'SKU', 'Stock']
            
            if not all(col in df.columns for col in columnas_base):
                st.error("⚠️ Estructura inválida. El archivo debe contener al menos las columnas: 'Producto', 'SKU' y 'Stock'.")
            else:
                df['Stock'] = pd.to_numeric(df['Stock'], errors='coerce').fillna(0)
                df['Costo'] = pd.to_numeric(df.get('Costo', 0), errors='coerce').fillna(0)
                df['Precio_Venta'] = pd.to_numeric(df.get('Precio_Venta', 0), errors='coerce').fillna(0)
                
                quiebres = df[df['Stock'] == 0]
                alertas = df[(df['Stock'] > 0) & (df['Stock'] <= 5)]
                
                # Panel de control de KPIs
                st.markdown("### 📊 Panel de Control General")
                total_articulos = len(df)
                total_quiebres = len(quiebres)
                porcentaje_quiebre = (total_quiebres / total_articulos * 100) if total_articulos > 0 else 0
                costo_reposicion_total = (quiebres['Costo'] * 10).sum()
                
                m1, m2, m3, m4 = st.columns(4)
                with m1:
                    st.markdown(f'<div class="metric-box"><h4>Total Catálogo</h4><h2>{total_articulos} Items</h2></div>', unsafe_allow_html=True)
                with m2:
                    st.markdown(f'<div class="metric-box"><h4 style="color:#FF4B4B;">Productos en 0</h4><h2>{total_quiebres} Items</h2></div>', unsafe_allow_html=True)
                with m3:
                    st.markdown(f'<div class="metric-box"><h4 style="color:#FFA500;">Tasa de Quiebre</h4><h2>{porcentaje_quiebre:.1f}%</h2></div>', unsafe_allow_html=True)
                with m4:
                    st.markdown(f'<div class="metric-box"><h4 style="color:#66FCF1;">Inversión Reposición</h4><h2>${costo_reposicion_total:,.2f}</h2></div>', unsafe_allow_html=True)
                
                st.markdown("<hr>", unsafe_allow_html=True)
                
                col_left, col_right = st.columns(2)
                with col_left:
                    st.markdown("### 🛑 Productos Agotados (Stock = 0)")
                    if not quiebres.empty:
                        q_render = quiebres.copy()
                        if 'Costo' in df.columns and q_render['Costo'].sum() > 0:
                            q_render['Inversión Requerida (Lote x10)'] = q_render['Costo'] * 10
                        st.dataframe(q_render, use_container_width=True)
                    else:
                        st.success("Impecable. No se detectaron quiebres de mercadería.")
                        
                with col_right:
                    st.markdown("### ⚠️ Alerta Crítica (Stock de 1 a 5)")
                    if not alertas.empty:
                        st.dataframe(alertas[['SKU', 'Producto', 'Stock']], use_container_width=True)
                    else:
                        st.success("Niveles de reserva seguros.")
                        
                st.markdown("<hr>", unsafe_allow_html=True)
                
                st.markdown("### 📥 Generador Automático de Órdenes de Pedido")
                reporte_final = pd.concat([quiebres, alertas]).sort_values(by='Stock')
                
                if not reporte_final.empty:
                    st.dataframe(reporte_final, use_container_width=True)
                    @st.cache_data
                    def preparar_descarga(dataframe_pedidos): return dataframe_pedidos.to_csv(index=False).encode('utf-8')
                    csv_archivo = preparar_descarga(reporte_final)
                    st.download_button(label="📦 DESCARGAR LISTADO DE PEDIDO (.CSV)", data=csv_archivo, file_name='orden_reposicion.csv', mime='text/csv')
        except Exception as e:
            st.error(f"Error crítico en el procesador de datos: {e}")
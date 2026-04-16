import streamlit as st
from streamlit_drawable_canvas import st_canvas

# ─── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🎨 Tablero de Dibujo",
    page_icon="✏️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Schoolbell&family=Caveat:wght@400;600;700&display=swap');

:root {
    --yellow:  #FFE14D;
    --pink:    #FF6FB8;
    --blue:    #5BC8F5;
    --green:   #7EE8A2;
    --purple:  #C77DFF;
    --orange:  #FFA552;
    --bg:      #FFFDF0;
    --ink:     #1e1e2e;
}

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: var(--bg) !important;
    background-image:
        linear-gradient(#b8d8f8 1px, transparent 1px),
        linear-gradient(90deg, #b8d8f8 1px, transparent 1px);
    background-size: 30px 30px;
    font-family: 'Caveat', cursive !important;
    color: var(--ink) !important;
}

[data-testid="stSidebar"] {
    background-color: #fff9d6 !important;
    border-right: 4px dashed var(--ink) !important;
}
[data-testid="stSidebar"] * {
    font-family: 'Caveat', cursive !important;
    color: var(--ink) !important;
}

h1 {
    font-family: 'Schoolbell', cursive !important;
    font-size: 3rem !important;
    text-align: center !important;
    color: var(--ink) !important;
    text-shadow: 4px 4px 0px var(--yellow), 7px 7px 0px var(--pink);
    letter-spacing: 2px;
    margin-bottom: 0.2rem !important;
}

h2, h3 { font-family: 'Schoolbell', cursive !important; }

label, p, span, div {
    font-family: 'Caveat', cursive !important;
    font-size: 1.05rem !important;
}

[data-testid="stSelectbox"] > div > div {
    border: 2px solid var(--ink) !important;
    border-radius: 12px !important;
    background: white !important;
    box-shadow: 3px 3px 0px var(--ink) !important;
}

[data-testid="stSlider"] > div > div > div {
    background: var(--green) !important;
}

[data-testid="stColorPicker"] > div {
    border: 2px solid var(--ink) !important;
    border-radius: 12px !important;
    padding: 6px !important;
    background: white !important;
    box-shadow: 3px 3px 0px var(--ink) !important;
}

hr {
    border: none !important;
    border-top: 3px dashed var(--ink) !important;
    margin: 12px 0 !important;
    opacity: 0.3 !important;
}

.canvas-wrapper {
    background: white;
    border: 4px solid var(--ink);
    border-radius: 20px;
    box-shadow: 8px 8px 0px var(--ink);
    padding: 14px;
    display: inline-block;
}

.tool-badge {
    display: inline-block;
    background: var(--purple);
    color: var(--ink);
    font-family: 'Schoolbell', cursive;
    font-size: 1.1rem;
    padding: 4px 16px;
    border-radius: 30px;
    border: 2px solid var(--ink);
    box-shadow: 3px 3px 0px var(--ink);
}

.page-sub {
    font-family: 'Caveat', cursive;
    font-size: 1.25rem;
    text-align: center;
    background: var(--yellow);
    border: 2px solid var(--ink);
    border-radius: 12px;
    padding: 6px 20px;
    display: inline-block;
    box-shadow: 4px 4px 0px var(--ink);
    transform: rotate(-1deg);
    margin-bottom: 16px;
}

.sidebar-section {
    background: white;
    border: 2px solid var(--ink);
    border-radius: 14px;
    padding: 10px 14px;
    margin-bottom: 14px;
    box-shadow: 4px 4px 0px var(--ink);
}
</style>
""", unsafe_allow_html=True)

TOOL_EMOJI = {
    "freedraw":  "✏️ Lápiz libre",
    "line":      "📏 Línea",
    "rect":      "🟥 Rectángulo",
    "circle":    "⭕ Círculo",
    "transform": "🔄 Transformar",
    "polygon":   "🔷 Polígono",
    "point":     "🔵 Punto",
}

# ─── Header ─────────────────────────────────────────────────────────────────────
_, col_title, _ = st.columns([1, 5, 1])
with col_title:
    st.markdown("# 🎨 ¡Mi Tablero de Dibujo! ✏️")
    st.markdown(
        '<div style="text-align:center">'
        '<span class="page-sub">🖌️ Dibuja lo que quieras — ¡el lienzo es tuyo!</span>'
        '</div>',
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ─── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🛠️ Herramientas")

    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown("**📐 Tamaño del tablero**")
    canvas_width  = st.slider("↔️ Ancho", 300, 800, 600, 50)
    canvas_height = st.slider("↕️ Alto",  200, 700, 450, 50)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown("**🖊️ Modo de dibujo**")
    drawing_mode = st.selectbox(
        "Herramienta:",
        list(TOOL_EMOJI.keys()),
        format_func=lambda x: TOOL_EMOJI[x],
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown("**✏️ Trazo**")
    stroke_width = st.slider("Grosor del trazo", 1, 40, 15)
    stroke_color = st.color_picker("🎨 Color del trazo", "#FFFFFF")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown("**🖼️ Fondo**")
    bg_color = st.color_picker("Color de fondo", "#1a1a2e")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(
        f'<div style="text-align:center; margin-bottom:8px">'
        f'<span class="tool-badge">Usando: {TOOL_EMOJI[drawing_mode]}</span>'
        f'</div>'
        f'<div style="text-align:center; font-size:0.95rem; color:#666;">'
        f'Tablero {canvas_width}×{canvas_height}px · Grosor {stroke_width}px'
        f'</div>',
        unsafe_allow_html=True,
    )

# ─── Canvas ─────────────────────────────────────────────────────────────────────
_, col_canvas, _ = st.columns([0.5, 9, 0.5])
with col_canvas:
    st.markdown('<div class="canvas-wrapper">', unsafe_allow_html=True)
    canvas_result = st_canvas(
        fill_color="rgba(255, 165, 0, 0.3)",
        stroke_width=stroke_width,
        stroke_color=stroke_color,
        background_color=bg_color,
        height=canvas_height,
        width=canvas_width,
        drawing_mode=drawing_mode,
        key=f"canvas_{canvas_width}_{canvas_height}",
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
_, col_hint, _ = st.columns([1, 4, 1])
with col_hint:
    st.markdown(
        '<div style="text-align:center; font-family: Caveat, cursive; '
        'font-size:1.1rem; color:#888;">'
        '🌟 Cambia las herramientas en el panel izquierdo · ¡Diviértete creando! 🌈'
        '</div>',
        unsafe_allow_html=True,
    )

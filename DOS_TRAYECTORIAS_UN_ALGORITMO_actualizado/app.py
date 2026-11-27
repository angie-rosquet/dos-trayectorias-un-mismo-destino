from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / 'assets'

# ============================================================
# DOS TRAYECTORIAS, UN MISMO ALGORITMO
# Prototipo de scrollytelling profesional
# ============================================================

st.set_page_config(
    page_title="Dos trayectorias, un mismo algoritmo",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Datos editables ----------
TEAM = {
    "Angie": {
        "full_name": "Angie Rosquet",
        "role": "Estudiante de Ciencia de Datos",
        "start_year": 2024,
        "intro": (
            "Mi camino en Ciencia de Datos no ha sido una línea recta. "
            "El primer año me enseñó a volver a empezar; el segundo, a "
            "reconocer cuánto podía construir con las herramientas que iba aprendiendo."
        ),
        "focus": "Análisis de datos e inteligencia artificial",
        "tools": ["Python", "Pandas", "Streamlit", "Plotly", "Matplotlib", "R"],
        "skill_links": {
            "Python": "https://github.com/angie-rosquet/PROYECTEO-PRO-ICD",
            "Pandas": "https://github.com/angie-rosquet/analisis_literatura",
            "Streamlit": "https://github.com/angie-rosquet/PROYECTEO-PRO-ICD",
            "Plotly": "https://github.com/angie-rosquet/analisis_literatura",
            "Matplotlib": "https://github.com/angie-rosquet/analisis_literatura",
            "R": "https://github.com/angie-rosquet/analisis_literatura",
        },
        "courses": [
            "Análisis Matemático I",
            "Análisis Matemático II",
            "Álgebra Lineal",
            "Programación I",
            "Programación II",
            "Lógica",
            "Métodos Numéricos",
            "Análisis Exploratorio de Datos",
            "Comunicación",
            "Introducción a la Ciencia de Datos",
        ],
        "milestones": [
            ("2024", "Inicio de la carrera", "Comienzo de los estudios de Ciencia de Datos en la Universidad de La Habana."),
            ("Primer año", "Aprender a recomenzar", "La repetición del año se convirtió en una etapa de aprendizaje y maduración."),
            ("Trabajo socialmente útil", "Colaboración con el corpus de Cecilia", "Apoyo en la recopilación de textos de sitios y medios cubanos para contribuir al corpus del proyecto."),
            ("Segundo año", "Más herramientas, nuevas preguntas", "Profundización en programación, análisis exploratorio y visualización de datos."),
        ],
        "projects": [
            {
                "name": "Análisis de literatura",
                "kind": "Proyecto en equipo",
                "description": "Trabajo académico de análisis de literatura desarrollado en Introducción a la Ciencia de Datos.",
                "url": "https://github.com/angie-rosquet/analisis_literatura",
                "tags": ["Python", "Análisis de datos", "Literatura"],
            },
            {
                "name": "Proyecto individual: restaurantes",
                "kind": "Proyecto individual",
                "description": "Proyecto individual realizado durante el aprendizaje inicial de la asignatura.",
                "url": "https://github.com/angie-rosquet/PROYECTEO-PRO-ICD",
                "tags": ["Python", "Proyecto académico"],
            },
        ],
        "photo": "assets/angie/angie_perfil.jpg",
        "school_photo": "assets/angie/angie_ipvce.jpg",
        "university_photo": "assets/angie/angie_universidad.jpg",
        "project_photo": "assets/angie/angie_proyectos.jpg",
    },
    "Henry": {
        "full_name": "Henry Reyes Beausoleil",
        "role": "Estudiante de Ciencia de Datos",
        "start_year": 2025,
        "intro": (
            "Mi trayectoria combina una base fuerte en Matemática, el trabajo "
            "en equipo y una curiosidad especial por encontrar aplicaciones de "
            "la Ciencia de Datos en el deporte."
        ),
        "focus": "Ciencia de Datos aplicada al deporte, especialmente al fútbol",
        "tools": ["Python", "SQL"],
        "skill_links": {
            "Python": "https://github.com/henryjr2026-code/proyecto_final_icd",
            "SQL": "https://github.com/mariamparra05/aqualife-proyecto-final",
        },
        "courses": [
            "Análisis Matemático I",
            "Análisis Matemático II",
            "Álgebra Lineal",
            "Lógica",
            "Métodos Numéricos",
            "Análisis Exploratorio de Datos",
            "Introducción a la Ciencia de Datos",
        ],
        "milestones": [
            ("Preuniversitario", "Una base matemática", "Participación en concursos de Matemática y obtención de una plaza universitaria por resultados y aptitudes en esta área."),
            ("2025", "Inicio de Ciencia de Datos", "Incorporación a la carrera en la Universidad de La Habana."),
            ("Vida universitaria", "Aprender también fuera del aula", "Participación en actividades deportivas de la facultad y en su equipo de fútbol."),
            ("Actualidad", "Datos con mirada deportiva", "Interés en aplicar herramientas de análisis a preguntas relacionadas con el fútbol."),
        ],
        "projects": [
            {
                "name": "Proyecto final de Introducción a Ciencia de Datos",
                "kind": "Proyecto académico",
                "description": "Proyecto desarrollado como parte de la formación inicial en Ciencia de Datos.",
                "url": "https://github.com/henryjr2026-code/proyecto_final_icd",
                "tags": ["Python", "Ciencia de Datos"],
            },
        ],
        "photo": "assets/henry/henry_perfil.jpg",
        "school_photo": "assets/henry/henry_concursos.jpg",
        "university_photo": "assets/henry/henry_universidad.jpg",
        "project_photo": "assets/henry/henry_proyecto.jpg",
    },
}


COURSE_DESCRIPTIONS = {
    "Análisis Matemático I": (
        "Introduce herramientas del cálculo, como funciones, límites, continuidad "
        "y derivadas. Sirve para describir cómo cambian las cantidades, estudiar "
        "tendencias y construir la base matemática de muchos modelos."
    ),
    "Análisis Matemático II": (
        "Profundiza en el cálculo, especialmente en la integral y sus aplicaciones "
        "(según el programa cursado). Estas ideas permiten acumular cantidades, "
        "calcular áreas y trabajar con modelos continuos."
    ),
    "Álgebra Lineal": (
        "Estudia vectores, matrices, sistemas de ecuaciones y transformaciones "
        "lineales. Es esencial para representar datos numéricos y comprender "
        "métodos usados en regresión, reducción de dimensión y aprendizaje automático."
    ),
    "Programación I": (
        "Desarrolla los fundamentos para expresar soluciones mediante algoritmos, "
        "variables, estructuras de control y funciones. Permite automatizar tareas "
        "y convertir un procedimiento en un programa ejecutable."
    ),
    "Programación II": (
        "Amplía la capacidad de construir programas, organizar código y resolver "
        "problemas de mayor complejidad. Es la base para desarrollar herramientas "
        "de análisis reproducibles y trabajar con datos de forma sistemática."
    ),
    "Lógica": (
        "Entrena el razonamiento formal, la construcción de argumentos y el análisis "
        "de condiciones. Ayuda a diseñar algoritmos correctos, detectar errores "
        "de razonamiento y justificar decisiones."
    ),
    "Métodos Numéricos": (
        "Estudia procedimientos aproximados para resolver problemas matemáticos "
        "que no siempre tienen una solución exacta sencilla. Se utiliza en cálculo "
        "computacional, optimización, simulación y tratamiento de errores numéricos."
    ),
    "Análisis Exploratorio de Datos": (
        "Enseña a conocer un conjunto de datos antes de modelarlo: resumir variables, "
        "detectar patrones, valores atípicos, relaciones y posibles problemas de "
        "calidad. Combina estadística descriptiva y visualización."
    ),
    "Comunicación": (
        "Fortalece la capacidad de organizar ideas y comunicar información con "
        "claridad. En Ciencia de Datos es importante para explicar métodos, "
        "interpretar resultados y presentar conclusiones a distintos públicos."
    ),
    "Introducción a la Ciencia de Datos": (
        "Presenta el flujo general de un proyecto de datos: formular preguntas, "
        "obtener y preparar información, explorarla, analizarla y comunicar "
        "hallazgos mediante herramientas computacionales."
    ),
}

PALETTE = {
    "forest": "#173F35",
    "green": "#286653",
    "sage": "#83A995",
    "pale": "#DCE8DC",
    "cream": "#F5F4ED",
    "ink": "#20332D",
    "muted": "#65766E",
}

# ---------- Estilo ----------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

    :root {{
        --forest: {PALETTE['forest']};
        --green: {PALETTE['green']};
        --sage: {PALETTE['sage']};
        --pale: {PALETTE['pale']};
        --cream: {PALETTE['cream']};
        --ink: {PALETTE['ink']};
        --muted: {PALETTE['muted']};
    }}
    html {{ scroll-behavior: smooth; }}
    .stApp {{ background: var(--cream); color: var(--ink); }}
    [data-testid="stHeader"] {{ background: rgba(245,244,237,0.88); }}
    .block-container {{ max-width: 1120px; padding-top: 1.4rem; padding-bottom: 5rem; }}
    h1, h2, h3 {{ color: var(--forest) !important; }}
    h1, h2 {{ font-family: 'Playfair Display', Georgia, serif !important; }}
    p, li, div {{ font-family: 'DM Sans', sans-serif; }}
    a {{ color: var(--green) !important; }}
    .eyebrow {{
        color: var(--green); text-transform: uppercase; letter-spacing: .17em;
        font-size: .74rem; font-weight: 700; margin-bottom: .8rem;
    }}
    .hero {{
        background: linear-gradient(125deg, #173F35 0%, #286653 68%, #83A995 100%);
        border-radius: 26px; padding: clamp(2rem, 6vw, 5rem);
        color: #fff; margin: .6rem 0 2.5rem 0; position: relative; overflow: hidden;
    }}
    .hero h1 {{ color: white !important; font-size: clamp(2.7rem, 6vw, 5.1rem); line-height: 1.02; margin: .4rem 0 1rem 0; }}
    .hero p {{ color: rgba(255,255,255,.88); font-size: 1.08rem; max-width: 680px; }}
    .hero .eyebrow {{ color: #DCE8DC; }}
    .hero-mark {{
        position:absolute; right:4%; bottom:-70px; font-size:15rem;
        color:rgba(255,255,255,.07); line-height:1; pointer-events:none;
    }}
    .section-kicker {{ color:var(--green); font-weight:700; letter-spacing:.14em; font-size:.72rem; text-transform:uppercase; }}
    .section-title {{ font-family:'Playfair Display',Georgia,serif; color:var(--forest); font-size:2.35rem; line-height:1.1; margin:.35rem 0 1rem; }}
    .lead {{ font-size:1.12rem; line-height:1.75; color:#43564D; max-width:850px; }}
    .soft-card {{
        background:#fff; border:1px solid #E3E9E1; border-radius:18px;
        padding:1.25rem 1.35rem; height:100%;
        box-shadow:0 8px 24px rgba(23,63,53,.045);
    }}
    .soft-card h3 {{ margin-top:.1rem; font-size:1.12rem; }}
    .tag {{
        display:inline-block; background:#E8F0E8; color:#245442;
        padding:.34rem .68rem; border-radius:999px; margin:.2rem .22rem .2rem 0;
        font-size:.78rem; font-weight:600;
    }}
    .timeline-year {{ color:var(--green); font-size:.78rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }}
    .timeline-line {{ border-left:2px solid #B7CCBC; margin-left:.35rem; padding:0 0 1.5rem 1.25rem; }}
    .timeline-dot {{ width:11px; height:11px; background:var(--green); border-radius:50%; margin-left:-1.68rem; margin-bottom:-.2rem; }}
    .quote {{
        border-left:4px solid var(--sage); padding:.7rem 1.2rem; color:#3E554A;
        font-family:'Playfair Display',Georgia,serif; font-size:1.35rem; line-height:1.5;
    }}
    .small-note {{ color:var(--muted); font-size:.82rem; }}
    .footer {{
        background:var(--forest); color:#F5F4ED; border-radius:22px;
        padding:2rem; margin-top:3rem;
    }}
    .footer h2 {{ color:#fff !important; }}
    div[data-testid="stButton"] button {{
        border-radius:999px; border:1px solid #B7CCBC; color:var(--forest);
        background:#fff; font-weight:600;
    }}
    div[data-testid="stButton"] button:hover {{
        border-color:var(--green); color:#fff; background:var(--green);
    }}
    div[data-testid="stSelectbox"] label, div[data-testid="stMultiSelect"] label {{
        color:var(--forest); font-weight:600;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

def section(kicker, title, intro=None, anchor=None):
    if anchor:
        st.markdown(f'<div id="{anchor}"></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if intro:
        st.markdown(f'<p class="lead">{intro}</p>', unsafe_allow_html=True)

def find_photo(path):
    """Encuentra la foto aunque cambie mayúsculas, extensión o ruta de ejecución."""
    requested = Path(path)
    candidates = [
        BASE_DIR / requested,
        ASSETS_DIR / requested.name,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate

    # Búsqueda flexible: assets/angie/ANGIE_PERFIL.PNG también será encontrada.
    stem = requested.stem.casefold()
    if ASSETS_DIR.exists():
        for candidate in ASSETS_DIR.rglob("*"):
            if candidate.is_file() and candidate.stem.casefold() == stem:
                if candidate.suffix.casefold() in {".jpg", ".jpeg", ".png", ".webp"}:
                    return candidate
    return None


def show_photo(path, caption=None, use_container_width=True):
    file = find_photo(path)
    if file:
        st.image(str(file), caption=caption, use_container_width=use_container_width)
    else:
        st.markdown(
            """
            <div style="background:linear-gradient(135deg,#DCE8DC,#EEF2E9);
                        border:1px dashed #A9BFAE;border-radius:18px;padding:2.2rem 1rem;
                        text-align:center;color:#286653;">
                <div style="font-size:2rem;">＋</div>
                <b>Fotografía pendiente</b><br>
                <span style="font-size:.8rem;">Comprueba el nombre y la carpeta assets.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

def tags(items):
    st.markdown("".join(f'<span class="tag">{item}</span>' for item in items), unsafe_allow_html=True)

# ---------- Navegación ----------
with st.sidebar:
    st.markdown("## 🌿 Dos trayectorias")
    st.caption("Una historia de formación, proyectos y futuro.")
    st.markdown("[01 · El comienzo](#el-comienzo)")
    st.markdown("[02 · Dos perfiles](#dos-perfiles)")
    st.markdown("[03 · El recorrido](#el-recorrido)")
    st.markdown("[04 · Lo que sabemos hacer](#lo-que-sabemos-hacer)")
    st.markdown("[05 · Proyectos](#proyectos)")
    st.markdown("[06 · Lo que viene](#lo-que-viene)")
    st.divider()
    st.caption("Prototipo académico · Visualización de Datos")
    with st.expander("Comprobar fotografías"):
        if ASSETS_DIR.exists():
            found = [str(p.relative_to(BASE_DIR)) for p in ASSETS_DIR.rglob("*") if p.is_file()]
            st.write("Archivos detectados:", found if found else "No hay archivos dentro de assets.")
        else:
            st.warning("No se encuentra la carpeta assets junto a app.py.")
        st.caption("La carpeta assets debe estar al mismo nivel que app.py.")

# ---------- Portada ----------
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Ciencia de Datos · Universidad de La Habana</div>
        <h1>Dos trayectorias,<br>un mismo algoritmo.</h1>
        <p>Dos formas de llegar a la Ciencia de Datos. Una historia compartida de
        aprendizaje, curiosidad y proyectos. Conócenos más allá del aula.</p>
        <div class="hero-mark">∑</div>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([1, 1, 1])
with c1:
    st.markdown("**ANGIE ROSQUET**")
    st.caption("Análisis de datos · Inteligencia artificial")
with c2:
    st.markdown("**HENRY REYES BEAUSOLEIL**")
    st.caption("Datos · Deporte · Fútbol")
with c3:
    st.markdown("**UNIVERSIDAD DE LA HABANA**")
    st.caption("Estudiantes de Ciencia de Datos")

st.markdown("---")

# ---------- Escena 1 ----------
section(
    "01 · El comienzo",
    "No hay una única forma de llegar hasta aquí",
    "Antes de los gráficos, los modelos y el código, hubo intereses distintos, "
    "decisiones y experiencias que fueron dando forma a nuestra relación con los datos.",
    "el-comienzo",
)
left, right = st.columns(2, gap="large")
with left:
    show_photo(TEAM["Angie"]["school_photo"], "Angie · etapa preuniversitaria")
    st.markdown("### De las ciencias a los datos")
    st.write(
        "Angie estudió en un IPVCE, un preuniversitario orientado a la formación "
        "en ciencias. Esa etapa fue parte del camino que la llevó a interesarse "
        "por una carrera donde las matemáticas, la programación y el análisis se encuentran."
    )
with right:
    show_photo(TEAM["Henry"]["school_photo"], "Henry · concursos de Matemática")
    st.markdown("### Una base construida con Matemática")
    st.write(
        "Henry participó en concursos de Matemática durante el preuniversitario. "
        "Su desempeño y aptitudes en esta área contribuyeron a que obtuviera una "
        "plaza universitaria para continuar su formación."
    )

st.markdown(
    '<div class="quote">“Los datos son el punto de encuentro entre lo que sabemos, '
    'lo que queremos entender y las preguntas que todavía no hemos hecho.”</div>',
    unsafe_allow_html=True,
)
st.write("")

# ---------- Escena 2 ----------
section(
    "02 · Dos perfiles",
    "Dos maneras de mirar el mismo campo",
    "La Ciencia de Datos es amplia: cada persona llega con herramientas, intereses "
    "y preguntas propias. Explora los perfiles para conocer qué mueve a cada uno.",
    "dos-perfiles",
)
profile_choice = st.radio(
    "Explora el equipo o un perfil individual",
    ["Ambos", "Angie", "Henry"],
    horizontal=True,
    label_visibility="collapsed",
)

if profile_choice == "Ambos":
    st.markdown("### Un equipo con fortalezas complementarias")
    st.write(
        "No somos dos perfiles aislados que coinciden en una página: somos un equipo "
        "que combina una orientación hacia el análisis y la inteligencia artificial "
        "con el interés por aplicar los datos al deporte. Compartimos formación en "
        "fundamentos matemáticos, programación y análisis, y aportamos experiencias "
        "e intereses distintos."
    )
    team_cols = st.columns(2, gap="large")
    with team_cols[0]:
        show_photo(TEAM["Angie"]["photo"], "Angie Rosquet")
        st.markdown("**Análisis de datos e inteligencia artificial**")
        tags(TEAM["Angie"]["tools"])
    with team_cols[1]:
        show_photo(TEAM["Henry"]["photo"], "Henry Reyes Beausoleil")
        st.markdown("**Datos aplicados al deporte y al fútbol**")
        tags(TEAM["Henry"]["tools"])
    st.markdown("#### ¿Qué aportamos como pareja de trabajo?")
    strengths = st.columns(3)
    with strengths[0]:
        st.markdown('<div class="soft-card"><h3>Base compartida</h3><p>Formación en matemáticas, lógica y análisis para abordar problemas desde fundamentos sólidos.</p></div>', unsafe_allow_html=True)
    with strengths[1]:
        st.markdown('<div class="soft-card"><h3>Perfiles complementarios</h3><p>Intereses distintos que amplían las preguntas que podemos investigar y las aplicaciones que podemos explorar.</p></div>', unsafe_allow_html=True)
    with strengths[2]:
        st.markdown('<div class="soft-card"><h3>Aprendizaje colaborativo</h3><p>Experiencias académicas y proyectos que nos permiten compartir ideas, revisar soluciones y aprender mutuamente.</p></div>', unsafe_allow_html=True)
    st.caption("La combinación de habilidades se presenta como una fortaleza potencial del equipo; no implica que ambos tengamos el mismo nivel en todas las herramientas.")
else:
    person = TEAM[profile_choice]
    p1, p2 = st.columns([0.9, 1.35], gap="large")
    with p1:
        show_photo(person["photo"], person["full_name"])
    with p2:
        st.markdown(f"### {person['full_name']}")
        st.caption(person["role"])
        st.write(person["intro"])
        st.markdown("**Área de interés**")
        st.write(person["focus"])
        st.markdown("**Herramientas**")
        tags(person["tools"])
        st.markdown("**Inicio de la carrera**")
        st.metric("Año de ingreso", person["start_year"])

# ---------- Escena 3 ----------
section(
    "03 · El recorrido",
    "El aprendizaje también tiene curvas",
    "Las trayectorias no son idénticas ni tienen que serlo. Esta línea temporal "
    "reúne algunos hitos que ayudan a entender cómo llegamos al punto en el que estamos.",
    "el-recorrido",
)
timeline_person = st.selectbox("Ver recorrido de", ["Ambos", "Angie", "Henry"], index=0)
timeline_rows = []
people = ["Angie", "Henry"] if timeline_person == "Ambos" else [timeline_person]
for name in people:
    for year, title, detail in TEAM[name]["milestones"]:
        timeline_rows.append({"Persona": name, "Momento": year, "Hito": title, "Detalle": detail})

for name in people:
    st.markdown(f"#### {TEAM[name]['full_name']}")
    for year, title, detail in TEAM[name]["milestones"]:
        st.markdown(
            f"""
            <div class="timeline-line">
                <div class="timeline-dot"></div>
                <div class="timeline-year">{year}</div>
                <div style="font-weight:700;color:#173F35;font-size:1.05rem;">{title}</div>
                <div style="color:#65766E;line-height:1.6;">{detail}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("#### ¿Cuándo comenzó cada trayectoria universitaria?")
start_df = pd.DataFrame([
    {"Estudiante": "Angie", "Año": 2024},
    {"Estudiante": "Henry", "Año": 2025},
])
fig_start = px.scatter(
    start_df, x="Año", y="Estudiante", color="Estudiante",
    text="Año", title="Año de inicio de la carrera",
    color_discrete_map={"Angie": PALETTE["green"], "Henry": PALETTE["sage"]},
)
fig_start.update_traces(marker=dict(size=20), textposition="top center")
fig_start.update_layout(
    height=260, showlegend=False, plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=10, r=20, t=55, b=10),
    xaxis=dict(dtick=1, title="Año", gridcolor="#E3E9E1"),
    yaxis=dict(title="", showgrid=False),
    font=dict(color=PALETTE["ink"]),
)
st.plotly_chart(fig_start, use_container_width=True)
st.caption("La visualización muestra únicamente el año de inicio conocido; no representa rendimiento ni compara calificaciones.")

# ---------- Escena 4 ----------
section(
    "04 · Lo que sabemos hacer",
    "Herramientas para convertir preguntas en respuestas",
    "Las herramientas no cuentan toda la historia, pero sí muestran parte del "
    "lenguaje técnico que estamos incorporando a nuestra formación.",
    "lo-que-sabemos-hacer",
)
skill_filter = st.radio(
    "Ver habilidades de",
    ["Ambos", "Angie", "Henry"],
    horizontal=True,
    key="skill_filter",
)
if skill_filter == "Ambos":
    st.markdown(
        "### Un conjunto de habilidades que se complementan"
    )
    st.write(
        "La fortaleza del equipo está en combinar herramientas de programación "
        "y análisis con experiencias diferentes. Pulsa cada herramienta para "
        "abrir un repositorio o proyecto relacionado con la evidencia de trabajo."
    )
    skill_people = ["Angie", "Henry"]
else:
    skill_people = [skill_filter]

for name in skill_people:
    st.markdown(f"#### {TEAM[name]['full_name']}")
    skill_cols = st.columns(3)
    for i, skill in enumerate(TEAM[name]["tools"]):
        with skill_cols[i % 3]:
            url = TEAM[name]["skill_links"][skill]
            st.markdown(
                f'<div class="soft-card"><div class="section-kicker">Habilidad técnica</div>'
                f'<h3>{skill}</h3><p>Consulta el repositorio relacionado con esta herramienta '
                f'o con proyectos donde se aplica.</p></div>',
                unsafe_allow_html=True,
            )
            st.link_button(f"Ver evidencia de {skill} ↗", url, use_container_width=True)

if skill_filter == "Ambos":
    st.markdown(
        '<div class="quote">Nuestro valor como equipo no está en saber exactamente '
        'lo mismo, sino en combinar una base común con intereses y herramientas '
        'que se amplían mutuamente.</div>',
        unsafe_allow_html=True,
    )

st.markdown("#### Asignaturas que forman nuestra base")
course_person = st.selectbox("Consultar asignaturas de", ["Angie", "Henry"], key="course_person")
courses = TEAM[course_person]["courses"]
selected_course = st.selectbox("Selecciona una asignatura", courses)
st.markdown(
    f'<div class="soft-card"><div class="section-kicker">{course_person} · Asignatura</div>'
    f'<h3>{selected_course}</h3>'
    f'<p>{COURSE_DESCRIPTIONS[selected_course]}</p></div>',
    unsafe_allow_html=True,
)

# ---------- Escena 5 ----------
section(
    "05 · Proyectos",
    "Lo aprendido toma forma cuando se construye",
    "Como equipo reunimos proyectos individuales y colaborativos: cada experiencia "
    "aporta una parte distinta de nuestro aprendizaje y muestra cómo convertimos "
    "conceptos en soluciones concretas.",
    "proyectos",
)
project_owner = st.selectbox("Mostrar proyectos de", ["Ambos", "Angie", "Henry"], key="project_owner")
project_people = ["Angie", "Henry"] if project_owner == "Ambos" else [project_owner]
for name in project_people:
    st.markdown(f"#### {TEAM[name]['full_name']}")
    cols = st.columns(2)
    for i, project in enumerate(TEAM[name]["projects"]):
        with cols[i % 2]:
            st.markdown(
                f"""
                <div class="soft-card">
                    <div class="section-kicker">{project['kind']}</div>
                    <h3>{project['name']}</h3>
                    <p>{project['description']}</p>
                    {''.join(f'<span class="tag">{tag}</span>' for tag in project['tags'])}
                    <p style="margin-top:1rem;"><a href="{project['url']}" target="_blank">Ver repositorio en GitHub ↗</a></p>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.write("")

# ---------- Escena 6 ----------
section(
    "06 · Lo que viene",
    "Una misma carrera. Muchas preguntas por responder.",
    "Nuestro objetivo no es presentar una historia terminada, sino mostrar una "
    "formación en construcción: intereses que se afinan, herramientas que se amplían "
    "y proyectos que pueden convertirse en oportunidades.",
    "lo-que-viene",
)
future_a, future_b = st.columns(2, gap="large")
with future_a:
    st.markdown(
        """
        <div class="soft-card">
            <div class="section-kicker">Angie · Próximos pasos</div>
            <h3>Datos e inteligencia artificial</h3>
            <p>Continuar fortaleciendo la capacidad de analizar información, construir
            soluciones y explorar aplicaciones de la inteligencia artificial.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with future_b:
    st.markdown(
        """
        <div class="soft-card">
            <div class="section-kicker">Henry · Próximos pasos</div>
            <h3>Datos aplicados al deporte</h3>
            <p>Profundizar en el análisis de datos deportivos y explorar cómo la
            estadística y la programación pueden ayudar a comprender el fútbol.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="footer">
        <div class="eyebrow">Angie Rosquet · Henry Reyes Beausoleil</div>
        <h2>Dos trayectorias. Una disciplina. Un futuro por construir.</h2>
        <p>La Ciencia de Datos nos da herramientas para hacer mejores preguntas.
        Como equipo, combinamos una base académica común, intereses complementarios
        y la disposición de aprender y construir juntos.</p>
        <p style="color:#DCE8DC;font-size:.9rem;">Y hay una coincidencia extra: además de compartir carrera, también compartimos equipo fuera del aula.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<p class="small-note" style="text-align:center;margin-top:1.5rem;">'
    'Prototipo académico · Asignatura Visualización de Datos · Universidad de La Habana</p>',
    unsafe_allow_html=True,
)

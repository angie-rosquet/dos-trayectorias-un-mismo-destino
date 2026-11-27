DOS TRAYECTORIAS, UN MISMO ALGORITMO
====================================

1. Coloca app.py y requirements.txt en esta carpeta.
2. Copia tus fotografías dentro de:
   assets/angie/
   assets/henry/
   assets/pareja/
3. Nombres sugeridos:
   Angie: angie_perfil, angie_ipvce, angie_universidad, angie_proyectos
   Henry: henry_perfil, henry_concursos, henry_universidad, henry_proyecto
   Se admiten .jpg, .jpeg, .png y .webp. La búsqueda no distingue mayúsculas.
4. Abre una terminal en esta carpeta y ejecuta:
   pip install -r requirements.txt
   streamlit run app.py

IMPORTANTE:
La carpeta assets debe estar al mismo nivel que app.py. Si las fotos siguen sin
aparecer, abre la barra lateral > Comprobar fotografías para ver qué archivos
está detectando Streamlit.

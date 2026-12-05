JAMAWeb — incluir congresos en Communication

1) Copia integrar_congresos.py, conferences_section.html e INSTALAR_CONGRESOS.bat
   a la carpeta principal JAMAWeb (donde está Outreach.qmd).
2) En Windows, haz doble clic en INSTALAR_CONGRESOS.bat (necesitas Python).
   Alternativamente, ejecuta "py integrar_congresos.py" dentro de JAMAWeb.
3) El script crea una copia Outreach.before-conferences.bak (NO la subas a GitHub)
   y modifica exclusivamente Outreach.qmd.
4) Comprueba en Quarto Preview y haz Commit + Push origin.

La integración utiliza las clases CSS que ya existen: outreach-section,
section-heading, outreach-timeline y outreach-event. No requiere CSS nuevo.
Se respetan los demás apartados de Communication y el resto de la web.

Si no usas Python, puedes hacerlo manualmente:
- abre Outreach.qmd y añade junto al enlace #outreach-events este enlace:
  <a href="#outreach-conferences">Conference contributions ↓</a>
- abre conferences_section.html y pega todo su contenido justo antes de:
  <section class="outreach-related section-width" aria-labelledby="outreach-related-heading">
El bloque se pega DENTRO del bloque existente ```{=html} ... ```.

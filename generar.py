"""Generate a static bilingual site and the GitHub profile from the project catalogue.
Run with Python 3.9+ from a local clone. Does not contact external services.
"""
from pathlib import Path
from html import escape as h
from decimal import Decimal
import csv
import json
from formacion import awards_section, education_links, education_section, profile_section, pdf
from tailingslab import overview

root = Path(__file__).resolve().parent
docs = root / "docs"
projects = json.loads((root/"contenido/proyectos.json").read_text(encoding="utf-8"))
with (docs/"ejemplo/bloques.csv").open(encoding="utf-8") as f:
    cells = {(int(r['x']), int(r['y'])): int(Decimal(r['cu_pct'])*100)
             for r in csv.DictReader(f)}
grades = [cells[x,y] for y in range(20) for x in range(24)]
if len(cells)!=480 or len({p["key"] for p in projects})!=len(projects):
    raise ValueError("Check coordinates and project identifiers.")

gh="https://github.com/DDev1822"
li="https://www.linkedin.com/in/ingdannyvalderrama"
orcid="https://orcid.org/0000-0002-6810-8910"
fullname="Danny Daniel Valderrama Gutiérrez"
site="https://ddev1822.github.io/DDev1822/"

icons={
    "right":'M4 12h16m-6-6 6 6-6 6',
    "up":'M12 20V4m-6 6 6-6 6 6',
    "down":'M12 4v16m-6-6 6 6 6-6',
    "out":'M5 19 19 5M6 5h13v13',
    "close":'M5 5l14 14M19 5 5 19',
    "chevron":'M6 9l6 6 6-6',
    "menu":'M3 7h18M3 17h18',
    "refresh":'M3 10a9 9 0 1 1 1.8 8M3 4v6h6',
    "turn":'M4 9c3-5 13-5 16 0 6 8-10 11-16 6m0 0v5m0-5 5-1',
    "info":'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM12 11v5m0-9v.5',
    "search":'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0Zm-2 5 6 6',
    "medal":'M17.5 15a5.5 5.5 0 1 1-11 0 5.5 5.5 0 1 1 11 0ZM9 10 4 3h5l3 5 3-5h5l-5 7',
    "file":'M14 3H5v18h14V8l-5-5Zm0 0v6h5M9 13h6m-6 4h6',
    "code":'M7 6l-6 6 6 6M17 6l6 6-6 6M14 4l-4 16',
    "location":'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Zm-5 0a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z',
}
def icon(i):
    return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[i]}"/></svg>'

def save(path,body):
    path.parent.mkdir(exist_ok=True,parents=True)
    with path.open("w",encoding="utf-8",newline="\n") as f:
        f.write(body.strip()+"\n")

def tools(p,lang):
    return ["AI agents" if lang=="en" and t=="Agentes de IA" else t for t in p["tools"]]

def generate(lang):
    es = lang=="es"
    def tr(a,b): return a if es else b
    dest = docs if es else docs/"en"
    rel=tr("","../")
    static=rel+"recursos/"
    switch=tr("en/","../")
    cases=tr("casos.html","projects.html")
    info=tr("metodo.html","method.html")
    role=tr("Ingeniero de Minas y docente universitario","Mining engineer and university lecturer")
    title=tr("Danny Valderrama · Minería, software y docencia","Danny Valderrama · Mining, software and teaching")
    desc=tr("Portafolio y CV de Danny Daniel Valderrama Gutiérrez. Proyectos de minería, Python, desarrollo full-stack e IA, certificaciones y premios de docencia en la UPN.","Danny Daniel Valderrama Gutiérrez’s portfolio and CV. Mining, Python, full-stack development, AI, certifications and teaching awards at UPN.")
    cats={"all":tr("Todos","All"),"min":tr("Minería","Mining"),"edu":tr("Educación","Education"),"web":tr("Mapas, 3D y audio","Maps, 3D & audio")}
    def header(sub=False, alternate=""):
        prefix="index.html" if sub else ""
        nav=f"""<a href="#proyectos">{tr("Proyectos","Projects")}</a>
        <a href="#perfil">{tr("Perfil","About")}</a>
        <div class="study-nav">
          <a href="#formacion">{tr("Formación","Education")}</a>
          <button id="areas" type="button" aria-expanded="false" aria-controls="categorias" aria-label="{tr('Categorías de formación','Education categories')}" hidden>{icon("chevron")}</button>
          <div id="categorias" hidden>{education_links(lang,in_header=True)}</div>
        </div>
        <a href="#premios">{tr("Premios","Awards")}</a>
        <a href="#contacto">{tr("Contacto","Contact")}</a>
        <a data-cv="nav" href="{rel}{pdf}" title="{tr("Ver CV en PDF","View CV in Spanish")}">CV {icon("file")}</a>"""
        altlang=tr("en","es")
        label=tr("Read in English","Leer en español")
        toggles=f'<a class="lang" lang="{altlang}" hreflang="{altlang}" aria-label="{label}" href="{switch}index.html" title="{label}">{altlang.upper()}</a>'
        if alternate:
            nav=f'<a href="index.html#proyectos">{tr("Proyectos","Projects")} {icon("right")}</a>'
            toggles=f'<a class="lang" lang="{altlang}" hreflang="{altlang}" aria-label="{label}" href="{switch}{alternate}" title="{label}">{altlang.upper()}</a>'
        elif sub:
            nav=f'<a href="index.html">{tr("Volver al inicio","Back to home")} {icon("right")}</a>'
            toggles=""
        return f"""<header id="inicio"><div class="wrap bar">
        <a href="{prefix}#arriba" class="brand"><img src="{static}simbolo.png" width="34" height="35" alt=""><span class="brand-name">DS DeepDev <span class="brand-handle">(DDev1822)</span></span></a>
        <nav aria-label="{tr('Navegación principal','Main navigation')}" id="nav">{nav}</nav>
        {toggles}
        <a href="{gh}" class="gh">GitHub {icon("out")}</a>
        <button class="iconbtn burger" id="hamburguesa" aria-label="{tr('Menú','Menu')}" aria-controls="nav" aria-expanded="false" type="button">{icon("menu")}</button>
        </div></header>"""
    def page(body,sub='',script='',feature=None):
        summary=desc
        extra=""
        alternate=""
        if feature:
            name,topic,question,_,_,state=feature[lang]
            summary=f"{state}. {question}"
            alternate=feature["page"]
            canonical=site+tr("","en/")+alternate
            image=feature["screens"][0]
            extra=f'''<link rel="stylesheet" href="{static}tailingslab.css">
<link rel="stylesheet" href="{static}tailings-lab.css">
<script src="{static}tailings-model.js" defer></script>
<script src="{static}tailings-mine.js" defer></script>
<script src="{static}tailings-lab.js" defer></script>
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="es" href="{site}{alternate}">
<link rel="alternate" hreflang="en" href="{site}en/{alternate}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{h(name)} · {h(topic)}">
<meta property="og:description" content="{h(summary)}">
<meta property="og:image" content="{site}recursos/productos/{image['file']}">
<meta property="og:image:alt" content="{h(image[lang][1])}">
<meta property="og:image:width" content="{image['width']}">
<meta property="og:image:height" content="{image['height']}">'''+"\n"
        return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f7f7f1">
<meta name="description" content="{h(summary)}">
<meta name="author" content="{fullname}">
<title>{(sub+' · ') if sub else ''}{title}</title>
<link rel="icon" href="{static}simbolo.png">
<link rel="stylesheet" href="{static}estilo.css">
<noscript><style>.plot,.mix,.toolbar,.burger,#ayuda{{display:none!important}}.home nav{{display:flex;flex-wrap:wrap;position:static;box-shadow:none}}@media(max-width:810px){{:root{{--bar-h:154px}}.bar{{flex-wrap:wrap;height:auto;padding:12px 0}}.home nav{{order:5;flex-basis:100%;padding:0;gap:16px}}.home nav a{{font-size:14px;padding:4px 0}}}}</style></noscript>
{extra}</head>
<body id="arriba" class="{'inside' if sub else 'home'}">
<a class="skip" href="#contenido">{tr('Ir al contenido','Skip to content')}</a>
{header(bool(sub),alternate)}
<main id="contenido">{body}</main>
<footer><div class="wrap"><span>© {fullname}</span><a href="#arriba">{tr("Volver arriba","Back to top")} {icon('up')}</a></div></footer>
{script}
<script src="{static}sitio.js" defer></script>
</body></html>"""
    def visual(p, card=False):
        k=p["key"]
        screens=p.get("screens",[])
        if not screens:
            css='' if card else ' class="cover"'
            return f'<img{css} src="{static}figuras/{k}.svg" width="720" height="360" loading="lazy" alt="">'
        def picture(screen,preview=False):
            alt=h(screen[lang][1])
            css='preview' if preview else 'cover'
            return f'<img class="{css}" src="{static}productos/{screen["file"]}" width="{screen["width"]}" height="{screen["height"]}" loading="lazy" alt="{alt}">'
        if card:
            return picture(screens[0],True)
        labels=tr("Vistas del proyecto","Project views")
        expand=tr("Ampliar","Enlarge")
        separate=tr("Abrir imagen en otra pestaña","Open image in a new tab")
        buttons=[]
        pictures=[]
        for i,screen in enumerate(screens):
            short,alt=map(h,screen[lang])
            buttons.append(f'<button type="button" aria-pressed="{str(i==0).lower()}">{short}</button>')
            pictures.append(f"""<a class="screen" data-orientation="{'portrait' if screen['height']>screen['width'] else 'landscape'}" href="{static}productos/{screen['file']}" target="_blank" rel="noopener" title="{separate}">
            {picture(screen)}<span class="screen-text"><span aria-hidden="true">{alt}</span><span class="enlarge">{expand} {icon('out')}<span class="sr"> ({separate})</span></span></span></a>""")
        return f"""<div class="gallery">
        <div class="views" role="group" aria-label="{labels}" hidden>{''.join(buttons)}</div>
        {''.join(pictures)}</div>"""
    def project(p):
        name,topic,q,role_text,outcome,state=p[lang]
        k=p["key"]
        tool_list=''.join(f"<li>{h(i)}</li>" for i in tools(p,lang))
        links=''.join(f'<a class="secondary" href="{h(url)}">{tr(a,b)} {icon("out")}</a>' for a,b,url in p.get("links",[]))
        if p.get("page"):
            links+=f'<a class="primary" href="{p["page"]}#simulador">{tr("Probar simulador","Try simulator")} {icon("right")}</a>'
            links+=f'<a class="secondary" href="{p["page"]}">{tr("Ver ficha completa","Full project overview")} {icon("right")}</a>'
        brand=f'<img class="case-logo" src="{static}roadlab.png" alt="DrillStone RoadLab" width="164" height="61">' if p.get("brand") else ""
        return f"""<article class="story" id="{k}">
        {visual(p)}
        <div class="case-body"><div class="meta">{h(state)}</div>
        <h2>{h(name)}</h2>
        <p class="question">{h(q)}</p><p>{h(role_text)}</p><p>{h(outcome)}</p>
        <h3>{tr("Herramientas utilizadas","Tools used")}</h3><ul class="tools">{tool_list}</ul>
        {brand}{f'<div class="destinations">{links}</div>' if links else ''}</div></article>"""
    def card(p):
        k=p["key"]
        name,topic,q,*_=p[lang]
        keywords=" ".join([name,topic,q,*tools(p,lang),p["group"],cats[p["group"]]])
        if k in ("cris","genesis","simulador","planmin"):
            keywords+=" IA AI inteligencia artificial artificial intelligence"
        public=tr("Mapa público","Public map") if k=="observatorio" else tr("Plantilla pública","Public template") if k=="planmin" else ""
        quick=""
        if k=="tailingslab":
            quick=f'<div class="quick-play"><a href="{p["page"]}#simulador">{tr("Probar simulador","Try simulator")} {icon("right")}</a></div>'
            keywords+=" simulador interactivo interactive simulator"
        chip=f'<span class="public">{public}</span>' if public else ""
        return f"""<article data-group="{p['group']}" data-search="{h(keywords)}" class="card">
        <a href="{p.get('page',cases+'#'+k)}" data-dialog="{k}" aria-label="{tr('Ver proyecto','View project')} · {h(name)}">
        <div class="illus">{visual(p,card=True)}</div>
        <div class="snippet"><div class="project-topic"><div class="meta">{h(topic)}</div>{chip}</div>
        <h3>{h(name)}{icon("out")}</h3>
        <p>{h(q)}</p><div class="tech">{h(' · '.join(tools(p,lang)[:3]))}</div></div></a>{quick}</article>"""
    cases_text=tr("Proyectos y herramientas","Projects and tools")
    pilot=next(p for p in projects if p["key"]=="tailingslab")
    save(dest/pilot["page"], page(overview(pilot, lang, static, icon),pilot[lang][0],feature=pilot))
    save(dest/cases,page(f'<div class="narrow"><h1>{cases_text}</h1>'+''.join(project(p) for p in projects)+'</div>',cases_text))
    method=tr("Cómo funciona el modelo","How the model works")
    lab=f"""<article class="story explainer" id="metodo"><div class="case-body">
        <div class="meta">{tr("Python · Datos sintéticos","Python · Synthetic data")}</div>
        <h2>{method}</h2>
        <p>{tr('Cada columna representa un bloque de igual masa. Su altura representa la ley de cobre, esto es, el porcentaje de cobre que contiene. Los colores cálidos indican leyes más altas. Los bloques grises quedan por debajo del corte y se muestran a menor altura.','Each column represents a block of equal mass. Its height represents the copper grade, or percentage of copper by mass. Warmer colors indicate higher grades. Gray blocks fall below the cut-off and are shown at reduced height.')}</p>
        <p>{tr('El modelo selecciona los bloques cuya ley alcanza o supera el corte. Como todos tienen la misma masa, la ley media es la suma de sus leyes dividida entre el número de bloques seleccionados. Cuando ninguno cumple la condición, la media queda sin definir.','The model includes blocks at or above the cut-off. Because all blocks have equal mass, the mean is the sum of their grades divided by the number selected. If none meet the threshold, the mean is undefined.')}</p>
        <p>{tr('Con un corte de 0,55 % Cu se seleccionan 137 de 480 bloques y la media es 0,78 % Cu. El ejercicio ilustra una regla de selección. Para evaluar reservas harían falta costos, recuperaciones y restricciones de extracción, entre otros datos.','At 0.55% Cu, 137 of 480 blocks qualify, averaging 0.78% Cu. This exercise illustrates selection only. Estimating reserves would also require costs, recoveries and mining constraints, among other inputs.')}</p>
        <h3>{tr("Reproducir el cálculo","Reproduce the result")}</h3>
        <p>{tr('Guarda los dos archivos juntos y ejecuta este comando con Python 3.9 o posterior. Solo se usa la biblioteca estándar.','Save both files in one folder and run this command with Python 3.9 or later. Only the standard library is required.')}</p>
        <pre><code>python ley_corte.py --corte 0.55</code></pre>
        <div class="destinations"><a class="secondary" download href="{rel}ejemplo/ley_corte.py">{icon("code")} ley_corte.py {icon('down')}</a>
        <a class="secondary" download href="{rel}ejemplo/bloques.csv">{icon('file')} bloques.csv {icon('down')}</a></div></div></article>"""
    standalone=lab.replace("<h2>","<h1>").replace("</h2>","</h1>").replace("<h3>","<h2>").replace("</h3>","</h2>")
    save(dest/info,page(f'<div class="narrow">{standalone}</div>',method))

    model=f"""<section id="laboratorio" aria-label="{tr('Modelo interactivo de bloques de cobre','Interactive copper block model')}">
      <noscript><p class="fallback">{tr("Consulta el ejemplo de selección de bloques con datos sintéticos y descarga el programa en Python.","Explore synthetic block selection and download the Python program.")} <a href="{info}" class="textlink">{method} {icon('right')}</a></p></noscript>
      <div class="plot">
       <div class="data-badge">{tr("Datos sintéticos","Synthetic data")}</div>
       <div class="plot-buttons">
         <button type="button" id="rotar" class="iconbtn" title="{tr('Girar el modelo 90°','Rotate model 90°')}" aria-label="{tr('Girar el modelo 90°','Rotate model 90°')}">{icon('turn')}</button>
         <button type="button" id="reiniciar" class="iconbtn" title="{tr('Restablecer el modelo','Reset model')}" aria-label="{tr('Restablecer el modelo','Reset model')}">{icon('refresh')}</button>
       </div>
       <canvas width="1536" height="972" id="campo" role="img" aria-label="{tr('Bloques sintéticos de igual masa. Las columnas de color alcanzan la ley de corte. Las grises quedan por debajo.','Equal-mass synthetic blocks. Colored columns meet the cut-off, gray columns fall below it.')}"></canvas>
       <span id="sonda" hidden></span>
      </div>
      <div class="mix">
        <div class="threshold">
          <div class="spread"><label for="corte">{tr("Ley de corte","Cut-off grade")}</label><output id="valor" for="corte">{tr("0,55","0.55")} % Cu</output></div>
          <input type="range" min="0" max="150" value="55" id="corte" aria-describedby="ayuda">
        </div>
        <div class="results" role="status" aria-live="polite" aria-atomic="true">
          <div><span>{tr("Bloques","Blocks")}</span><strong id="cantidad">137 / 480</strong></div>
          <div><span>{tr("Ley media","Mean grade")}</span><strong id="media">{tr("0,78","0.78")} % Cu</strong></div>
        </div>
      </div>
      <div id="ayuda">{tr("Mueve el control para seleccionar bloques.","Move the slider to select blocks.")} <a class="textlink" data-dialog="metodo" href="{info}">{tr("Ver cálculo en Python","View Python calculation")} {icon('right')}</a></div>
      </section>"""
    hero=f"""<div class="band">
     <section class="hero wrap">
       <div class="intro">
         <div class="meta city">{icon('location')} {tr("Cajamarca, Perú","Cajamarca, Peru")}</div>
         <h1>Danny<br>Valderrama<span>.</span></h1>
         <h2>{role}</h2>
         <p>{tr("Desarrollo aplicaciones <a class='intext' href='#fullstack'>full-stack</a> y modelos de inteligencia artificial con Python para comparar planes de minado y enseñar ingeniería.","I build <a class='intext' href='#fullstack'>full-stack</a> applications and AI models with Python to compare mine plans and teach engineering.")}</p>
         <div class="actions"><a href="#proyectos" class="primary">{tr('Ver proyectos','View projects')} {icon('down')}</a>
         <a href="#premios" class="award">{icon("medal")}<span>{tr('2.º puesto · UPN','2nd place · UPN')}<b>DOCENTEMENTE</b></span></a></div>
       </div>
       {model}
     </section>
    </div>"""
    heading=tr("Proyectos","Projects")
    btns="".join(f'<button class="filter" type="button" data-kind="{k}" aria-pressed="{str(k=="all").lower()}">{name}</button>' for k,name in cats.items())
    catalogue=f"""<section id="proyectos" class="wrap section">
      <div class="heading"><h2>{heading}<sup id="num">{len(projects)}</sup></h2>
      <div class="toolbar">
        <div class="filters" role="group" aria-label="{tr('Área del proyecto','Project area')}">{btns}</div>
        <label class="search">{icon('search')}<input id="buscar" type="search" autocomplete="off" aria-label="{tr('Buscar proyecto o herramienta','Search projects or tools')}" placeholder="{tr('Proyecto o herramienta','Project or tool')}"></label>
      </div></div>
      <p class="sr" id="status" role="status"></p>
      <div class="cards">{''.join(card(p) for p in projects)}</div>
      <div hidden id="nada"><p>{tr('No hay coincidencias. Prueba con Python, React o mapas.','No matches. Try Python, React or maps.')}</p>
        <button type="button" class="secondary" id="borrar">{tr('Limpiar filtros','Reset filters')}</button></div>
      <div class="more"><button hidden type="button" class="secondary" id="mas">{tr("Mostrar todos","Show all")} {icon("down")}</button>
      <a href="{cases}" class="textlink">{tr("Todas las fichas técnicas","All project details")} {icon('right')}</a></div>
    </section>"""
    bio=(profile_section(lang,rel,icon,fullname,orcid)
         + education_section(lang,icon)
         + awards_section(lang,cases))
    bio+=f"""      <section class="wrap contact" id="contacto"><div><div class="meta">{tr("Contacto","Contact")}</div>
       <h2>{tr("Hablemos de minería y software.","Let’s talk mining and software.")}</h2>
       <div class="actions"><a class="primary" href="{li}">LinkedIn {icon('out')}</a><a class="secondary" href="{gh}">GitHub {icon('out')}</a></div>
       </div><img src="{static}drillstone.png" loading="lazy" width="191" height="41" alt="DrillStone"></section>"""
    dialog=f"""<dialog id="detalle" aria-labelledby="titular"><div class="modal-shell"><button type="button" class="iconbtn" id="cerrar" aria-label="{tr('Cerrar','Close')}" autofocus>{icon('close')}</button>
    <div id="detalle-interior"></div></div></dialog>"""
    for p in projects:
        dialog+=f'<template id="tpl-{p["key"]}">{project(p)}</template>'
    dialog+=f'<template id="tpl-metodo">{lab}</template>'
    scripts=f'<script type="application/json" id="datos">{json.dumps(grades,separators=(",",":"))}</script><script defer src="{static}modelo.js"></script>'
    save(dest/"index.html",page(hero+catalogue+bio+dialog,script=scripts))

if __name__=="__main__":
    generate("es")
    generate("en")

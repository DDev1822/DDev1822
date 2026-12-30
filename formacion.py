"""Public education and teaching sections. The same credentials feed the GitHub profile."""
import json
from datetime import date
from html import escape as h
from pathlib import Path

training = json.loads((Path(__file__).resolve().parent / "contenido/formacion.json").read_text(encoding="utf-8"))
pdf = "cv/Danny-Valderrama.pdf"

def issued(d, lang):
    t = date.fromisoformat(d)
    months = "ene feb mar abr may jun jul ago sep oct nov dic" if lang=="es" else "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec"
    month = months.split()[t.month-1]
    return f"{t.day} {month} {t.year}" if lang=="es" else f"{month} {t.day}, {t.year}"

def profile_section(lang, rel, icon, fullname, orcid):
    def tr(a,b): return a if lang=="es" else b
    cv=rel+pdf
    return f"""<section id="perfil" class="academic" aria-labelledby="perfil-titulo">
      <div class="wrap profile-grid">
        <div class="profile-copy">
          <div class="profile-heading">
            <div class="meta">{tr("Perfil profesional","Professional profile")}</div>
            <h2 id="perfil-titulo">{fullname}</h2>
          </div>
          <div class="profile-text">
            <p>{tr("Soy ingeniero de minas. Obtuve el grado de magíster en Regulación, Gestión y Economía Minera en la Pontificia Universidad Católica del Perú.","I am a mining engineer with a master’s degree in Mining Regulation, Management and Economics from the Pontificia Universidad Católica del Perú.")}</p>
            <p>{tr("Supervisé operaciones en Yanacocha entre 2011 y 2015. Desde 2015 desarrollo software en DSRL para validar datos y comparar los costos de distintos planes de minado.","I supervised operations at Yanacocha from 2011 to 2015. Since 2015 I have developed software at DSRL to validate data and compare the costs of different mine plans.")}</p>
            <p>{tr("Enseño en la Universidad Privada del Norte (UPN) desde 2013. En Planeamiento de Minado, mis estudiantes usan Python para analizar leyes de cobre y costos. Les pido que expliquen cómo cambiaría su decisión si variaran los datos.","I have taught at Universidad Privada del Norte (UPN) since 2013. In mine planning, my students use Python to analyze copper grades and costs. I ask them to explain how different inputs would change their decisions.")}</p>
            <p>{tr("También fui docente en la Universidad Nacional de Cajamarca (UNC). Soy <strong lang='en'>Faculty Advisor</strong> de los capítulos estudiantiles de la SME en la UPN y la UNC. En 2026, el capítulo de la UNC ganó el concurso de informes estudiantiles de la SME.","I also taught at Universidad Nacional de Cajamarca (UNC). I serve as <strong>Faculty Advisor</strong> to the SME student chapters at both UPN and UNC. In 2026, the UNC chapter won the SME Outstanding Student Chapter Report Contest.")}</p>
          </div>
          <div class="actions cv-links">
            <a class="primary" data-cv="download" href="{cv}" download>{icon("file")} {tr("Descargar CV","Download CV in Spanish")}</a>
            <a class="textlink" data-cv="read" href="{cv}">{tr("Ver PDF","View PDF")} {icon("out")}</a>
            <a class="textlink" href="{orcid}">ORCID {icon("out")}</a>
          </div>
        </div>
        <div class="profile-side">
          <img class="portrait" src="{rel}recursos/danny-valderrama.png" width="460" height="460" alt="{h(fullname)}" loading="lazy">
          <div class="supervision">
            <div class="meta">{tr("Titulación · UPN","Degree projects · UPN")} <span>2016–2026</span></div>
            <div class="work-count"><strong>103</strong> <span>{tr("trabajos publicados en los que participé","published projects I contributed to")}</span></div>
            <p>{tr("Asesoré <strong>21 tesis</strong> y <strong>21 trabajos de suficiencia profesional</strong>. Integré <strong>79 jurados</strong> y presidí <strong>33</strong> de ellos.","I supervised <strong>21 theses</strong> and <strong>21 professional qualification reports</strong>. I served on <strong>79 examination committees</strong> and chaired <strong>33</strong> of them.")}</p>
            <details class="work-detail">
              <summary>{tr("Cómo se cuentan los trabajos","How the projects are counted")}</summary>
              <p>{tr("En 18 de los 42 trabajos que asesoré también fui jurado. Cada trabajo figura una sola vez en el total de 103.","Of the 42 projects I supervised, 18 were theses for which I also served on the examination committee. Each project counts once toward the total of 103.")}</p>
              <a class="textlink" href="https://repositorio.upn.edu.pe/search?query=%22Valderrama%20Gutierrez%22%20AND%20Danny">{tr("Consultar el repositorio UPN","Browse the UPN repository")} {icon("out")}</a>
            </details>
          </div>
        </div>
      </div>
    </section>"""


def awards_section(lang, cases):
    def tr(a,b): return a if lang=="es" else b
    recognition=[
        ("2026", tr("2.º puesto en DOCENTEMENTE","2nd place in DOCENTEMENTE"),
         tr("Con PlanMinUPN guié a cinco equipos que programaron en Python y visualizaron trayectorias de sondajes en 3D.","In PlanMinUPN I coached five teams as they wrote Python code to visualize drillhole paths in 3D.")),
        ("2026", tr("Premio del Rector · Finalista en ambas rutas","Rector’s Award · Finalist in both tracks"),
         tr("Clasifiqué en la ruta A, Innovación en Acción, y en la ruta B, Prospectiva Educativa. Con la ruta B viajé a Lima para presentar Global Simulator, un módulo de DS MineLab 2030.","I reached the finals of Track A, Innovation in Action, and Track B, Educational Foresight. I traveled to Lima to present Global Simulator, a module of DS MineLab 2030, in Track B.")),
        ("2026",tr("Dos reconocimientos INNOVA","Two INNOVA recognitions"),
         tr("Por la clasificación en DOCENTEMENTE y la participación en el Premio del Rector.","For qualifying for DOCENTEMENTE and participating in the Rector’s Award.")),
        ("2026",tr("Excelencia Docente","Teaching Excellence"),
         tr("Alcancé al menos el 90 % en la Encuesta de Satisfacción Académica del semestre.","I scored at least 90% on the semester’s academic satisfaction survey.")),
        ("2024",tr("Premio a la Excelencia Docente · TOP 500","Teaching Excellence Award · TOP 500"),
         tr("La UPN reconoció mi desempeño docente de 2023.","UPN recognized my teaching performance in 2023.")),
        ("2023–25",tr("14 medallas docentes","14 teaching medals"),
         tr("7 de oro, 6 de plata y 1 de bronce en Maestro Destacado, Excelencia Académica, Supérate y Experto.","7 gold, 6 silver and 1 bronze across the Maestro Destacado, Excelencia Académica, Supérate and Experto categories."))
    ]
    year,title,summary=recognition[0]
    recognition[0]=(year,title,summary.replace("PlanMinUPN",f'<a class="intext" href="{cases}#planmin">PlanMinUPN</a>'))
    year,title,summary=recognition[1]
    recognition[1]=(year,title,summary.replace('Global Simulator',f'<a class="intext" href="{cases}#simulador">Global Simulator</a>'))
    mine=tr("Propuse que los estudiantes construyan y comprueben sus propios modelos de minado. Con Global Simulator pueden cambiar la ley de corte y explicar cómo varía el valor del proyecto.","DS MineLab asks students to build and test their own mine planning models. With Global Simulator they can change the cut-off grade and explain how it affects project value.")
    detail=f'<details class="mine"><summary>{tr("La propuesta DS MineLab 2030","The DS MineLab 2030 proposal")}</summary><p>{mine}</p></details>'
    honors="".join(f'<li><span class="year">{year}</span><div><h3>{title}</h3><p>{copy}</p>{detail if n==1 else ""}</div></li>'
                   for n,(year,title,copy) in enumerate(recognition))
    return f"""<section id="premios" class="academic" aria-labelledby="premios-titulo">
      <div class="wrap honors">
        <div class="meta">Universidad Privada del Norte</div>
        <h2 id="premios-titulo">{tr("Premios y reconocimientos","Awards and recognition")}</h2>
        <ul>{honors}</ul>
      </div>
    </section>"""


def education_links(lang, *, in_header=False):
    """One set of bilingual destinations for the navigation and the category selector."""
    def tr(a,b): return a if lang=="es" else b
    areas=[
        ("fullstack", tr("Desarrollo full-stack","Full-stack development"), "freeCodeCamp"),
        ("microsoft-learn", tr("IA en Azure y C#","Azure AI and C#"), "Microsoft Learn"),
        ("universidades", tr("Datos y MLOps","Data science and MLOps"), "Coursera"),
        ("cursos", tr("Cursos y talleres","Courses and workshops"), tr("IA, minería y docencia","AI, mining and teaching")),
    ]
    prefix="ir" if in_header else "cat"
    return "".join(f'<a id="{prefix}-{key}" href="#{key}"><span>{label}</span><small>{note}</small></a>'
                   for key,label,note in areas)


def microsoft_section(lang, icon):
    """Render links to course material. A private Microsoft profile is never needed."""
    def tr(a,b): return a if lang=="es" else b
    ms=training["microsoft"]
    plan=ms["plan"]
    paths=ms["paths"]
    total=len(ms["azure"])+len(ms["csharp"])
    def link(item, show_date=False):
        dest=h(item[tr("url","en_url")])
        date_label=f'<time datetime="{item["date"]}">{issued(item["date"],lang)}</time>' if show_date else ""
        return f'<a href="{dest}"><span>{h(item[lang])}</span>{date_label}{icon("out")}</a>'
    def track(key,name,copy,items):
        count=len(ms[key])
        # Display modules in teaching order, keeping every completion date.
        order=[6,5,0,3,4,2,1] if key=="azure" else [21,19,20,18,17,16,15,14,13,11,10,9,12,8,7,6,5,4,3,2,1,0]
        modules=ms[key]
        if sorted(order)!=list(range(count)): order=range(count)
        rows="".join(f"<li>{link(modules[i],True)}</li>" for i in order)
        return f"""<article class="learn-track">
        <div class="meta">{len(items)} {tr("ruta" if len(items)==1 else "rutas","path" if len(items)==1 else "paths")} · {count} {tr("módulos","modules")}</div>
        <h4>{name}</h4>
        <p>{copy}</p>
        <ul class="ms-paths">{"".join("<li>"+link(item)+"</li>" for item in items)}</ul>
        <details class="fold ms-modules" id="learn-{key}">
          <summary>{tr(f"Ver los {count} módulos",f"View all {count} modules")}</summary>
          <ul>{rows}</ul>
        </details>
        </article>"""
    azure=track("azure",tr("Lenguaje y voz en Azure","Language and speech in Azure"),
        tr("Practiqué el análisis de texto, la traducción y la creación de agentes de voz en tiempo real con Microsoft Foundry, Azure Speech y servidores MCP.",
           "I explored text analysis, translation and real-time voice agents using Microsoft Foundry, Azure Speech and MCP servers."),paths[:1])
    cs=track("csharp",tr("C#, .NET y Visual Studio Code","C#, .NET and Visual Studio Code"),
        tr("En proyectos guiados de consola calculé notas y promedios finales. Usé matrices, condiciones y bucles para procesar las calificaciones.",
           "I built guided console projects to calculate grades and final GPAs. I used arrays, conditions and loops to process student scores."),paths[1:])
    return f"""<section id="microsoft-learn" class="study-panel learn">
      <div class="learn-banner">
        <div class="learn-intro">
          <div class="meta">Microsoft Learn</div>
          <h3>{tr("Ingeniería de IA en Azure y desarrollo con C#","AI engineering in Azure and C# development")}</h3>
          <p>{tr('El 18 de julio de 2026 completé los dos hitos del plan','On July 18, 2026, I completed both milestones in the')} <a class="intext" href="{h(plan[tr("url","en_url")])}"><span lang="en">AI Engineer Career Path</span></a>{tr("."," plan.")}</p>
        </div>
        <div class="learn-stats">
          <div><strong>{len(paths)}</strong><span>{tr("trofeos de rutas","learning path trophies")}</span></div>
          <div><strong>{total}</strong><span>{tr("insignias de módulos","module badges")}</span></div>
        </div>
      </div>
      <div class="learn-tracks">{azure}{cs}</div>
      <p class="learn-note">{tr("Los enlaces abren el material oficial de Microsoft Learn. Cada módulo indica la fecha en que lo completé.","Links open the official Microsoft Learn material. Each module shows when I completed it.")}</p>
    </section>"""

def education_section(lang, icon):
    def tr(a,b): return a if lang=="es" else b
    def ext(url,title,cl="textlink",subject=""):
        aria=f' aria-label="{h(title)} · {h(subject)}"' if subject else ""
        return f'<a class="{cl}" href="{h(url)}"{aria}>{h(title)} {icon("out")}</a>'
    fcc=training["fcc"]
    main=fcc[0]
    hours=f'{main["hours"]:,}'.replace(",",tr(".",","))
    group_names={"data":tr("Python y ciencia de datos","Python and data science"),
                 "front":tr("Desarrollo front-end","Front-end development"),
                 "back":tr("Back-end, API y calidad","Back-end, APIs and quality assurance")}
    def credential(c):
        return f'<li><a href="{h(c["url"])}"><span lang="en">{h(c["name"])}</span><time datetime="{c["date"]}">{issued(c["date"],lang)}</time>{icon("out")}</a></li>'
    def program(u):
        name=u["name"].split(" | ")[-1]
        if name=="Machine Learning Operations": name="Machine Learning Operations (MLOps)"
        return f"""<article class="program">
          <div class="meta">{h(u["school"])}</div>
          <h4 lang="en">{h(name)}</h4>
          <p>{h(u[lang])}</p>
          <div class="program-links"><span>{u["courses"]} {tr("cursos","courses")} · {u["year"]}</span>{ext(u["url"],tr("Certificado","Certificate"),subject=name)}</div>
        </article>"""
    groups="".join(f'<div><h4>{title}</h4><ul>{"".join(credential(c) for c in fcc if c["group"]==g)}</ul></div>'
                   for g,title in group_names.items())
    programs="".join(program(u) for u in training["specializations"])
    examples="".join(f'<li><a href="{h(ex["url"])}">{icon("code")}<span><b>{h(ex[lang])}</b><small>{h(ex["tools"][lang])}</small></span>{icon("out")}</a></li>'
                     for ex in training["examples"])
    moocs="".join(f'<li>{ext(i["url"],i[lang],"course")}<span>{h(i["school"])} · {i["year"]}</span></li>' for i in training["courses"])
    skills=[
        (tr("Análisis de datos y automatización","Data analysis and automation"),
         tr("Data Science Essentials with Python en Cisco Networking Academy y Automation Developer en Python, niveles I y II, en Robocorp.","Data Science Essentials with Python at Cisco Networking Academy and Robocorp’s Automation Developer in Python, levels I and II.")),
        (tr("IA, agentes y nube","AI, agents and cloud services"),
         tr("Agents and Workflows en OpenAI Academy. Microsoft Azure AI Essentials y Fundamentos profesionales del análisis de datos en Microsoft y LinkedIn.","Agents and Workflows at OpenAI Academy. Microsoft Azure AI Essentials and the Career Essentials in Data Analysis learning path from Microsoft and LinkedIn.")),
        (tr("Software de ingeniería","Engineering software"),
         tr("MinePlan para estimar recursos y evaluar reservas en GEO TEKH (20 h, nota de 20/20). Talleres de Datamine STUDIO NPVS, OP y UG (40 h).","MinePlan for resource estimation and reserve evaluation at GEO TEKH (20 hours, final grade of 20/20). Datamine STUDIO NPVS, OP and UG workshops (40 hours).")),
        (tr("Innovación educativa","Teaching and learning"),
         tr("En la UPN completé IA aplicada a la educación (20 h) y Competencias Didácticas (48 h). En RAcademy participé en un seminario virtual sobre IA para crear simuladores educativos.","At UPN, I completed AI Applied to Education (20 hours) and Teaching Skills (48 hours). At RAcademy I attended a webinar about using AI to create educational simulators."))
    ]
    added="".join(f'<div><h4>{a}</h4><p>{b}</p></div>' for a,b in skills)
    return f"""<section class="wrap education" id="formacion">
      <div class="meta">{tr("Formación especializada","Professional development")}</div>
      <h2>{tr("Certificaciones y especializaciones","Certifications and specializations")}</h2>
      <div class="study-menu" role="group" aria-label="{tr('Categorías de formación','Education categories')}">
        {education_links(lang)}
      </div>
      <section id="fullstack" class="study-panel">
      <div class="degree">
        <div>
          <div class="provider">{icon("code")} freeCodeCamp</div>
          <h3>Legacy <span>Full-Stack</span> Developer</h3>
          <p>{tr("Me formé en el desarrollo de interfaces, servicios web y pruebas de software. También apliqué Python al análisis de datos y al aprendizaje automático.","I studied front-end development, web services and software testing. I also applied Python to data analysis and machine learning.")}</p>
          <div class="degree-links">{ext(main["url"],tr("Ver certificado","View certificate"),"secondary",main["name"])}
          {ext(training["fullstack"],tr("Código en GitHub","Code on GitHub"))}</div>
        </div>
        <div class="hours"><div class="meta">{tr("Carga estimada por freeCodeCamp","Estimated by freeCodeCamp")}</div>
        <strong>{hours} <span>{tr("horas","hours")}</span></strong>
        <span>{tr("Certificación del 26 de agosto de 2026","Certified on August 26, 2026")}</span></div>
      </div>
      <details id="certificaciones" class="fold">
         <summary>{tr("17 certificaciones de freeCodeCamp","17 freeCodeCamp certifications")}</summary>
         <div class="credential-list"><div><h4>Full-Stack</h4><ul>{credential(main)}</ul></div>{groups}</div>
      </details>
      <div class="work-heading"><h3>{tr("Ejercicios con código público","Exercises with public source code")}</h3></div>
      <ul class="samples">{examples}</ul>
      </section>
      {microsoft_section(lang,icon)}
      <section id="universidades" class="study-panel">
      <h3 class="school-heading">{tr("Especializaciones universitarias en Coursera","University specializations on Coursera")}</h3>
      <div class="programs">{programs}</div>
      </section>
      <section id="cursos" class="study-panel">
        <h3 class="school-heading">{tr("Cursos de IA, software, minería y docencia","Courses in AI, software, mining and teaching")}</h3>
        <div class="short-courses"><ul>{moocs}</ul><div class="additional">{added}</div></div>
      </section>
    </section>"""

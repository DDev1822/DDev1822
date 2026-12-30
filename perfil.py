"""Build Markdown for GitHub using the public project catalogue."""
from pathlib import Path
from generar import projects,tools,save,root,gh,fullname,orcid,li,site
from formacion import training, pdf, issued
import os

link_pages = os.getenv("PAGES_VERIFICADA","1") == "1"

def profile(lang):
    es = lang=="es"
    def tr(a,b):return a if es else b
    f_profile=tr("README.md","README.en.md")
    f_other=tr("README.en.md","README.md")
    f_catalog=tr("PROYECTOS.md","PROJECTS.md")
    cover=tr("portada.png","cover.png")
    language=tr("English","Español")
    feature_link = f"[{tr('Abrir portafolio interactivo','Open interactive portfolio')}](https://ddev1822.github.io/DDev1822/{tr('','en/')}) · " if link_pages else ""
    intro=tr(f"Soy **{fullname}**, ingeniero de minas y docente universitario en Cajamarca, Perú. Desarrollo aplicaciones **full-stack** y modelos con **Python e IA** para comparar planes de minado y revisar datos de exploración. Soy magíster en Regulación, Gestión y Economía Minera por la PUCP.",
             f"I’m **{fullname}**, a mining engineer and university lecturer in Cajamarca, Peru. I build **full-stack** applications and **Python and AI** models to compare mine plans and check exploration data. I earned a master’s degree in Mining Regulation, Management and Economics from PUCP.")
    find=tr("Explorar los proyectos","Explore the projects")
    articles=tr("Proyectos seleccionados","Selected projects")
    quick=tr("Prueba el cálculo en Python","Try the Python example")
    body=tr("¿Qué ocurre al subir la ley de corte de cobre? El ejemplo usa **480 bloques sintéticos de igual masa**. Con un corte de 0,55 % Cu, 137 alcanzan el umbral y su ley media es 0,78 % Cu.",
            "What changes when the copper cut-off grade rises? In this example, **480 synthetic blocks have equal mass**. At a 0.55% Cu cut-off, 137 blocks qualify and their mean grade is 0.78% Cu.")
    more=tr("Ejecuta el ejemplo desde la raíz del repositorio con Python 3.9 o posterior. Cambia el corte para comparar escenarios.",
            "Run the example from the repository root with Python 3.9 or later. Change the cut-off to compare scenarios.")
    view=tr("Ver las herramientas y el alcance de cada proyecto","See tools and scope for every project")
    bio=tr("Docencia y reconocimientos","Teaching and recognition")
    upn=tr("""Enseño en la Universidad Privada del Norte desde 2013. En 2026 obtuve el **2.º puesto en DOCENTEMENTE** con PlanMinUPN. Fui **finalista del Premio del Rector en ambas rutas**, Innovación en Acción (A) y Prospectiva Educativa (B). Viajé a Lima para presentar Global Simulator, módulo de DS MineLab 2030, por la ruta B.

La UPN me otorgó dos reconocimientos INNOVA y el de Excelencia Docente en 2026. En 2024 recibí el Premio a la Excelencia Docente **TOP 500**. Entre 2023 y 2025 obtuve **14 medallas docentes**, siete de oro, seis de plata y una de bronce.""",
           """I have taught at Universidad Privada del Norte since 2013. In 2026, I earned **2nd place in DOCENTEMENTE** with PlanMinUPN. I was a **Rector’s Award finalist in both tracks**, Innovation in Action (A) and Educational Foresight (B). I traveled to Lima to present Global Simulator, a module of DS MineLab 2030, in Track B.

UPN awarded me two INNOVA recognitions and Teaching Excellence in 2026. I received the **TOP 500** Teaching Excellence Award in 2024 and **14 teaching medals** between 2023 and 2025, including seven gold, six silver and one bronze.""")
    cv_link=f"[{tr('CV en PDF','CV in Spanish · PDF')}](docs/{pdf})"
    education=tr("Formación en desarrollo full-stack, Python e IA","Full-stack, Python and AI training")
    fcc=training["fcc"]
    star=tr(f"Obtuve la certificación [Legacy Full-Stack Developer]({fcc[0]['url']}) de freeCodeCamp el 26 de agosto de 2026. El certificado indica una carga aproximada de **1.800 horas**.",
        f"I earned freeCodeCamp’s [Legacy Full-Stack Developer]({fcc[0]['url']}) certification on August 26, 2026. The certificate estimates a workload of **1,800 hours**.")
    study="\n".join(f"- [{u['name'].replace(' | ',' · ')}]({u['url']}) · {u['school']} · {u['courses']} {tr('cursos','courses')}" for u in training["specializations"])
    all_credentials="\n".join(f"- [{item['name']}]({item['url']}) · {issued(item['date'],lang)}" for item in fcc)
    gallery="\n".join(f"- [{ex[lang]}]({ex['url']}) · {ex['tools'][lang]}" for ex in training["examples"])
    more_courses="\n".join(f"- [{c[lang]}]({c['url']}) · {c['school']} · {c['year']}" for c in training["courses"])
    ms=training["microsoft"]
    def learn_link(item):
        return f'[{item[lang]}]({item[tr("url","en_url")]})'
    def module_list(key):
        return "\n".join(f"- {learn_link(item)} · {issued(item['date'],lang)}" for item in reversed(ms[key]))
    paths="\n".join(f"- {learn_link(p)}" for p in ms["paths"])
    plan=learn_link(ms["plan"])
    ms_summary=tr(f"El 18 de julio de 2026 completé los dos hitos del plan {plan}. Obtuve **4 trofeos de rutas** y **29 insignias de módulos** en Microsoft Learn.",
        f"On July 18, 2026, I completed both milestones of the {plan} learning plan. I earned **4 learning path trophies** and **29 module badges** on Microsoft Learn.")
    skills=tr("En Azure trabajé con análisis de texto, traducción y agentes de voz en Microsoft Foundry. Con C# y .NET programé ejercicios de consola para procesar matrices y calcular calificaciones y promedios.",
        "In Azure I worked with text analysis, translation and voice agents in Microsoft Foundry. In C# and .NET I wrote console exercises to process arrays and calculate grades and GPAs.")
    ms_block=f"""### Microsoft Learn

{ms_summary}

{skills}

**{tr("Rutas completadas","Completed learning paths")}**

{paths}

<details>
<summary>{tr("7 módulos de Azure y Microsoft Foundry","7 Azure and Microsoft Foundry modules")}</summary>

{module_list("azure")}

</details>

<details>
<summary>{tr("22 módulos de C#, .NET y Visual Studio Code","22 C#, .NET and Visual Studio Code modules")}</summary>

{module_list("csharp")}

</details>"""
    training_block=f"""## {education}

{star}

**{tr('Especializaciones universitarias en Coursera','University specializations on Coursera')}**

{study}

<details>
<summary>{tr('Ver las 17 certificaciones de freeCodeCamp','View all 17 freeCodeCamp certifications')}</summary>

{all_credentials}

</details>

<details>
<summary>{tr('Cursos de IA, algoritmos y arquitectura de software','AI, algorithms and software architecture courses')}</summary>

{more_courses}

</details>

### [{tr('Prácticas con código en FullStack','Code samples from FullStack')}]({training['fullstack']})

{gallery}

{ms_block}"""
    line1=tr("Proyecto","Project")
    line2=tr("Aporte","Contribution")
    line3=tr("Herramientas","Tools")
    sample={
        "interiores":tr("Integré el procesamiento local de fotos en Linux con un visor 3D. El ensayo alineó las 72 vistas de una sala sintética.","Integrated local image processing on Linux with a 3D viewer. The test aligned all 72 views of a synthetic room."),
        "tailingslab":tr("Desarrollé un piloto que compara 42 planes de mezcla y cierre con límites de agua y espacio para relaves. Los datos son sintéticos.","Built a pilot comparing 42 blending and closure plans under freshwater and tailings storage limits using synthetic data."),
        "simulador":tr("Integré seis fases de minado en un visor 3D para evaluar escenarios económicos.","Integrated six mining phases in a 3D viewer for economic scenario analysis."),
        "observatorio":tr("Publiqué un [mapa con doce casos](https://ddev1822.github.io/Conflictos_Mineros/) y sus fuentes documentales.","Published a [map of twelve cases](https://ddev1822.github.io/Conflictos_Mineros/) with documentary sources."),
        "genesis":tr("Dirijo el desarrollo de un campus de formación minera. Probamos las evaluaciones localmente con datos simulados.","I lead the development of a mining education platform. We tested assessments locally with synthetic data."),
        "planmin":tr("Guié a cinco equipos que programaron algoritmos de exploración. Obtuve el **2.º puesto en DOCENTEMENTE**.","Coached five teams writing exploration algorithms. Earned **2nd place in DOCENTEMENTE**."),
        "flujo":tr("Comparé ocho planes de extracción y comprobé su factibilidad bajo restricciones comunes.","Compared eight extraction schedules under a shared set of feasibility constraints."),
    }
    shortnames={"observatorio":tr("Observatorio minero","Mining Observatory"),"genesis":"GÉNESIS · DS LearnLab"}
    shown=[]
    content=[]
    for p in projects:
        title,cat,pitch,job,detail,state=p[lang]
        k=p["key"]
        stack=tools(p,lang)
        detail_url=site+tr("","en/")+p["page"] if link_pages and p.get("page") else ""
        if k in sample:
            name=shortnames.get(k,title)
            if detail_url:
                name=f'[{name}]({detail_url}#simulador)'
            if k=="interiores":
                name=f'[{name}]({site+tr("casos.html","en/projects.html")}#interiores)' if link_pages else name
            if k in ('observatorio','planmin'):
                name=f'[{name}]({p["links"][-1][2]})'
            shown.append("| "+name+" | "+sample[k]+" | "+", ".join(stack[:3])+" |")
        links=' · '.join(f"[{tr(a,b)}]({dest})" for a,b,dest in p.get('links',[]))
        if detail_url:
            links=" · ".join(filter(None,[links,f"[{tr('Probar simulador','Try simulator')}]({detail_url}#simulador)",f"[{tr('Comparar escenarios','Compare scenarios')}]({detail_url}#escenarios)"]))
        media=""
        if p.get("screens"):
            screen=p["screens"][0]
            src="docs/recursos/productos/"+screen["file"]
            more_views=" · ".join(f"[{im[lang][0]}](docs/recursos/productos/{im['file']})" for im in p["screens"])
            media=f"[![{screen[lang][1]}]({src})]({src})\n\n{more_views}\n\n"
        content.append(f"## {title}\n\n**{cat}** · {state}\n\n{media}{job}\n\n{detail}\n\n"+" · ".join("`"+t+"`" for t in stack)+(f"\n\n{links}" if links else ""))
    table="\n".join(shown)
    save(root/f_profile,f"""![Danny Valderrama · {tr('Minería, software y docencia','Mining, software and teaching')}](docs/recursos/{cover})

{feature_link}[{find}]({f_catalog}) · {cv_link} · [LinkedIn]({li}) · [ORCID]({orcid}) · [{language}]({f_other})

{intro}

## {articles}

| {line1} | {line2} | {line3} |
| --- | --- | --- |
{table}

**[{view} →]({f_catalog})**

## {quick}

{body}

{more}

```sh
cd docs/ejemplo
python ley_corte.py
```

[{tr('Código en Python','Python code')}](docs/ejemplo/ley_corte.py) · [{tr('Datos sintéticos','Synthetic data')}](docs/ejemplo/bloques.csv) · [{tr('Pruebas','Tests')}](pruebas/test_corte.py)

{training_block}

## {bio}

{upn}

{cv_link} · [LinkedIn]({li})
""")
    heading=tr("Proyectos y herramientas","Projects and tools")
    general=tr("Esta selección reúne proyectos de minería, educación, cartografía y audio. En los desarrollos de acceso restringido describo mi aporte y las herramientas utilizadas. Los enlaces de código llevan a recursos públicos.",
        "Selected work across mining, education, mapping and audio. For restricted projects, I describe my contribution and the tools used. Source links lead to public resources.")
    save(root/f_catalog,f"# {heading}\n\n{feature_link}[{tr('Volver al perfil','Back to profile')}]({f_profile})\n\n{general}\n\n"+"\n\n".join(content))

if __name__=="__main__":
    profile("es")
    profile("en")


"""Ficha pública del piloto. Los tres escenarios son resultados precalculados."""
from html import escape as h


def overview(project, lang, static, icon):
    def tr(es, en):
        return es if lang == "es" else en

    def num(n):
        return f"{n:,}".replace(",", tr(".", ","))

    name, topic, question, description, _, state = map(h, project[lang])

    def capture(index, caption):
        photo = project["screens"][index]
        src = f'{static}productos/{photo["file"]}'
        label = tr("Ampliar", "Enlarge")
        tab = tr("abre en otra pestaña", "opens in a new tab")
        loading = "eager" if index == 0 else "lazy"
        return f"""<figure>
          <a href="{src}" target="_blank" rel="noopener">
            <img loading="{loading}" src="{src}" width="{photo['width']}" height="{photo['height']}" alt="{h(photo[lang][1])}">
            <span>{label} {icon('out')}<span class="sr">({tab})</span></span>
          </a>
          <figcaption>{caption}</figcaption>
        </figure>"""

    mine = capture(0, tr("Vista de la mina con acceso directo a la obra de cierre.",
                         "Mine view with direct access to the closure site."))
    chart = capture(1, tr("Las cruces señalan los planes descartados. Los importes en dólares son simulados.",
                          "Crosses identify rejected plans. All dollar amounts are simulated."))
    scenarios = [
        (68000, 28, tr("55 % de A y 45 % de B · Acceso directo", "55% A and 45% B · Direct access"),
         tr("Reservar la vía directa deja 65.500 m³ para relaves. La mezcla elegida ocupa 65.300 m³ y deja 200 m³ disponibles.",
            "Reserving direct access leaves 65,500 m³ for tailings. The preferred blend uses 65,300 m³, leaving 200 m³ free.")),
        (66000, 21, tr("60 % de A y 40 % de B · Con remanejo", "60% A and 40% B · Rehandling"),
         tr("Al plan de acceso directo con 55 % de A le faltan 1.800 m³. Ahora conviene trasladar la cobertura en dos etapas. La nueva mezcla deja unos 159 m³ disponibles.",
            "The direct route with 55% A falls short by 1,800 m³. Moving the cover material in two stages is now preferable. The new blend leaves about 159 m³ free.")),
        (58000, 0, tr("Ningún plan cumple ambos límites", "No plan meets both limits"),
         tr("Incluso la mezcla que genera menos relaves necesita unos 59.921 m³. Cambiar de ruta no basta para procesar las 100.000 t previstas.",
            "Even the blend producing the least tailings needs about 59,921 m³. Switching routes alone cannot accommodate the planned 100,000 tonnes.")),
    ]
    controls, results = [], []
    for capacity, count, plan, reason in scenarios:
        key = f"cap-{capacity}"
        checked = " checked" if not controls else ""
        controls.append(f"""<input class="sr" id="{key}" type="radio" name="capacity" value="{capacity}" aria-controls="plan-{capacity}"{checked}>
          <label for="{key}">{num(capacity)}</label>""")
        total = tr(f"{count} de 42 planes viables", f"{count} of 42 plans feasible")
        blend, _, route = plan.partition(" · ")
        heading = f"{blend} <span>{route}</span>" if route else blend
        results.append(f"""<div id="plan-{capacity}">
          <p class="tl-count">{total}</p>
          <h3>{heading}</h3><p>{reason.replace(' m³', '&nbsp;m³')}</p>
        </div>""")
    compare = tr("Comparar escenarios", "Compare scenarios")
    tags = "".join(f"<li>{h(tool)}</li>" for tool in project["tools"])
    return f"""
    <section class="tl-intro">
      <div class="wrap tl-grid">
        <div>
          <p class="meta">{topic}</p>
          <h1>{name}<span>.</span></h1>
          <h2>{question}</h2>
          <p>{description}</p>
          <div class="tl-actions"><a class="primary" href="#escenarios">{compare} {icon('down')}</a>
            <span>{state}</span></div>
        </div>
        {mine}
      </div>
    </section>
    <section class="wrap tl-grid" id="escenarios" aria-labelledby="tl-compare">
      <div>
        <p class="meta">{tr("Tres escenarios precalculados", "Three precomputed scenarios")}</p>
        <h2 id="tl-compare">{tr("¿Cuándo cambia la ruta?", "When does the route change?")}</h2>
        <p>{tr("Los dos acopios tienen la misma ley, pero responden de forma distinta al procesamiento. Para tratar 100.000 t por semana, la planta dispone de 34.000 m³ de agua fresca. Reservar el acceso directo a la obra ocupa 2.500 m³ del depósito.", "The two stockpiles have the same grade but respond differently to processing. The plant has 34,000 m³ of fresh water to treat 100,000 tonnes each week. Direct access to the closure site takes up 2,500 m³ of storage.")}</p>
        <p>{tr("Cambia la capacidad y observa qué plan queda primero. El modelo resta del margen semanal el costo adicional de trasladar la cobertura en dos etapas, actualizado a una tasa real anual del 10 %.", "Change the storage capacity to see which plan ranks first. The model subtracts the extra cost of moving cover material twice from the weekly plant margin, discounting that cost at a real annual rate of 10%.")}</p>
      </div>
      <fieldset>
        <legend>{tr("Capacidad bruta del depósito (m³)", "Gross storage capacity (m³)")}</legend>
        <div class="tl-options">
          {''.join(controls)}
          <div class="tl-results" aria-live="polite" aria-atomic="true">{''.join(results)}</div>
        </div>
      </fieldset>
    </section>
    <section class="tl-chart">
      <div class="wrap">
        <p class="meta">{tr("Escenario inicial · 68.000 m³", "Initial scenario · 68,000 m³")}</p>
        <h2>{tr("Los 42 planes de la semana", "All 42 weekly plans")}</h2>
        {chart}
        <div class="tl-stack">
          <div><h3>{tr("Herramientas utilizadas","Tools used")}</h3><ul class="tools">{tags}</ul></div>
          <img src="{static}drillstone.png" loading="lazy" width="191" height="41" alt="DrillStone">
        </div>
      </div>
    </section>"""

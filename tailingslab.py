"""Ficha pública del piloto con resultados sintéticos precalculados."""
from decimal import Decimal
from html import escape as h
from simulador import simulator


def overview(project, lang, static, icon):
    def tr(es, en):
        return es if lang == "es" else en

    def num(n):
        return f"{n:,}".replace(",", tr(".", ","))

    # Diferencias en USD del piloto a 68.000 m³. Redondear después de comparar.
    direct_10 = Decimal("71027.695372")
    direct_16 = Decimal("64388.267730")
    rehandling = Decimal("64532.688744")
    lead_10 = direct_10 - rehandling
    lead_16 = rehandling - direct_16

    def usd(amount):
        formatted = f"{amount:,.2f}"
        return tr(formatted.translate(str.maketrans(",.", ".,")), formatted)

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
          <div class="tl-actions"><a class="primary" href="#simulador">{tr("Probar simulador", "Try simulator")} {icon('down')}</a>
            <a class="tl-more" href="#escenarios">{compare} {icon('down')}</a>
            <span>{state}</span></div>
        </div>
        {mine}
      </div>
    </section>
    {simulator(tr, icon)}
    <section class="wrap tl-grid" id="escenarios" aria-labelledby="tl-compare">
      <div>
        <p class="meta">{tr("Capacidad del depósito · Tasa fija del 10 %", "Storage capacity · Fixed rate of 10%")}</p>
        <h2 id="tl-compare">{tr("¿Cuándo cambia la ruta?", "When does the route change?")}</h2>
        <p>{tr("Los dos acopios tienen la misma ley, pero responden de forma distinta al procesamiento. Para tratar 100.000 t por semana, la planta dispone de 34.000 m³ de agua fresca. Reservar el acceso directo a la obra ocupa 2.500 m³ del depósito.", "The two stockpiles have the same grade but respond differently to processing. The plant has 34,000 m³ of fresh water to treat 100,000 tonnes each week. Direct access to the closure site takes up 2,500 m³ of storage.")}</p>
        <p>{tr("Elige una capacidad para comparar los tres escenarios precalculados. El modelo resta del margen semanal de planta el valor presente del costo de cierre que depende de la ruta.", "Choose a capacity to explore three precomputed scenarios. The model subtracts the present value of the route-dependent closure cost from the weekly plant margin.")}</p>
        <a class="tl-jump" href="#tasa">{tr("Ver qué cambia con la tasa", "See how the rate affects the result")} {icon('down')}</a>
      </div>
      <fieldset>
        <legend>{tr("Capacidad bruta del depósito (m³)", "Gross storage capacity (m³)")}</legend>
        <div class="tl-options">
          {''.join(controls)}
          <div class="tl-results" aria-live="polite" aria-atomic="true">{''.join(results)}</div>
        </div>
      </fieldset>
    </section>
    <section class="tl-rates" id="tasa" aria-labelledby="tl-rate-title">
      <div class="wrap tl-grid">
        <div>
          <p class="meta">{tr("Tasa de descuento real anual", "Real annual discount rate")}</p>
          <h2 id="tl-rate-title">{tr("¿Por qué cambia la mezcla si el depósito sigue igual?", "Why does the blend change if storage stays the same?")}</h2>
          <p>{tr("Con 68.000 m³ de capacidad y 34.000 m³ de agua fresca, los mismos 28 planes son viables. Al 10 %, conviene el acceso directo con 55 % del acopio A.", "With 68,000 m³ of storage and 34,000 m³ of fresh water, the same 28 plans remain feasible. At 10%, the best plan reserves direct access and uses 55% from stockpile A.")}</p>
          <p>{tr("Con remanejo, la cobertura se traslada otra vez en el tercer año. Al 16 %, ese pago futuro pesa menos en el valor de hoy. Gana la mezcla con 75 % de A y remanejo por", "Rehandling means moving the cover material again in year three. At 16%, that future cost has a lower present value. The 75% A blend with rehandling takes the lead by")} <strong>US$&nbsp;{usd(lead_16)}</strong>.</p>
        </div>
        <div class="tl-comparison">
          <table aria-describedby="tl-base">
            <caption>{tr("Valor adicional frente al plan base (US$)", "Value above the baseline plan (US$)")}</caption>
            <thead><tr><th scope="col">Plan</th>
              <th scope="col">{tr("10 %", "10%")}</th><th scope="col">{tr("16 %", "16%")}</th></tr></thead>
            <tbody>
              <tr><th scope="row">{tr("55 % de A", "55% A")}<span>{tr("Acceso directo", "Direct access")}</span></th>
                <td class="tl-best">{usd(direct_10)}<span>{tr("Mejor plan", "Best plan")}</span></td><td>{usd(direct_16)}</td></tr>
              <tr><th scope="row">{tr("75 % de A", "75% A")}<span>{tr("Remanejo", "Rehandling")}</span></th>
                <td>{usd(rehandling)}</td><td class="tl-best">{usd(rehandling)}<span>{tr("Mejor plan", "Best plan")}</span></td></tr>
            </tbody>
            <tfoot><tr><th scope="row">{tr("Ventaja", "Lead")}</th><td>{usd(lead_10)}</td><td>{usd(lead_16)}</td></tr></tfoot>
          </table>
          <p id="tl-base">{tr("La base usa 40 % de A con remanejo y se valora a cada tasa. Los importes simulan una semana de planta y una sola obra de cierre.", "The baseline uses 40% A with rehandling and is valued at each rate. Figures simulate one week of plant operations and a single closure project.")}</p>
        </div>
      </div>
    </section>
    <section class="tl-chart">
      <div class="wrap">
        <p class="meta">{tr("Escenario inicial · 68.000 m³ · Tasa del 10 %", "Initial scenario · 68,000 m³ · 10% rate")}</p>
        <h2>{tr("Los 42 planes de la semana", "All 42 weekly plans")}</h2>
        {chart}
        <div class="tl-stack">
          <div><h3>{tr("Herramientas utilizadas","Tools used")}</h3><ul class="tools">{tags}</ul></div>
          <img src="{static}drillstone.png" loading="lazy" width="191" height="41" alt="DrillStone">
        </div>
      </div>
    </section>"""

"""Interactive, offline teaching example for the bilingual project page."""


def simulator(tr, icon):
    def slider(key, label, low, high, step, value):
        return f"""<div class="lab-slider">
          <label for="lab-{key}">{label}</label><output id="lab-{key}-out" for="lab-{key}"></output>
          <input type="range" id="lab-{key}" min="{low}" max="{high}" step="{step}" value="{value}">
        </div>"""

    def metric(key, label):
        return f"""<div class="lab-metric" id="lab-{key}">
          <div><b>{label}</b><span></span></div>
          <div class="lab-gauge" aria-hidden="true"><i></i></div><small></small>
        </div>"""

    return f"""<section id="simulador" aria-labelledby="lab-title">
      <div class="wrap">
        <noscript><p>{tr('Activa JavaScript para usar el simulador o consulta los escenarios de abajo.', 'Enable JavaScript for the simulator or explore the scenarios below.')}</p></noscript>
        <div id="lab-interactive" hidden>
          <div class="lab-heading">
            <div>
              <p class="meta">{tr("DS TailingsLab · Datos sintéticos", "DS TailingsLab · Synthetic data")}</p>
              <h2 id="lab-title">{tr("Simulador de mezcla y cierre","Blending and closure simulator")}</h2>
            </div>
            <button type="button" id="lab-reset">{tr("Reiniciar", "Reset")} ↺</button>
          </div>
          <p class="lab-instruction">{tr("Combina dos acopios para procesar 100.000 t en una semana. Prueba otra ruta para la cobertura y comprueba si alcanza el espacio para los relaves.", "Blend two stockpiles to process 100,000 tonnes in a week. Try a different route for the cover material and check whether the tailings fit.")}</p>
          <div class="lab-dashboard">
            <div class="lab-controls">
              {slider("mix",tr("Mezcla de acopios", "Stockpile blend"),0,100,5,40)}
              <div class="lab-route" role="group" aria-labelledby="lab-route-label">
                <b id="lab-route-label">{tr("Ruta de la cobertura", "Cover material route")}</b>
                <div>
                  <input class="sr" type="radio" name="lab-route" id="lab-rehandle" checked>
                  <label for="lab-rehandle">{tr("Remanejo","Rehandling")}</label>
                  <input class="sr" type="radio" name="lab-route" id="lab-direct">
                  <label for="lab-direct">{tr("Acceso directo","Direct access")}</label>
                </div>
                <p id="lab-route-hint"></p>
              </div>
              {slider("capacity",tr("Capacidad bruta","Gross capacity"),58000,74000,500,68000)}
              {slider("water",tr("Agua fresca máxima","Freshwater limit"),24000,40000,500,34000)}
              {slider("rate",tr("Tasa real anual","Real annual rate"),0,20,1,10)}
            </div>
            <div class="lab-view">
              <div class="lab-view-head">
                <strong id="lab-status" role="status"></strong>
                <div>
                  <button id="lab-left" type="button" aria-label="{tr("Girar mina a la izquierda","Rotate mine left")}">↶</button>
                  <button id="lab-right" type="button" aria-label="{tr("Girar mina a la derecha","Rotate mine right")}">↷</button>
                </div>
              </div>
              <canvas id="lab-mine" role="img" aria-label="{tr('Vista esquemática de la mezcla y la ruta seleccionadas, sin escala','Schematic view of the selected blend and route, not to scale')}"></canvas>
              <div class="lab-balances">
                {metric("storage",tr("Relaves", "Tailings"))}
                {metric("fresh",tr("Agua fresca", "Fresh water"))}
              </div>
            </div>
            <div class="lab-result">
              <div>
                <p class="meta">{tr("Tu selección","Your selection")}</p>
                <strong id="lab-selection"></strong>
                <span id="lab-current"></span>
              </div>
              <div aria-live="polite" aria-atomic="true">
                <p class="meta" id="lab-feasible"></p>
                <strong id="lab-winner"></strong>
                <span id="lab-net"></span>
              </div>
              <button id="lab-use" type="button" class="primary">{tr("Usar mejor plan","Use best plan")} {icon('up')}</button>
            </div>
          </div>
          <p class="lab-note" id="lab-note"></p>
          <div class="lab-bottom">
            <details id="lab-options">
              <summary>{tr("Comparar los 42 planes", "Compare all 42 plans")}</summary>
              <div class="lab-plot">
                <h3>{tr("Valor frente al plan base (US$)", "Value relative to the baseline (US$)")}</h3>
                <div class="lab-legend">
                  <span>● {tr("Acceso directo","Direct access")}</span><span>◆ {tr("Remanejo","Rehandling")}</span>
                  <span>× {tr("Descartado","Excluded")}</span><span>◎ {tr("Tu selección","Your selection")}</span>
                </div>
                <svg id="lab-chart" role="img" aria-label="{tr("Comparación de planes por aporte de A. Datos en la tabla siguiente.", "Plan values by share of A. Data in the table below.")}"></svg>
                <p>{tr("Aporte del acopio A (%)", "Stockpile A share (%)")}</p>
              </div>
              <div class="lab-list">
                <table>
                  <caption>{tr("Selecciona una mezcla para verla en la mina. Las cifras son diferencias frente a la base.", "Select a blend to view it in the mine. Amounts are differences from the baseline.")}</caption>
                  <thead><tr><th scope="col">{tr("Acopio A", "Stockpile A")}</th><th scope="col">{tr("Ruta", "Route")}</th>
                  <th scope="col">{tr("Estado", "Status")}</th><th scope="col">Δ US$</th></tr></thead>
                  <tbody id="lab-rows"></tbody>
                </table>
              </div>
            </details>
            <button type="button" id="lab-csv">{tr("Descargar CSV", "Download CSV")} {icon('down')}</button>
          </div>
          <details id="lab-review">
            <summary>{tr("Revisión técnica", "Technical review")}</summary>
            <div class="lab-review-grid">
              <div><h3>{tr("Tu selección", "Your selection")}</h3><dl id="lab-selected-review"></dl></div>
              <div><h3>{tr("Mejor plan viable", "Best feasible plan")}</h3><dl id="lab-best-review"></dl></div>
            </div>
            <p class="lab-note">{tr("El valor del plan es el margen de planta menos el costo de cierre que cambia con la ruta, a valor presente. Se compara con la base antes de redondear. Solo para fines educativos.", "Plan value equals the plant margin less the present value of the route-dependent closure cost. Comparisons use unrounded amounts. For educational use only.")}</p>
          </details>
        </div>
      </div>
    </section>"""

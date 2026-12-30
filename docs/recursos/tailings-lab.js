/* Interactive DS TailingsLab teaching example. No server, storage or network. */
(() => {
  "use strict";
  const $ = id => document.getElementById("lab-" + id);
  const es = document.documentElement.lang === "es";
  const tr = (a,b) => es ? a : b;
  const number = (value, places = 0) => {
    const [whole, fraction] = Math.abs(value).toFixed(places).split(".");
    return (value < 0 ? "−" : "") + whole.replace(/\B(?=(\d{3})+(?!\d))/g, tr(".", ",")) +
      (places ? tr(",", ".") + fraction : "");
  };
  const percent = v => v + tr(" %", "%");
  const volume = v => number(v) + " m³";
  const route = r => r.open ? tr("Acceso directo","Direct access") : tr("Remanejo","Rehandling");
  const amount = r => (r.delta > 0 ? "+" : "") + "US$ " + number(r.delta, 2);
  const blend = r => percent(r.mix) + tr(" de A · "," A · ") + route(r);
  const status = r => r.feasible ? tr("Viable","Feasible") :
    r.volume > r.limit ? (r.water > r.waterLimit ? tr("Excede ambos límites","Both limits exceeded") :
      tr("Falta espacio","Storage exceeded")) : tr("Falta agua","Water limit exceeded");
  const inputs = ["mix","capacity","water","rate"];
  const canvas = $("mine");
  let state, result, angle = 0, frame;

  function draw() {
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(() => {
      const r = result.selected;
      window.drawTailingsMine(canvas, {...r, capacity:r.limit, angle});
    });
  }

  function balance(id, used, limit) {
    const el = $(id);
    const excess = used > limit;
    el.classList.toggle("lab-excess", excess);
    el.querySelector("span").textContent = number(used) + " / " + volume(limit);
    el.querySelector("i").style.width = Math.min(100, 100 * used / limit) + "%";
    el.querySelector("small").textContent = (excess ? tr("Exceso de ", "Over by ") : tr("Margen de ", "Remaining ")) +
      volume(Math.abs(limit-used));
  }

  function review(id, row) {
    const box = $(id);
    if (!row) {
      box.textContent = tr("Ningún plan viable","No feasible plan");
      return;
    }
    box.replaceChildren();
    for (const [label, value] of [
      ["Plan", blend(row)],
      [tr("Estado","Status"), status(row)],
      [tr("Cobre recuperado","Recovered copper"), number(row.cu,2) + " t"],
      [tr("Oro recuperado","Recovered gold"), number(row.au,2) + " oz"],
      [tr("Margen de planta","Plant margin"), "US$ " + number(row.margin,2)],
      [tr("Cierre a valor presente","Closure at present value"), "US$ " + number(row.closure,2)],
      [tr("Valor del plan","Plan value"), row.feasible ? "US$ " + number(row.value,2) : "—"]
    ]) {
      const dt = document.createElement("dt"), dd = document.createElement("dd");
      dt.textContent = label;
      dd.textContent = value;
      box.append(dt,dd);
    }
  }

  function chart() {
    if (!$("options").open) return;
    const svg = $("chart");
    const w = svg.clientWidth, h = svg.clientHeight;
    if (!w || !h) return;
    const left = w < 390 ? 61 : 77;
    const x = n => left + n * (w-left-18) / 100;
    const high = result.rows.some(r => r.delta > 100000) ? 200000 : 100000;
    const y = value => 13 + (high-value)/(high+300000) * (h-42);
    const parts = [];
    for (let v=-300000;v<=high;v+=100000) {
      const at = y(v);
      parts.push(`<line x1="${left}" x2="${w-12}" y1="${at}" y2="${at}" stroke="${v ? "#d8e6e3" : "#799b93"}"/>
        <text x="${left-9}" y="${at+4}" text-anchor="end">${number(v)}</text>`);
    }
    for (let n=0; n<=100; n+=w<560?25:10) {
      parts.push(`<text x="${x(n)}" y="${h-5}" text-anchor="middle">${n}</text>`);
    }
    for (const [i,row] of result.rows.entries()) {
      const mark = !row.feasible ? '<path d="M-3 -3L3 3M3 -3L-3 3" stroke="#647b7a" stroke-width="1.7"/>' :
        row.open ? '<circle r="3.6" fill="#00736a"/>' : '<path d="M0 -4L4 0L0 4L-4 0Z" fill="#bc4b17"/>';
      const ring = row===result.selected ? '<circle r="7" fill="none" stroke="#102e35" stroke-width="1.7"/>' : "";
      parts.push(`<g transform="translate(${x(row.mix)},${y(row.delta)})" data-index="${i}">
        <title>${blend(row)} · ${status(row)} · ${amount(row)}</title>
        ${ring}${mark}<circle r="5" fill="transparent"/></g>`);
    }
    svg.innerHTML = parts.join("");
  }

  function updateTable() {
    if (!$("options").open) return;
    chart();
    const rows = document.createDocumentFragment();
    for (const [i,r] of result.rows.entries()) {
      const row = document.createElement("tr");
      if (r === result.selected) row.className = "lab-selected";
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = percent(r.mix);
      btn.setAttribute("aria-label", tr("Probar ","Try ") + blend(r));
      btn.setAttribute("aria-pressed", String(r === result.selected));
      btn.dataset.index = i;
      row.insertCell().append(btn);
      row.insertCell().textContent = route(r);
      row.insertCell().textContent = r === result.best ? tr("Mejor plan","Best plan") : status(r);
      row.insertCell().textContent = r.feasible ? number(r.delta,2) : "—";
      rows.append(row);
    }
    $("rows").replaceChildren(rows);
  }

  function refresh() {
    state = {mix:+$("mix").value, open:$("direct").checked, capacity:+$("capacity").value,
      waterLimit:+$("water").value, rate:+$("rate").value};
    result = TailingsExample.compare(state);
    const {best, selected:r, base, feasibleCount} = result;
    const labels = {mix:"A " + percent(r.mix) + " · B " + percent(100-r.mix),
      capacity:volume(state.capacity), water:volume(state.waterLimit), rate:percent(state.rate)};
    for (const id of inputs) {
      $(id+"-out").textContent = labels[id];
      $(id).setAttribute("aria-valuetext",labels[id]);
      const slider = $(id);
      slider.style.setProperty("--filled", 100 * (slider.value - slider.min) / (slider.max - slider.min) + "%");
    }
    $("route-hint").textContent = r.open ?
      tr("La vía ocupa 2.500 m³. La cobertura llega en un solo traslado.",
         "The road takes up 2,500 m³. The cover material moves once.") :
      tr("No se reserva espacio para la vía. La cobertura se traslada de nuevo en el tercer año.",
         "All storage is available. The cover material moves again in year three.");
    $("status").textContent = status(r);
    $("status").classList.toggle("lab-excess", !r.feasible);
    balance("storage", r.volume, r.limit);
    balance("fresh", r.water, r.waterLimit);
    $("selection").textContent = r.feasible ? amount(r) : tr("Plan descartado","Plan excluded");
    $("current").textContent = blend(r);
    $("feasible").textContent = tr("Mejor plan · ","Best plan · ") + feasibleCount + tr(" de 42 viables"," of 42 feasible");
    $("winner").textContent = best ? amount(best) : tr("Ningún plan viable","No feasible plan");
    $("net").textContent = best ? blend(best) : tr("Revisa el agua y la capacidad.","Check the water and storage limits.");
    $("use").disabled = !best || r === best;
    $("use").firstChild.nodeValue = !best ? tr("Sin alternativa ","No alternative ") :
      r === best ? tr("Mejor plan aplicado ","Best plan applied ") : tr("Usar mejor plan ","Use best plan ");
    $("note").classList.toggle("lab-warning",!base.feasible);
    $("note").textContent = (base.feasible ? "" : tr("La base no cumple los límites y solo sirve como referencia teórica. ",
      "The baseline is infeasible and serves only as a theoretical reference. ")) +
      tr("Diferencias simuladas frente al 40 % de A con remanejo, a la tasa elegida. Incluyen una semana de planta y una sola obra de cierre.",
         "Simulated differences from 40% A with rehandling at the selected rate. Includes one week of plant operations and one closure project.");
    review("selected-review", r);
    review("best-review", best);
    updateTable();
    draw();
  }

  function usePlan(plan) {
    if (!plan) return;
    $("mix").value = plan.mix;
    $(plan.open ? "direct" : "rehandle").checked = true;
    refresh();
    $("mix").focus({preventScroll:true});
    document.getElementById("simulador").scrollIntoView({block:"start"});
  }
  function turn(step) {
    angle = Math.max(-20, Math.min(20,angle + step));
    $("left").disabled = angle === -20;
    $("right").disabled = angle === 20;
    draw();
  }
  function download() {
    const columns = tr("A_pct;B_pct;Ruta;Capacidad_m3;Limite_relaves_m3;Relaves_m3;Limite_agua_m3;Agua_m3;Tasa_pct;Viable;Diferencia_teorica_USD;Mejor;Base_viable;Origen",
      "A_pct;B_pct;Route;Capacity_m3;Tailings_limit_m3;Tailings_m3;Water_limit_m3;Water_m3;Rate_pct;Feasible;Theoretical_delta_USD;Best;Baseline_feasible;Source");
    const yes = flag => flag ? tr("Sí","Yes") : "No";
    const decimal = v => v.toFixed(6).replace(".",tr(",","."));
    const rows = result.rows.map(r => [r.mix,100-r.mix,route(r),state.capacity,r.limit,decimal(r.volume),
      r.waterLimit,r.water,state.rate,yes(r.feasible),decimal(r.delta),yes(r === result.best),yes(result.base.feasible),
      tr("Sintético","Synthetic")].join(tr(";",",")));
    const csv = [columns.replaceAll(";",tr(";",",")),...rows].join("\r\n");
    const url = URL.createObjectURL(new Blob(["\uFEFF"+csv],{type:"text/csv;charset=utf-8"}));
    const a = document.createElement("a");
    a.href = url;
    a.download = "DS-TailingsLab-" + tr("42-planes-sinteticos","42-synthetic-plans") + ".csv";
    a.click();
    setTimeout(() => URL.revokeObjectURL(url),3000);
  }

  for (const id of [...inputs,"rehandle","direct"]) $(id).addEventListener("input",refresh);
  $("use").addEventListener("click", () => usePlan(result.best));
  $("left").addEventListener("click", () => turn(-10));
  $("right").addEventListener("click", () => turn(10));
  $("csv").addEventListener("click",download);
  $("options").addEventListener("toggle", updateTable);
  $("options").addEventListener("click",event => {
    const button = event.target.closest("[data-index]");
    if (button) usePlan(result.rows[Number(button.dataset.index)]);
  });
  $("reset").addEventListener("click",() => {
    for (const id of inputs) $(id).value = $(id).defaultValue;
    $("rehandle").checked = true;
    $("options").open = false;
    $("review").open = false;
    turn(-angle);
    refresh();
  });
  $("interactive").hidden = false;
  refresh();
  new ResizeObserver(draw).observe(canvas);
  new ResizeObserver(chart).observe($("chart"));
})();

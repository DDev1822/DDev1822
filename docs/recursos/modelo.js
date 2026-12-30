/* Same fixture as docs/ejemplo/bloques.csv. All grades use hundredths of % Cu. */
(() => {
  "use strict";
  const canvas = document.querySelector("#campo");
  if (!canvas) return;
  const grades = JSON.parse(document.querySelector("#datos").textContent);
  const ctx = canvas.getContext("2d");
  const slider = document.querySelector("#corte");
  const label = document.querySelector("#valor");
  const count = document.querySelector("#cantidad");
  const avg = document.querySelector("#media");
  const tip = document.querySelector("#sonda");
  const es = document.documentElement.lang === "es";
  const fmt = new Intl.NumberFormat(es ? "es-PE" : "en-US", {
    minimumFractionDigits: 2, maximumFractionDigits: 2
  });
  function grade(n) {
    const value = fmt.format(n / 100);
    return es ? value.replace(".", ",") : value;
  }
  const palette = ["#237872","#168880","#27a397","#8bba96","#e3bd6a",
    "#f59445","#fa6d2c","#f25024","#e84019","#bf3322"];
  function tint(hex, factor) {
    const n = parseInt(hex.slice(1),16);
    return "rgb(" + [n>>16, (n>>8)&255,n&255]
      .map(v=> Math.min(255, Math.round(v*factor))).join(",") + ")";
  }
  function facet(points, color) {
    ctx.beginPath();
    for (const [i, pair] of points.entries()) {
      if (i === 0) ctx.moveTo(...pair); else ctx.lineTo(...pair);
    }
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
    ctx.strokeStyle = "rgba(17,44,52,.18)";
    ctx.lineWidth = .5;
    ctx.stroke();
  }
  let turns = 0;
  const tops = [];
  const dx = 13.7, dy = 6.05;
  const plot = (x, y, nx, ny) => [320+(x-y-(nx-ny)/2)*dx,101+(x+y)*dy];
  function draw(limit) {
    const nx = turns%2===0 ? 24:20, ny = 44-nx;
    ctx.setTransform(canvas.width/640,0,0,canvas.height/405,0,0);
    ctx.clearRect(0,0,640,405);
    tops.length = 0;
    const grid = (x,y,u,v) => {
      ctx.beginPath();
      ctx.moveTo(...plot(x,y,nx,ny));
      ctx.lineTo(...plot(u,v,nx,ny));
      ctx.stroke();
    };
    ctx.strokeStyle = "rgba(43,82,86,.17)";
    ctx.lineWidth = .75;
    ctx.setLineDash([2,3]);
    for(let j=-4;j<=ny+4;j+=2) grid(-4,j,nx+4,j);
    for(let i=-4;i<=nx+4;i+=2) grid(i,-4,i,ny+4);
    ctx.setLineDash([]);
    for(let i=0;i<nx;i++) {
      for(let j=0;j<ny;j++) {
        const [x,y] = [[i,j],[j,19-i],[23-i,19-j],[23-j,i]][turns];
        const value = grades[y*24+x];
        const kept = value>=limit;
        const h = kept ? 10+value*1.05 : 6+value*.12;
        const [cx,by] = plot(i+.5,j+.5,nx,ny);
        const cy = by-h;
        const w = dx-.3, d = dy-.12;
        const base = kept ? palette[Math.min(9, Math.max(0,Math.floor((value-37)/11)))] :
          (value<20?"#dfE6E4":value<40?"#ccd9d8":"#b3c8c7");
        const light = 1+((x*29+y*39)%9-4)*.012;
        facet([[cx-w,cy],[cx,cy+d],[cx,by+d],[cx-w,by]],tint(base,kept?.78:.85));
        facet([[cx,cy+d],[cx+w,cy],[cx+w,by],[cx,by+d]],tint(base,kept?.56:.72));
        facet([[cx-w,cy],[cx,cy-d],[cx+w,cy],[cx,cy+d]],tint(base,light));
        tops.push({cx,cy,by,x,y,value,kept});
      }
    }
  }
  function update() {
    const limit = Number(slider.value);
    let n=0, sum=0;
    for(const v of grades) { if (v>=limit) {n++;sum+=v;} }
    label.textContent = grade(limit)+" % Cu";
    slider.setAttribute("aria-valuetext",label.textContent);
    slider.style.setProperty("--filled",100*limit/Number(slider.max)+"%");
    count.textContent = n+" / "+grades.length;
    avg.textContent = n ? grade(Math.floor((2*sum+n)/(2*n)))+" % Cu" : "—";
    tip.hidden = true;
    draw(limit);
  }
  canvas.addEventListener("pointermove", event => {
    if (event.pointerType==="touch") return;
    const rect=canvas.getBoundingClientRect();
    const u=(event.clientX-rect.left)*640/rect.width, v=(event.clientY-rect.top)*405/rect.height;
    let hit=null;
    for(let i=tops.length-1;i>=0;i--) {
      const a=tops[i], du=Math.abs(a.cx-u)/dx;
      const delta=(1-du)*dy;
      if (du<=1 && a.cy-delta<=v && v<=a.by+delta) { hit=a;break; }
    }
    tip.hidden=!hit;
    if (!hit) return;
    tip.style.left=Math.max(19,Math.min(81,hit.cx/6.4))+"%";
    tip.style.top=Math.max(10,hit.cy/4.05)+"%";
    tip.textContent="("+hit.x+", "+hit.y+")  ·  "+grade(hit.value)+" % Cu";
  });
  canvas.addEventListener("pointerleave",()=>{ tip.hidden=true; });
  slider.addEventListener("input",update);
  document.querySelector("#rotar").addEventListener("click",()=>{
    turns=(turns+1)%4; update();
  });
  document.querySelector("#reiniciar").addEventListener("click",()=>{
    turns=0; slider.value=slider.defaultValue; update();
  });
  update();
})();

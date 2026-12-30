/* Navigation, keyboard-friendly project dialogs and project catalogue. */
(() => {
  "use strict";
  const $ = s=> document.querySelector(s);
  const menu = $("#hamburguesa");
  const nav = $("#nav");
  const compactMenu=matchMedia("(max-width:810px)");
  const picker=$(".study-nav"), toggle=$("#areas"), choices=$("#categorias");
  let hoverTimer, pinned=false;
  function openCategories(on,pin=false) {
    clearTimeout(hoverTimer);
    if(!toggle) return;
    pinned=on&&pin;
    choices.hidden=!on;
    toggle.setAttribute("aria-expanded",String(on));
  }
  function openMenu(on) {
    openCategories(false);
    menu.setAttribute("aria-expanded",String(on));
    nav.classList.toggle("open",on);
    if(on) nav.scrollTop=0;
  }
  if(toggle) {
    toggle.hidden=false;
    toggle.addEventListener("click",()=>openCategories(!pinned,true));
    picker.addEventListener("keydown",e=>{
      if(e.key!=="ArrowDown"&&e.key!=="ArrowUp") return;
      e.preventDefault();
      const entries=[...choices.querySelectorAll("a")];
      openCategories(true,true);
      const i=entries.indexOf(document.activeElement);
      const next=e.key==="ArrowDown" ? i+1 : (i<=0 ? entries.length-1 : i-1);
      entries[next%entries.length].focus();
    });
    picker.addEventListener("pointerenter",e=>{
      if(e.pointerType!=="mouse"||compactMenu.matches||pinned) return;
      clearTimeout(hoverTimer);
      hoverTimer=setTimeout(()=>openCategories(true),170);
    });
    picker.addEventListener("pointerleave",()=>{
      clearTimeout(hoverTimer);
      if(!pinned&&!choices.contains(document.activeElement))
        hoverTimer=setTimeout(()=>openCategories(false),160);
    });
  }
  menu.addEventListener("click",e=>{
    const opening=!nav.classList.contains("open");
    openMenu(opening);
    if(opening && e.detail===0) nav.querySelector("a")?.focus({preventScroll:true});
  });
  document.addEventListener("click",e=>{
    if(!menu.contains(e.target)&&!toggle?.contains(e.target)) openMenu(false);
  });
  document.addEventListener("keydown",e=>{
    if(e.key!=="Escape") return;
    if(choices&&!choices.hidden) {
      openCategories(false);toggle.focus();
    } else if(nav.classList.contains("open")) {
      openMenu(false);menu.focus();
    }
  });
  document.addEventListener("focusin",e=>{
    if(!picker?.contains(e.target)) openCategories(false);
    if(!menu.contains(e.target)&&!nav.contains(e.target)&&nav.classList.contains("open")) openMenu(false);
  });
  compactMenu.addEventListener?.("change",()=>openMenu(false));
  // Keep the current section visible to keyboard users and screen readers.
  const header = document.querySelector("header");
  const links = [...nav.querySelectorAll('a[href^="#"]')].filter(a=>!choices?.contains(a));
  const sections = links.map(a=>document.getElementById(a.hash.slice(1)));
  let current=null, frame=0;
  function updateNavigation() {
    frame=0;
    const mark=header.offsetHeight+40;
    let active=null, lastTop=-Infinity;
    sections.forEach((s,i)=>{
      const top=s.getBoundingClientRect().top;
      if (top<=mark && top>lastTop) {
        active=links[i]; lastTop=top;
      }
    });
    if(links.length && scrollY>0 && innerHeight+scrollY>=document.documentElement.scrollHeight-2) {
      const requested=links.findIndex(a=>a.hash===location.hash);
      const aligned=requested>=0&&sections[requested].getBoundingClientRect().top>=header.offsetHeight-2;
      active=aligned ? links[requested] : links[links.length-1];
    }
    header.classList.toggle("scrolled",scrollY>2);
    if (active!==current) {
      current?.removeAttribute("aria-current");
      active?.setAttribute("aria-current","location");
      current=active;
    }
  }
  function refreshNavigation(){
    if(!frame) frame=requestAnimationFrame(updateNavigation);
  }
  window.addEventListener("scroll",refreshNavigation,{passive:true});
  window.addEventListener("resize",refreshNavigation);
  window.addEventListener("hashchange",refreshNavigation);
  window.addEventListener("pageshow",refreshNavigation);
  if ("ResizeObserver" in window) new ResizeObserver(refreshNavigation).observe(document.body);
  // If scripting is off, all original screenshots remain accessible as links.
  function setupGalleries(root) {
    root.querySelectorAll(".gallery").forEach(gallery=>{
      const group=gallery.querySelector(".views");
      const buttons=[...group.querySelectorAll("button")];
      const pictures=[...gallery.querySelectorAll(".screen")];
      const show=index=>{
        pictures.forEach((picture,i)=>{
          picture.hidden=i!==index;
          buttons[i].setAttribute("aria-pressed",String(i===index));
        });
      };
      buttons.forEach((b,i)=>b.addEventListener("click",()=>show(i)));
      show(0);
      group.hidden=false;
    });
  }
  setupGalleries(document);
  updateNavigation();
  const dialog = $("#detalle");
  if (!dialog) return;
  const locale = $(".lang");
  const showAll = new URLSearchParams(location.search).get("proyectos")==="todos";
  const otherPage = locale.getAttribute("href") + (showAll ? "?proyectos=todos" : "");
  // Static links expose all four sections when scripting is disabled.
  const study=$("#formacion"), tablist=$(".study-menu");
  const tabs=[...tablist.querySelectorAll("a")];
  const panels=tabs.map(a=>document.getElementById(a.hash.slice(1)));
  const items=[...choices.querySelectorAll("a")];
  tablist.setAttribute("role","tablist");
  tabs.forEach((tab,i)=>{
    tab.setAttribute("role","tab");
    tab.setAttribute("aria-controls",panels[i].id);
    panels[i].setAttribute("role","tabpanel");
    panels[i].setAttribute("aria-labelledby",tab.id);
    panels[i].tabIndex=0;
  });
  function selectPanel(panel) {
    panels.forEach((el,i)=>{
      const active=el===panel;
      el.hidden=!active;
      tabs[i].tabIndex=active?0:-1;
      tabs[i].setAttribute("aria-selected",String(active));
      items[i].classList.toggle("selected",active);
    });
  }
  function syncSection() {
    const target=document.getElementById(location.hash.slice(1));
    const known=target?.matches("section, details.fold, #inicio, #arriba");
    const panel=target?.closest(".study-panel");
    if(panel||target===study||!tablist.querySelector('[aria-selected="true"]'))
      selectPanel(panel||panels[0]);
    if(known&&target.matches("details.fold")) target.open=true;
    locale.setAttribute("href",otherPage+(known?location.hash:""));
    refreshNavigation();
  }
  function studyTop() {
    // Keep the first part of the chosen category in view on short screens.
    return innerHeight<540 ? tablist : study;
  }
  function showCategory(link,replace=false) {
    const panel=document.getElementById(link.hash.slice(1));
    if(location.hash!==link.hash)
      history[replace?"replaceState":"pushState"](null,"",link.hash);
    syncSection();
    const fromMenu=picker.contains(link);
    openMenu(false);
    const top=studyTop();
    if(fromMenu || top.getBoundingClientRect().top<header.offsetHeight-1 || tablist.getBoundingClientRect().bottom>innerHeight*.62)
      top.scrollIntoView({block:"start",behavior:fromMenu?"auto":"instant"});
    tabs[panels.indexOf(panel)].focus({preventScroll:true});
  }
  for(const link of [...tabs,...items]){
    link.addEventListener("click",e=>{
      if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||e.button!==0) return;
      e.preventDefault();showCategory(link);
    });
  }
  tablist.addEventListener("keydown",e=>{
    const i=tabs.indexOf(e.target);
    if(i<0) return;
    const j={ArrowRight:(i+1)%tabs.length,ArrowLeft:(i+tabs.length-1)%tabs.length,
             Home:0,End:tabs.length-1," ":i}[e.key];
    if(j===undefined) return;
    e.preventDefault();showCategory(tabs[j],true);
  });
  locale.addEventListener("click",()=>{
    const anchor=document.getElementById(location.hash.slice(1));
    const activeSection=current && document.getElementById(current.hash.slice(1));
    if(activeSection?.contains(anchor)) syncSection();
    else if(activeSection===study) locale.setAttribute("href",otherPage+tablist.querySelector('[aria-selected="true"]').hash);
    else locale.setAttribute("href",otherPage+(current?.hash || ""));
  });
  syncSection();
  window.addEventListener("hashchange",syncSection);
  // Native fragment scrolling can precede the activation of a hidden panel.
  function revealStudyLink(){
    const target=document.getElementById(location.hash.slice(1));
    if(!target?.closest(".study-panel")) return;
    const destination=target.matches(".study-panel") ? studyTop() : target;
    destination.scrollIntoView({block:"start",behavior:"instant"});
  }
  window.addEventListener("load",revealStudyLink,{once:true});
  window.addEventListener("hashchange",revealStudyLink);
  const content = $("#detalle-interior");
  const es=document.documentElement.lang==="es";
  if (typeof dialog.showModal==="function") {
    let origin;
    document.querySelectorAll("a[data-dialog]").forEach(link=>{
      link.setAttribute("aria-haspopup","dialog");
      link.addEventListener("click",e=>{
        if (e.metaKey || e.ctrlKey || e.altKey || e.shiftKey) return;
        const source = document.getElementById("tpl-"+link.dataset.dialog);
        if (!source) return;
        e.preventDefault();
        origin=link;
        content.replaceChildren(source.content.cloneNode(true));
        content.querySelector("h2").id="titular";
        setupGalleries(content);
        dialog.showModal();
        dialog.scrollTop=0;
        document.body.classList.add("modal");
      });
    });
    $("#cerrar").addEventListener("click",()=>dialog.close());
    dialog.addEventListener("click",event=> {
      if(event.target===dialog) dialog.close();
    });
    dialog.addEventListener("close",()=>{
      document.body.classList.remove("modal");
      content.replaceChildren();
      origin?.focus({preventScroll:true});
    });
  }
  const input = $("#buscar");
  const btns = [...document.querySelectorAll(".filter")];
  const cards = [...document.querySelectorAll(".card")];
  const more = $("#mas");
  let kind="all", expanded=showAll;
  const normalize = text=>text.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().trim();
  const searchable=cards.map(c=>normalize(c.dataset.search));
  function filter() {
    const words = normalize(input.value).split(/\s+/);
    const matches = cards.filter((card,i)=>{
      return (kind==="all" || card.dataset.group===kind) && words.every(w=>{
        if (['ia','ai','git','java'].includes(w)) return searchable[i].split(/[^a-z0-9]+/).includes(w);
        return searchable[i].includes(w);
      });
    });
    const compact=kind==="all" && !input.value.trim();
    const visible=compact && !expanded ? matches.slice(0,6) : matches;
    cards.forEach(card=>{card.hidden=!visible.includes(card);});
    $("#nada").hidden=matches.length>0;
    $("#num").textContent=matches.length;
    $("#status").textContent=es ? "Se muestran "+visible.length+" de "+matches.length+" proyectos." :
      "Showing "+visible.length+" of "+matches.length+" projects.";
    more.hidden=!(compact && matches.length>6);
    more.setAttribute("aria-expanded",String(expanded));
    more.firstChild.nodeValue=(expanded ? (es?"Mostrar menos":"Show less") :
      (es?"Ver los "+matches.length+" proyectos":"View all "+matches.length+" projects"))+" ";
    more.querySelector("svg").style.transform=expanded?"rotate(180deg)":"";
    btns.forEach(btn=>btn.setAttribute("aria-pressed",String(btn.dataset.kind===kind)));
  }
  input.addEventListener("input",()=>{expanded=false;filter();});
  btns.forEach(b=>b.addEventListener("click",()=>{
    kind=b.dataset.kind;
    expanded=kind==="all";
    filter();
  }));
  $("#borrar").addEventListener("click",()=>{
    input.value="";kind="all";expanded=false;filter();input.focus();
  });
  more.addEventListener("click",()=>{
    expanded=!expanded;
    filter();
    if (expanded) cards[6].querySelector("a").focus();
    else $("#proyectos").scrollIntoView({block:"start"});
  });
  filter();
})();

"""Verifica vínculos, paridad del catálogo y datos del sitio. No necesita red."""
import csv
from decimal import Decimal
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PROJECTS = json.loads((ROOT / "contenido/proyectos.json").read_text(encoding="utf8"))


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.identifiers = []
        self.dialogs = []
        self.languages = []
        self.feed(path.read_text(encoding="utf8"))

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "html":
            self.languages.append(attr["lang"])
        if "id" in attr:
            self.identifiers.append(attr["id"])
        if "data-dialog" in attr:
            self.dialogs.append(attr["data-dialog"])
        for name in ("href", "src"):
            if name in attr:
                self.links.append(attr[name])


class SiteTests(unittest.TestCase):
    def test_static_navigation(self):
        pages = {f: Document(f) for f in DOCS.rglob("*.html")}
        self.assertGreaterEqual(len(pages), 6)
        for path, page in pages.items():
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertEqual(page.languages, ["en" if path.parent.name == "en" else "es"])
                self.assertEqual(len(page.identifiers), len(set(page.identifiers)))
                for link in page.links:
                    url = urlsplit(link)
                    if url.scheme:
                        self.assertEqual(url.scheme, "https")
                        continue
                    self.assertFalse(link.startswith("/"), link)
                    target = (path.parent / unquote(url.path)).resolve() if url.path else path
                    self.assertIn(DOCS, target.parents, link)
                    self.assertTrue(target.is_file(), link)
                    # Preserve case even on machines with case-insensitive paths.
                    for parent in target.parents:
                        if parent == DOCS.parent:
                            break
                        part = target.relative_to(parent).parts[0]
                        self.assertIn(part, {x.name for x in parent.iterdir()})
                    if url.fragment:
                        self.assertIn(url.fragment, pages[target].identifiers, link)

    def test_project_catalogue(self):
        ids = [p["key"] for p in PROJECTS]
        self.assertEqual(len(ids), 15)
        self.assertEqual(len(set(ids)), len(ids))
        for lang, folder, cases, md in (("es", DOCS, "casos.html", "PROYECTOS.md"),
                                         ("en", DOCS/"en", "projects.html", "PROJECTS.md")):
            home = Document(folder / "index.html")
            all_projects = Document(folder / cases)
            text = (ROOT / md).read_text(encoding="utf8")
            self.assertCountEqual(home.dialogs, ids + ["metodo"])
            for p in PROJECTS:
                self.assertIn(p["key"], all_projects.identifiers)
                self.assertIn("tpl-" + p["key"], home.identifiers)
                self.assertIn(p[lang][0], text)
                for t in p["tools"]:
                    self.assertIn("AI agents" if t == "Agentes de IA" and lang == "en" else t, text)

    def test_tailingslab(self):
        project = next(p for p in PROJECTS if p["key"] == "tailingslab")
        self.assertEqual(project["group"], "min")
        for lang, folder, readme in [("es", DOCS, "README.md"), ("en", DOCS/"en", "README.en.md")]:
            path = folder / project["page"]
            page = path.read_text(encoding="utf8")
            url = "https://ddev1822.github.io/DDev1822/" + path.relative_to(DOCS).as_posix()
            self.assertIn(f'<link rel="canonical" href="{url}">', page)
            self.assertIn(project[lang][5], page)
            self.assertIn(f'href="{project["page"]}" data-dialog="tailingslab"',
                          (folder / "index.html").read_text(encoding="utf8"))
            self.assertIn(url, (ROOT / readme).read_text(encoding="utf8"))
            for view in project["screens"]:
                self.assertIn(view["file"], page)
            for capacity in [68000, 66000, 58000]:
                self.assertIn(f'for="cap-{capacity}"', page)
                self.assertIn(f'id="plan-{capacity}"', page)

    def test_tailingslab_simulator_and_linux_project(self):
        project = next(p for p in PROJECTS if p["key"] == "interiores")
        self.assertTrue({"Linux", "Python", "Docker", "WSL 2", "NodeODM"} <= set(project["tools"]))
        for folder, catalog in [(DOCS, "casos.html"), (DOCS / "en", "projects.html")]:
            demo = (folder / "tailingslab.html").read_text(encoding="utf8")
            home = (folder / "index.html").read_text(encoding="utf8")
            cases = (folder / catalog).read_text(encoding="utf8")
            self.assertIn('id="interiores"', cases)
            self.assertIn('data-dialog="interiores"', home)
            self.assertIn('class="quick-play"><a href="tailingslab.html#simulador"', home)
            self.assertIn('href="tailingslab.html#simulador"', cases)
            for key in ("simulador", "lab-mine", "lab-chart", "lab-use", "lab-reset", "lab-csv",
                        "lab-direct", "lab-rehandle", "lab-review"):
                self.assertEqual(demo.count(f'id="{key}"'), 1)
            for key, bounds in [("mix", (0, 100, 5, 40)), ("capacity", (58000, 74000, 500, 68000)),
                                ("water", (24000, 40000, 500, 34000)), ("rate", (0, 20, 1, 10))]:
                low, high, step, default = bounds
                self.assertIn(f'id="lab-{key}" min="{low}" max="{high}" step="{step}" value="{default}"', demo)

    def test_tailingslab_rates(self):
        # Simulated changes versus the same 40% A reference at each rate, in USD.
        for folder, expected in [
            (DOCS, ["71.027,70", "64.388,27", "64.532,69", "64.532,69", "6.495,01", "144,42"]),
            (DOCS/"en", ["71,027.70", "64,388.27", "64,532.69", "64,532.69", "6,495.01", "144.42"]),
        ]:
            page = (folder / "tailingslab.html").read_text(encoding="utf8")
            self.assertEqual(page.count('id="tasa"'), 1)
            self.assertIn('href="#tasa"', page)
            table = page.split('id="tasa"', 1)[1].split("<table ", 1)[1].split("</table>", 1)[0]
            self.assertEqual(re.findall(r'\d[\d.,]*[.,]\d{2}(?=<)', table), expected)
            self.assertEqual(table.count('class="tl-best"'), 2)
            rates = page.split('id="tasa"', 1)[1].split("</section>", 1)[0]
            self.assertEqual(re.findall(r"<strong>(.*?)</strong>", rates), ["US$&nbsp;" + expected[-1]])

    def test_readme_links(self):
        for md in ROOT.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf8")):
                if not link.startswith("https://"):
                    self.assertTrue((ROOT/urlsplit(link).path).is_file(), link)

    def test_block_grid(self):
        with (DOCS / "ejemplo/bloques.csv").open(encoding="utf-8",newline="") as f:
            vals = {(int(r["x"]), int(r["y"])): Decimal(r["cu_pct"]) for r in csv.DictReader(f)}
        for home in [DOCS / "index.html", DOCS / "en/index.html"]:
            s = home.read_text(encoding="utf-8")
            array = json.loads(re.search(r'id="datos">([^<]+)</script>', s)[1])
            self.assertEqual(len(array), 480)
            for i, n in enumerate(array):
                self.assertEqual(n, 100 * vals[(i % 24, i // 24)])
            selected = [v for v in array if v >= 55]
            self.assertEqual(len(selected), 137)
            self.assertEqual(round(sum(selected)/len(selected)), 78)

    def test_credential_sources(self):
        study = json.loads((ROOT / "contenido/formacion.json").read_text(encoding="utf8"))
        links = [x["url"] for key in ("fcc", "specializations", "courses", "examples") for x in study[key]]
        self.assertEqual([len(study[k]) for k in ("fcc", "specializations", "courses", "examples")], [17, 3, 4, 4])
        self.assertEqual(len(set(links)), len(links))
        self.assertEqual(study["fcc"][0]["hours"], 1800)
        self.assertEqual(study["fcc"][0]["date"], "2026-08-26")
        self.assertTrue(study["fcc"][0]["url"].endswith("/full-stack"))
        for item in study["fcc"]:
            self.assertTrue(item["url"].startswith("https://www.freecodecamp.org/certification/ddev182/"))
            self.assertRegex(item["date"], r"^2026-\d\d-\d\d$")
        for location, file in [(DOCS,"README.md"),(DOCS/"en","README.en.md")]:
            home = Document(location/"index.html")
            profile = (ROOT/file).read_text(encoding="utf-8")
            for link in links + [study["fullstack"]]:
                self.assertIn(link, home.links)
                self.assertIn(link, profile)
                self.assertEqual(urlsplit(link).scheme, "https")
                self.assertNotIn("/settings", link)
            for fragment in ("formacion", "certificaciones", "perfil", "premios", "cursos"):
                self.assertIn(fragment,home.identifiers)

    def test_profile_training_awards(self):
        sections = ["proyectos","perfil","formacion","premios","contacto"]
        panels = ["fullstack","microsoft-learn","universidades","cursos"]
        for folder in (DOCS, DOCS/"en"):
            html = (folder/"index.html").read_text(encoding="utf8")
            anchors = Document(folder/"index.html").identifiers
            self.assertEqual([i for i in anchors if i in sections], sections)
            nav = html.split('<nav ',1)[1].split('</nav>',1)[0]
            self.assertEqual([i for i in re.findall(r'href="#([^"]+)"',nav) if i in sections], sections)
            bio = html.split('id="perfil"',1)[1].split('</section>',1)[0]
            self.assertIn('recursos/danny-valderrama.png',bio)
            self.assertIn('alt="Danny Daniel Valderrama Gutiérrez"',bio)
            self.assertIn('data-cv="download"',bio)
            self.assertNotIn('id="premios"',bio)
            self.assertNotIn("DOCENTEMENTE",bio)
            self.assertIn("DOCENTEMENTE",html.split('id="premios"',1)[1].split('</section>',1)[0])
            edu = html.split('id="formacion"',1)[1].split('id="premios"',1)[0]
            self.assertEqual(re.findall(r'<section id="([^"]+)" class="study-panel[^"]*"',edu),panels)
            for panel in panels:
                self.assertIn(f'href="#{panel}"',nav)
                self.assertIn(f'href="#{panel}"',edu)
                self.assertIn(f'id="cat-{panel}"',edu)
            self.assertIn('aria-controls="categorias"',nav)
            self.assertIn('id="categorias"',nav)
        image = (DOCS/"recursos/danny-valderrama.png").read_bytes()
        self.assertEqual(image[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(int.from_bytes(image[16:20],"big"),int.from_bytes(image[20:24],"big"))
        self.assertGreaterEqual(int.from_bytes(image[16:20],"big"),384)

    def test_upn_records_and_sme_chapters(self):
        for en, folder in enumerate((DOCS,DOCS/"en")):
            page=(folder/"index.html").read_text(encoding="utf-8")
            profile=page.split('id="perfil"',1)[1].split('</section>',1)[0]
            text=" ".join(re.sub(r"<[^>]*>","",profile).split())
            self.assertIn('Faculty Advisor',text)
            self.assertIn(('en la UPN y la UNC','at both UPN and UNC')[en],text)
            self.assertIn(('el capítulo de la UNC ganó','the UNC chapter won')[en],text)
            self.assertIn("2016–2026",text)
            self.assertEqual(re.findall(r"<strong>([0-9]+)",profile),["103","21","21","79","33"])
            self.assertIn(('18 de los 42','Of the 42')[en],text)
            self.assertIn('class="work-detail"',profile)
            self.assertEqual(profile.count('https://repositorio.upn.edu.pe/search?'),1)

    def test_brand_and_themed_sections(self):
        for path in DOCS.rglob("*.html"):
            page = path.read_text(encoding="utf-8")
            brand = re.findall(r'<a href="([^"]*)" class="brand">(.*?)</a>', page)
            self.assertEqual(len(brand), 1, path)
            target, label = brand[0]
            self.assertEqual(target, "#arriba" if path.name == "index.html" else "index.html#arriba")
            self.assertIn('simbolo.png"', label)
            self.assertEqual(re.sub(r"<[^>]+>", "", label), "DS DeepDev (DDev1822)")

        assets = DOCS / "recursos"
        css = (assets / "estilo.css").read_text(encoding="utf-8")
        names = {"operacion.webp", "codigo.webp", "flota.webp", "aula.webp",
                 "medalla.webp", "senal.svg", "contacto.svg", "fullstack.svg",
                 "nube.svg", "datos.svg", "cursos.svg"}
        self.assertEqual(set(re.findall(r'url\("fondos/([^"]+)"\)', css)), names)
        self.assertEqual({f.name for f in (assets / "fondos").iterdir()}, names)
        self.assertNotIn("relieve.svg", css)
        for category in ("min", "edu", "web"):
            self.assertIn(f"[data-kind={category}][aria-pressed=true]", css)
        for topic in ("microsoft-learn", "universidades", "cursos"):
            self.assertIn(f"#cat-{topic}[aria-selected=true]", css)

    def test_cv_delivery(self):
        pdf = DOCS/"cv/Danny-Valderrama.pdf"
        self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))
        self.assertEqual(list(DOCS.rglob("*.pdf")), [pdf])
        for location,file in [(DOCS,"README.md"),(DOCS/"en","README.en.md")]:
            home = Document(location/"index.html")
            targets = [(location / link).resolve() for link in home.links if link.endswith(".pdf")]
            self.assertEqual(targets, [pdf]*3)
            self.assertIn("docs/cv/Danny-Valderrama.pdf",(ROOT/file).read_text(encoding="utf-8"))

    def test_recognition_and_projects(self):
        for location,file,place,both in [(DOCS,"README.md","2.º puesto","ambas rutas"),
                                           (DOCS/"en","README.en.md","2nd place","both tracks")]:
            front = (location/"index.html").read_text(encoding="utf8")
            profile = (ROOT/file).read_text(encoding="utf-8")
            for term in [place, both, "Lima", "DOCENTEMENTE", "INNOVA", "TOP 500", "DS MineLab 2030", "Global Simulator"]:
                self.assertIn(term,front)
                self.assertIn(term,profile)
            self.assertIn("#planmin", front)
            self.assertIn("#simulador", front)


    def test_microsoft_learn(self):
        study = json.loads((ROOT / "contenido/formacion.json").read_text(encoding="utf8"))["microsoft"]
        self.assertEqual((study["plan"]["milestones"], study["plan"]["total"]), (2, 2))
        self.assertEqual(study["plan"]["date"], "2026-07-18")
        self.assertEqual([len(study[k]) for k in ("paths", "azure", "csharp")], [4, 7, 22])
        modules = study["azure"] + study["csharp"]
        self.assertEqual([sum(m["date"] == d for m in modules)
                          for d in ("2026-06-21", "2026-07-18", "2026-07-19")], [1, 26, 2])
        all_rows = [study["plan"]] + study["paths"] + modules
        for folder, file, key in ((DOCS, "README.md", "url"), (DOCS/"en", "README.en.md", "en_url")):
            page = Document(folder / "index.html")
            expected = {item[key] for item in all_rows}
            self.assertEqual(len(expected), 34)
            self.assertEqual(expected, {u for u in page.links if urlsplit(u).hostname == "learn.microsoft.com"})
            profile = (ROOT / file).read_text(encoding="utf8")
            self.assertTrue(all(f"]({url})" in profile for url in expected))
            for anchor in ("microsoft-learn","learn-azure","learn-csharp","universidades"):
                self.assertIn(anchor, page.identifiers)

    def test_learning_material_only(self):
        study = json.loads((ROOT / "contenido/formacion.json").read_text(encoding="utf8"))["microsoft"]
        for item in [study["plan"]] + study["paths"] + study["azure"] + study["csharp"]:
            for key, lang in (("url", "es-es"), ("en_url","en-us")):
                u = urlsplit(item[key])
                self.assertEqual((u.scheme,u.netloc,u.query,u.fragment),("https","learn.microsoft.com","",""))
                self.assertRegex(u.path, rf"^/{lang}/(?:plans/[a-z0-9]+|training/(?:paths|modules)/[a-z0-9-]+/)$")
                self.assertEqual(item["url"].replace("/es-es/","/en-us/"),item["en_url"])

    def test_product_screens(self):
        examples = {p["key"]: p["screens"] for p in PROJECTS if p.get("screens")}
        self.assertEqual(len(examples), len(PROJECTS))
        self.assertEqual(set(examples), {p["key"] for p in PROJECTS})
        assets = DOCS / "recursos/productos"
        used = set()
        for key, views in examples.items():
            self.assertEqual(len(views), 2, key)
            for im in views:
                self.assertRegex(im["file"], r"^[a-z0-9-]+\.(?:png|jpg)$")
                self.assertNotIn(im["file"], used)
                used.add(im["file"])
                if im["height"] > im["width"]:
                    self.assertGreaterEqual(im["width"], 390)
                    self.assertGreaterEqual(im["height"], 800)
                else:
                    self.assertGreaterEqual(im["width"], 1000)
                    self.assertGreaterEqual(im["height"], 500)
                expected = b"\x89PNG\r\n\x1a\n" if im["file"].endswith(".png") else b"\xff\xd8\xff"
                with (assets / im["file"]).open("rb") as file:
                    self.assertEqual(file.read(len(expected)), expected)
                for lang in ("es", "en"):
                    label, description = im[lang]
                    self.assertTrue(label and len(description) > 24)
        self.assertEqual(used, {f.name for f in assets.iterdir()})

    def test_gallery_pages(self):
        for folder, details, markdown in [(DOCS, "casos.html", "PROYECTOS.md"),
                                           (DOCS / "en", "projects.html", "PROJECTS.md")]:
            page = (folder / "index.html").read_text(encoding="utf8")
            stories = (folder / details).read_text(encoding="utf8")
            md = (ROOT / markdown).read_text(encoding="utf8")
            self.assertIn('<body id="arriba"', page)
            self.assertIn('<header id="inicio">', page)
            self.assertIn('href="#arriba" class="brand"', page)
            self.assertEqual(page.count('class="preview"'), len(PROJECTS))
            for document in (page, stories):
                self.assertNotIn("recursos/figuras/", document)
                self.assertEqual(document.count('class="gallery"'), len(PROJECTS))
                self.assertEqual(document.count('data-orientation="portrait"'), 2)
                self.assertEqual(document.count('class="screen"'), 2 * len(PROJECTS))
                self.assertEqual(document.count('target="_blank" rel="noopener"'), 2 * len(PROJECTS))
            for p in PROJECTS:
                for i, im in enumerate(p.get("screens", [])):
                    key = "recursos/productos/" + im["file"]
                    self.assertEqual(page.count(key), 3 if not i else 2)
                    self.assertEqual(stories.count(key), 2)
                    self.assertIn("](docs/" + key + ")", md)

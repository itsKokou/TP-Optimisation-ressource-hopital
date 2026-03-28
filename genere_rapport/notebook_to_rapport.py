from nbconvert.preprocessors import ExecutePreprocessor
from nbconvert import HTMLExporter
import nbformat
import os
import re
import asyncio
import platform
import unicodedata
from bs4 import BeautifulSoup, Comment


def remove_html_comments(html_content):
    """Supprime les commentaires HTML du contenu."""
    soup = BeautifulSoup(html_content, "html.parser")
    comments = soup.find_all(string=lambda text: isinstance(text, Comment))
    for comment in comments:
        comment.extract()
    return str(soup)


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text


def add_toc(html_content):
    """Ajoute un sommaire hiérarchisé au début du body."""
    soup = BeautifulSoup(html_content, "html.parser")
    headers = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])
    if not headers:
        return html_content

    toc_list = []
    for header in headers:
        header_text = header.get_text().replace("¶", "").strip()
        header_id = slugify(header_text)
        header["id"] = header_id
        level = int(header.name[1])
        toc_list.append((level, header_text, header_id))

    toc_html = ['<div class="container" id="toc"><h2>Table des matières</h2>']
    current_level = 0
    for level, text, hid in toc_list:
        while current_level < level:
            toc_html.append("<ul>")
            current_level += 1
        while current_level > level:
            toc_html.append("</ul>")
            current_level -= 1
        toc_html.append(f'<li><a href="#{hid}">{text}</a></li>')
    while current_level > 0:
        toc_html.append("</ul>")
        current_level -= 1
    toc_html.append("</div>")

    body_tag = soup.body
    if body_tag:
        body_tag.insert(0, BeautifulSoup("".join(toc_html), "html.parser"))
    return str(soup)


def hide_unnecessary_outputs(html_content):
    """
    Masque les sorties non nécessaires (stdout + tables intermédiaires),
    en conservant les tables clés (métriques ML + importances).
    """
    soup = BeautifulSoup(html_content, "html.parser")

    # Supprimer les sorties print/stdout
    for out in soup.select("div.output_subarea.output_stream.output_stdout.output_text"):
        out.decompose()

    # Supprimer les dataframes intermédiaires
    for table in soup.select("table.dataframe"):
        text = table.get_text(" ", strip=True)
        keep = False
        if (
            "Modèle" in text
            and "MAE" in text
            and "RMSE" in text
            and ("R²" in text or "R2" in text)
        ):
            keep = True
        if "groupe" in text and "importance" in text:
            keep = True
        if not keep:
            table.decompose()

    return str(soup)


def add_custom_css(html_content):
    """
    Ajoute un style 'rapport':
    - titres pleine largeur
    - contenu texte centré
    - sommaire propre et sticky
    """
    soup = BeautifulSoup(html_content, "html.parser")
    if not soup.head:
        return html_content

    css = """
    body {
      background: #f8fafc;
      font-size: 18px;
      line-height: 1.7;
    }
    #notebook-container { max-width: 100%; margin: 0 auto; padding: 0 18px; }
    #toc {
      background-color: #fff;
        box-shadow: 0px 0px 12px 1px rgba(87, 87, 87, 0.2);
        padding: 6ex 12ex 8ex 12ex;
    }

    #toc h2 {
      font-size: 26px;
      line-height: 1.2;
      font-weight: 800;
      letter-spacing: 0.3px;
      text-align: center;
      color: #0f172a;
      margin: 0 0 14px 0;
      padding-bottom: 10px;
      border-bottom: 1px solid #e2e8f0;
    }

    #toc ul {
      list-style: none;
      margin: 0;
      padding-left: 0;
    }

    #toc ul ul {
      margin-top: 4px;
      margin-left: 14px;
      padding-left: 12px;
      border-left: 2px solid #e2e8f0;
    }

    #toc li {
      margin: 2px 0;
      line-height: 1.4;
    }

    #toc a {
      display: inline-block;
      width: 100%;
      text-decoration: none;
      color: #1e293b;
      font-size: 16px;
      font-weight: 500;
      padding: 5px 8px;
      border-radius: 8px;
      transition: background-color .18s ease, color .18s ease, transform .12s ease;
    }

    #toc a:hover {
      background: #eff6ff;
      color: #1d4ed8;
      transform: translateX(2px);
      text-decoration: none;
    }

    #toc > ul > li > a {
      font-weight: 700;
      color: #0f172a;
      margin-top: 2px;
    }
    /* Neutraliser la contrainte largeur injectée par le template nbconvert */
    #notebook-container .text_cell_render {
      max-width: 100% !important;
      width: 100% !important;
      margin-left: 0 !important;
      margin-right: 0 !important;
    }

    /* Neutraliser aussi les max-width inline présents dans les markdown */
    #notebook-container .text_cell_render div[style*="max-width"] {
      max-width: 100% !important;
      margin-left: 0 !important;
      margin-right: 0 !important;
      width: 100% !important;
    }

    /* Texte courant plus lisible */
    .text_cell_render, .text_cell_render p, .text_cell_render li {
      font-size: 18px !important;
      line-height: 1.75 !important;
    }

    /* Listes (numérotées et puces) plus lisibles */
    .text_cell_render ol,
    .text_cell_render ul {
      font-size: 18px !important;
      line-height: 1.75 !important;
      padding-left: 1.4em !important;
      margin-top: 0.6em !important;
      margin-bottom: 0.8em !important;
    }

    .text_cell_render li {
      margin-bottom: 0.35em !important;
    }

    .text_cell_render li::marker {
      font-size: 1.05em !important;
      font-weight: 600 !important;
      color: #0f172a !important;
    }

    /* Pastilles de numérotation des questions (span inline du notebook) */
    .text_cell_render span[style*="font-size: 0.85rem"],
    .text_cell_render span[style*="font-size:0.85rem"] {
      font-size: 1.2rem !important;
      min-width: 36px !important;
      width: 36px !important;
      height: 36px !important;
      line-height: 36px !important;
    }

    .text_cell_render code {
      font-size: 16px !important;
    }

    .text_cell_render h1 {
      font-size: 42px !important;
      line-height: 1.25 !important;
    }
    /* Titres pleine largeur */
    .text_cell_render h2, .text_cell_render h3, .text_cell_render h4, .text_cell_render h5 {
      color: #0f172a !important;
      font-weight: 700 !important;
      letter-spacing: 0.2px;
      margin-top: 12px !important;
      margin-bottom: 12px !important;
      display: block;
      width: 100%;
      max-width: none !important;
    }
    .text_cell_render h2 { font-size: 34px !important; line-height: 1.3 !important;  }
    .text_cell_render h3 { font-size: 29px !important; line-height: 1.35 !important; }
    .text_cell_render h4 { font-size: 27px !important; line-height: 1.35 !important; }
    .text_cell_render h5 { font-size: 22px !important; line-height: 1.4 !important; }
    .text_cell_render h5 {
      text-decoration: none !important;
      border-left: 6px solid #2563eb;
      padding: 10px 12px;
      border-radius: 10px;
    }

    #kg {
      font-size: 24px !important;
    }


    """

    style_tag = soup.new_tag("style")
    style_tag.string = css
    # L'ajouter en fin de <head> pour passer après le CSS nbconvert
    soup.head.append(style_tag)
    return str(soup)


if platform.system() == "Windows":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


def notebook_to_html_plotly(notebook_path, output_directory="."):
    """
    Convertit un notebook en HTML en conservant les graphes Plotly,
    avec un rendu rapport (code masqué, sortie nettoyée, style amélioré).
    """
    with open(notebook_path, "r", encoding="utf-8") as f:
        notebook_content = f.read()
    notebook = nbformat.reads(notebook_content, as_version=4)

    executor = ExecutePreprocessor(timeout=-1, allow_errors=False)
    executor.preprocess(notebook)

    html_exporter = HTMLExporter(template_name="classic")
    html_exporter.exclude_input = True
    html_exporter.exclude_input_prompt = True
    html_exporter.exclude_output_prompt = True

    resources = {"embed_widgets": True}
    (body, _) = html_exporter.from_notebook_node(notebook, resources=resources)

    body = remove_html_comments(body)
    body = add_toc(body)
    body = hide_unnecessary_outputs(body)
    body = add_custom_css(body)

    notebook_name = os.path.splitext(os.path.basename(notebook_path))[0]
    html_file_path = os.path.join(output_directory, f"{notebook_name}.html")
    with open(html_file_path, "w", encoding="utf-8") as f:
        f.write(body)
    return html_file_path

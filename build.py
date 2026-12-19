from jinja2 import Environment, FileSystemLoader
import markdown
from pathlib import Path
from datetime import datetime

# =========================================================
# JINJA SETUP
# =========================================================

env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("base.html")

# =========================================================
# CONTENT CONFIG (PT / EN)
# =========================================================

SITE_CONTENT = {
    "pt": {
        "lang": "pt-BR",
        "lang_key": "pt",
        "page_title": "Willian Pina | Portfólio de Liderança em Dados e IA",
        "meta_description": "Liderança em Dados e IA: estratégia de IA, governança de analytics, inteligência de decisão e IA geoespacial para ambientes operacionais complexos.",
        "skip_to_content": "Ir para o conteúdo",
        "brand": "WILLIAN PINA",
        "nav_leadership": "Liderança",
        "nav_projects": "Projetos",
        "nav_stack": "Stack",
        "nav_journey": "Trajetória",
        "nav_contact": "Contato",
        "nav_label": "Navegação principal",
        "lang_en_label": "EN",
        "lang_pt_label": "PT",
        "lang_switch_label": "Idioma",
        "theme_label": "Tema",
        "theme_light": "Claro",
        "theme_dark": "Escuro",
        "menu_label": "Menu",
        "hero_eyebrow": "BRASÍLIA, BR · LIDERANÇA EM DADOS E IA",
        "hero_name": "Willian Pina",
        "hero_thesis": "Estratégia de IA, Governança de Analytics, Inteligência de Decisão e IA Geoespacial para ambientes operacionais complexos.",
        "cta_primary": "Explorar sistemas públicos",
        "cta_secondary": "LinkedIn",
        "portrait_alt": "Retrato de Willian Pina",
        "kpi": [
            {"value": "20+ anos", "label": "Liderança, planejamento e apoio à decisão estratégica"},
            {"value": "6–10", "label": "Equipe multidisciplinar de Dados, IA e GeoAI no CENSIPAM"},
            {"value": "GPA 3,98", "label": "Mestrado em Ciência de Dados, CU Boulder (2025)"},
            {"value": "PT · EN", "label": "Português nativo · Inglês fluente para negócios"},
        ],
        "availability": "Aberto a funções de liderança em Dados e IA, no Brasil e no exterior.",
        "footer_rights": "Willian Pina",
        "icon_linkedin": "LinkedIn",
        "icon_github": "GitHub",
        "icon_kaggle": "Kaggle",
        "icon_repo": "Repositório do portfólio",
        "other_lang_href": "index.html",
        "self_href": "index_pt.html",
    },
    "en": {
        "lang": "en",
        "lang_key": "en",
        "page_title": "Willian Pina | Data & AI Leadership Portfolio",
        "meta_description": "Data & AI leadership: AI strategy, analytics governance, decision intelligence and geospatial AI for complex operational environments.",
        "skip_to_content": "Skip to content",
        "brand": "WILLIAN PINA",
        "nav_leadership": "Leadership",
        "nav_projects": "Projects",
        "nav_stack": "Stack",
        "nav_journey": "Journey",
        "nav_contact": "Contact",
        "nav_label": "Primary navigation",
        "lang_en_label": "EN",
        "lang_pt_label": "PT",
        "lang_switch_label": "Language",
        "theme_label": "Theme",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "menu_label": "Menu",
        "hero_eyebrow": "BRASÍLIA, BR · DATA & AI LEADERSHIP",
        "hero_name": "Willian Pina",
        "hero_thesis": "AI Strategy, Analytics Governance, Decision Intelligence & Geospatial AI for complex operational environments.",
        "cta_primary": "Explore Public Systems",
        "cta_secondary": "LinkedIn",
        "portrait_alt": "Portrait of Willian Pina",
        "kpi": [
            {"value": "20+ Years", "label": "Leadership, planning & strategic decision support"},
            {"value": "6–10", "label": "Multidisciplinary Data, AI & GeoAI team at CENSIPAM"},
            {"value": "3.98 GPA", "label": "MSc in Data Science, CU Boulder (2025)"},
            {"value": "PT · EN", "label": "Native Portuguese · Business-Fluent English"},
        ],
        "availability": "Open to leadership roles in Data & AI, in Brazil and internationally.",
        "footer_rights": "Willian Pina",
        "icon_linkedin": "LinkedIn",
        "icon_github": "GitHub",
        "icon_kaggle": "Kaggle",
        "icon_repo": "Portfolio repository",
        "other_lang_href": "index_pt.html",
        "self_href": "index.html",
    },
}

# =========================================================
# RENDER FUNCTION
# =========================================================

def render_page(lang_key: str):
    content_dir = Path("content") / lang_key
    if not content_dir.exists():
        raise FileNotFoundError(f"Content directory not found: {content_dir}")

    site_cfg = SITE_CONTENT[lang_key]

    # =====================================================
    # Load markdown sections (Jinja → Markdown)
    # =====================================================

    sections = {}

    for md_file in content_dir.glob("*.md"):
        with open(md_file, encoding="utf-8") as f:
            md_raw = f.read()

        # Render Markdown as Jinja template (for {{ year }}, etc.)
        md_template = env.from_string(md_raw)
        md_rendered = md_template.render(
            year=datetime.now().year,
            **site_cfg,
        )

        # Convert Markdown to HTML
        sections[md_file.stem] = markdown.markdown(
            md_rendered,
            extensions=["extra", "smarty"]
        )

    required = ("leadership", "projects", "stack", "journey", "footer")
    missing = [name for name in required if name not in sections]
    if missing:
        raise FileNotFoundError(
            f"Missing content sections for {lang_key}: {', '.join(missing)}"
        )

    # =====================================================
    # Render final HTML page
    # =====================================================

    html = template.render(
        **site_cfg,
        sections=sections,
        year=datetime.now().year,
        is_en=(lang_key == "en"),
        is_pt=(lang_key == "pt"),
    )

    # =====================================================
    # Output file (GitHub Pages root)
    # =====================================================

    output_file = Path("index.html") if lang_key == "en" else Path("index_pt.html")
    output_file.write_text(html, encoding="utf-8")

    print(f"✔ Página gerada: {output_file}")

# =========================================================
# BUILD
# =========================================================

render_page("en")
render_page("pt")

print("✅ Site gerado com sucesso")

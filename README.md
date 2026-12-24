<div align="center">

# Willian Pina · Data & AI Leadership Portfolio

**Bilingual (English / Portuguese) executive portfolio published on GitHub Pages.**

Static site generated from Markdown and HTML content with Python (Jinja2 + Markdown).
The public pages present leadership, audited public systems, technical fluency and trajectory
for Data & AI leadership in complex operational environments.

[![Site: GitHub Pages](https://img.shields.io/badge/site-GitHub%20Pages-0D9488?style=flat-square)](https://willianpina.github.io/portifolio-pages/)
[![Languages: EN · PT-BR](https://img.shields.io/badge/languages-EN%20%C2%B7%20PT--BR-1E293B?style=flat-square)](#2-bilingual-content-model)
[![Generator: Python · Jinja2 · Markdown](https://img.shields.io/badge/generator-Python%20%C2%B7%20Jinja2%20%C2%B7%20Markdown-0F172A?style=flat-square)](build.py)
[![Frontend: HTML · CSS · JS](https://img.shields.io/badge/frontend-HTML%20%C2%B7%20CSS%20%C2%B7%20JS-334155?style=flat-square)](static/style.css)
[![Output: static HTML](https://img.shields.io/badge/output-static%20HTML-1E293B?style=flat-square)](#5-build-and-publication)

### Published site

[**English version**](https://willianpina.github.io/portifolio-pages/) ·
[**Versão em português**](https://willianpina.github.io/portifolio-pages/index_pt.html) ·
[**LinkedIn**](https://www.linkedin.com/in/willianbotelho/) ·
[**GitHub**](https://github.com/willianpina)

</div>

---

## Contents

1. [Overview](#1-overview)
2. [Bilingual content model](#2-bilingual-content-model)
3. [Site sections](#3-site-sections)
4. [Project catalog](#4-project-catalog)
5. [Build and publication](#5-build-and-publication)
6. [Repository structure](#6-repository-structure)
7. [Design and accessibility notes](#7-design-and-accessibility-notes)

---

## 1. Overview

This repository holds the source and the generated pages of the personal portfolio of
**Willian Pina**, presented as a Data & AI leader: AI Strategy, Analytics Governance,
Decision Intelligence and Geospatial AI.

The narrative is organized by capability, not by a career-switch story:

- More than 20 years of leadership, planning, risk analysis and strategic intelligence
  (Brazilian Army, 2002–2024; Head of Intelligence Subsection, 2017–2024).
- Formal technical training: MSc in Data Science, University of Colorado Boulder
  (2023–2025, GPA 3.98) and postgraduate degree in Artificial Intelligence,
  Mackenzie Presbyterian University (2021–2022).
- Applied Data, AI and Geospatial Intelligence leadership at CENSIPAM
  (Operations Support Coordinator since March 2025; multidisciplinary team of 6–10).

The site is static. GitHub Pages serves the committed HTML. There is no Node build step.

| Item | Value | Source |
| --- | --- | --- |
| Published URL (English, default) | https://willianpina.github.io/portifolio-pages/ | GitHub Pages |
| Published URL (Portuguese) | https://willianpina.github.io/portifolio-pages/index_pt.html | GitHub Pages |
| Default branch | `master` | Repository branches |
| Public catalog cards | 21 per language | [`content/en/projects.md`](content/en/projects.md), [`content/pt/projects.md`](content/pt/projects.md) |
| Build dependencies | `jinja2`, `markdown` | [`build.py`](build.py) |

---

## 2. Bilingual content model

Each language has its own content folder. `build.py` renders the Markdown files of each
folder (Markdown is first rendered as a Jinja2 template, so `{{ year }}` is replaced),
converts them to HTML with the `extra` and `smarty` extensions, and injects the sections
into [`templates/base.html`](templates/base.html).

| Language | Content folder | Output page | Page title |
| --- | --- | --- | --- |
| English | [`content/en/`](content/en) | [`index.html`](index.html) | Willian Pina \| Data & AI Leadership Portfolio |
| Portuguese | [`content/pt/`](content/pt) | [`index_pt.html`](index_pt.html) | Willian Pina \| Portfólio de Liderança em Dados e IA |

The sticky header provides the brand mark, section anchors, language switch (`EN | PT`)
and a Light / Dark theme toggle. Theme preference is stored in `localStorage` and
defaults to `prefers-color-scheme` on first visit. A tiny inline script in `<head>`
sets the theme before CSS loads.

`index-og.html` carries Open Graph metadata and redirects to `index.html`.

---

## 3. Site sections

| Section | Content | Source (EN / PT) |
| --- | --- | --- |
| Hero | Typographic thesis, CTAs and framed portrait | [`templates/base.html`](templates/base.html) · [`build.py`](build.py) |
| Objective signals | Four hairline indicators | [`build.py`](build.py) |
| 01 / Leadership | Executive summary, four capability cards and the Vetor Inteligência Aplicada startup panel | [`content/en/leadership.md`](content/en/leadership.md) · [`content/pt/leadership.md`](content/pt/leadership.md) |
| 02 / Projects | Three flagship dossiers and a filterable public catalog | [`content/en/projects.md`](content/en/projects.md) · [`content/pt/projects.md`](content/pt/projects.md) |
| 03 / Technical fluency | Four-domain capability matrix, without percentage bars | [`content/en/stack.md`](content/en/stack.md) · [`content/pt/stack.md`](content/pt/stack.md) |
| 04 / Trajectory | Timeline and academic credentials | [`content/en/journey.md`](content/en/journey.md) · [`content/pt/journey.md`](content/pt/journey.md) |
| Contact | Availability line and monochrome SVG icons | [`templates/base.html`](templates/base.html) · footer Markdown |

Catalog filters: **All**, **Geospatial AI**, **Computer Vision**, **NLP & GenAI**,
**Full-Stack & Data**, **Governance & Policy**.

---

## 4. Project catalog

Flagship dossiers, in homepage order:

1. [`Geospatial_Analysis_of_Housing_data`](https://github.com/willianpina/Geospatial_Analysis_of_Housing_data) — Brasília housing prices and OpenStreetMap spatial features.
2. [`terralens`](https://github.com/willianpina/terralens) — Auditable territorial intelligence over CAR and MapBiomas Alerta.
3. [`Sarare-MiningStructureDetection`](https://github.com/willianpina/Sarare-MiningStructureDetection) — Validated proof of concept for illegal mining detection with YOLO.

The catalog keeps every previously published public project and adds Terralens.

| # | Project | Filters | Links |
| ---: | --- | --- | --- |
| 1 | Geospatial Analysis of Housing Data — Brasília (DF) | Geospatial AI · Full-Stack & Data | [GitHub](https://github.com/willianpina/Geospatial_Analysis_of_Housing_data) |
| 2 | Terralens — Auditable territorial intelligence | Geospatial AI · Full-Stack & Data · Governance & Policy · NLP & GenAI | [GitHub](https://github.com/willianpina/terralens) |
| 3 | Illegal Mining Structure Detection in the Sararé Indigenous Territory | Geospatial AI · Computer Vision | [GitHub](https://github.com/willianpina/Sarare-MiningStructureDetection) |
| 4 | Geospatial Analysis for Detecting Hidden Illegal Mining in Sararé | Geospatial AI · Governance & Policy | [GitHub](https://github.com/willianpina/Operational-Geospatial-Model-Sarare/tree/master) |
| 5 | Analysis of the Impacts of COVID-19 | Full-Stack & Data · Governance & Policy | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/Analysis%20of%20the%20Impacts%20of%20COVID-19) · [Dataset](https://github.com/CSSEGISandData/COVID-19) |
| 6 | BBC News Classification | NLP & GenAI | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/BBC%20News%20Classification) |
| 7 | Metastatic Cancer Detection in Digital Pathology Images | Computer Vision | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/CNN%20Cancer%20Detection%20Project/CNN_Cancer_Detection_Project.ipynb) |
| 8 | Data Scientist Job Market Analysis | Full-Stack & Data | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Data%20Scientist%20Job%20Market%20UK/Final_Project.ipynb) |
| 9 | Predictive Analysis of ENEM 2022 | Full-Stack & Data · Governance & Policy | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/ENEM%202022%20-%20Project/ENEM_2022_Project.ipynb) |
| 10 | Monet-Style Image Generation with Generative Adversarial Networks | Computer Vision · NLP & GenAI | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/GAN%20Project/GAN-Project.ipynb) |
| 11 | Invasive Species Monitoring | Computer Vision · Geospatial AI | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Invasive%20Species%20Monitoring/Invasive-%20Species-Monitoring-Project.ipynb) |
| 12 | Disaster Tweet Classification | NLP & GenAI | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/NLP%20Disaster%20Tweets%20Kaggle%20Mini-Project/NLP_Disaster_Tweets_Kaggle_Mini_Project.ipynb) |
| 13 | New York City Shooting Incident Analysis | Full-Stack & Data · Governance & Policy · Geospatial AI | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/NYPD%20Shotting%20Incidents%20Project) |
| 14 | Single-Cell Perturbation Analysis | Full-Stack & Data | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Open%20Problems%20Single%20Cell%20Perturbation%20-%20Project/OPEN%20PROBLEMS%20SINGLE%20CELL%20PERTURBATIONS%20_MSDS.ipynb) |
| 15 | Global Renewable Energy Market Analysis and Projections to 2030 | Full-Stack & Data | [GitHub](https://github.com/willianpina/Freelancer_Projects/blob/main/Energy%20Market%20Data%20Analysis/energy-market-data-analysis_version2.ipynb) |
| 16 | Convolutional Neural Network Optimization on CIFAR-100 | Computer Vision | [GitHub](https://github.com/willianpina/Freelancer_Projects/blob/main/ML%20Model%20Optimization/FINAL_PROJECT23_V1.ipynb) |
| 17 | Customer Satisfaction Analysis at British Airways | Full-Stack & Data · NLP & GenAI | [GitHub](https://github.com/willianpina/British_Airlines/tree/master) · [Reviews](https://github.com/willianpina/Forage_Projects/blob/main/BRITISH%20AIRWAYS/reviews.ipynb) |
| 18 | PDF Summarizer with Text-to-Speech Conversion | NLP & GenAI · Full-Stack & Data | [GitHub](https://github.com/willianpina/summarize_large_pdf) · [App](https://huggingface.co/spaces/willianpina/summarizer_pdf) |
| 19 | Cloud Data Analytics for Fintech with BigQuery and SQL | Full-Stack & Data | [GitHub](https://github.com/willianpina/cloud-data-analytics-fintech/tree/master) |
| 20 | SpaceX Launch Landing Prediction | Full-Stack & Data · Geospatial AI | [GitHub](https://github.com/willianpina/SpaceX-Launch-Landing-Prediction-Analysis) |
| 21 | SkyTrax Analytics | Full-Stack & Data · NLP & GenAI | [GitHub](https://github.com/willianpina/SkyTrax_Project) |

---

## 5. Build and publication

Requirements: Python 3 with `jinja2` and `markdown`.

```bash
pip install jinja2 markdown
python3 build.py
```

`build.py` regenerates both pages:

```text
✔ Página gerada: index.html
✔ Página gerada: index_pt.html
✅ Site gerado com sucesso
```

To preview locally:

```bash
python3 -m http.server 8000
```

Commit the generated `index.html` and `index_pt.html` with the source files.
GitHub Pages serves `master` with no extra build step.

---

## 6. Repository structure

```text
portifolio-pages/
├── build.py                 # Static site generator (Jinja2 + Markdown)
├── content/
│   ├── en/                  # English: hero, leadership, projects, stack, journey, footer
│   └── pt/                  # Portuguese equivalents
├── templates/
│   └── base.html            # Shared HTML template
├── static/
│   ├── style.css            # Light / dark theme stylesheet
│   └── app.js               # Theme, navigation and catalog filters
├── images/
│   ├── hero.jpeg            # Portrait
│   ├── og-cover.png         # Open Graph cover (1200 × 630)
│   └── projects/            # Project images
├── favicon.svg              # WP monogram favicon (SVG)
├── favicon.ico              # WP monogram favicon (16 × 16 and 32 × 32)
├── apple-touch-icon.png     # Home-screen icon (180 × 180)
├── index.html               # Generated English page
├── index_pt.html            # Generated Portuguese page
├── index-og.html            # Open Graph landing page
└── README.md
```

---

## 7. Design and accessibility notes

- Light theme: background `#F6F7F8`, surfaces `#FFFFFF` / `#ECEFF2`, ink `#11161C` / `#525E6D`, accent `#1D4ED8`.
- Dark theme: background `#0B0E11`, surfaces `#12161C` / `#171C24`, ink `#EDF1F5` / `#9AA4B2`, accent `#3B82F6`.
- Typography: Inter for headings and body; IBM Plex Mono for eyebrows, indices, dates and tags.
- Interactive controls use stronger borders so text and controls meet WCAG 2.2 AA contrast in both themes.
- The portrait sits in its own column. No text is overlaid on the photograph.
- Footer icons are inline monochrome SVGs.

<div align="center">

<sub>Willian Pina · Data & AI Leadership Portfolio · English / Português</sub>

</div>

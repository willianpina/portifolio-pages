<div align="center">

# Willian Pina · Data Science & Geospatial AI Portfolio

**Bilingual (English / Portuguese) personal portfolio site published on GitHub Pages.**

Static site generated from Markdown content with Python (Jinja2 + Markdown), presenting
professional profile, academic and professional journey, certifications and a filterable
catalog of data science, machine learning, NLP, computer vision and geospatial AI projects.

[![Site: GitHub Pages](https://img.shields.io/badge/site-GitHub%20Pages-0D9488?style=flat-square)](https://willianpina.github.io/portifolio-pages/)
[![Languages: EN · PT-BR](https://img.shields.io/badge/languages-EN%20%C2%B7%20PT--BR-1E293B?style=flat-square)](#2-bilingual-content-model)
[![Generator: Python · Jinja2 · Markdown](https://img.shields.io/badge/generator-Python%20%C2%B7%20Jinja2%20%C2%B7%20Markdown-0F172A?style=flat-square)](build.py)
[![Frontend: HTML · CSS](https://img.shields.io/badge/frontend-HTML%20%C2%B7%20CSS-334155?style=flat-square)](static/style.css)
[![Output: static HTML](https://img.shields.io/badge/output-static%20HTML-1E293B?style=flat-square)](#5-build-and-publication)

### Published site

[**English version**](https://willianpina.github.io/portifolio-pages/) ·
[**Versão em português**](https://willianpina.github.io/portifolio-pages/index_pt.html) ·
[**LinkedIn**](https://www.linkedin.com/in/willianbotelho) ·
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
7. [Known implementation notes](#7-known-implementation-notes)

---

## 1. Overview

This repository holds the source and the generated pages of the personal portfolio of
**Willian Pina**, described on the site as a Data Scientist and Operational Analysis
Coordinator working at the intersection of data, technology and decision-making, with
Artificial Intelligence applied to geospatial contexts.

The site is a static website: the pages served by GitHub Pages are plain HTML and CSS,
produced locally by a Python build script from Markdown content files, one set per language.

| Item | Value | Source |
| --- | --- | --- |
| Published URL (English, default) | https://willianpina.github.io/portifolio-pages/ | Verified online (HTTP 200) |
| Published URL (Portuguese) | https://willianpina.github.io/portifolio-pages/index_pt.html | Verified online (HTTP 200) |
| Default branch | `master` | Repository branches |
| Project cards in the content sources | 19 per language | [`content/en/projects.md`](content/en/projects.md), [`content/pt/projects.md`](content/pt/projects.md) |
| Project cards on the published English page | 20 (includes SkyTrax Analytics) | [`index.html`](index.html) |
| Build dependencies | `jinja2`, `markdown` | [`build.py`](build.py) |

---

## 2. Bilingual content model

Each language has its own content folder. `build.py` renders the Markdown files of each
folder (Markdown is first rendered as a Jinja2 template, so `{{ year }}` is replaced by the
current year), converts them to HTML with the `extra` and `smarty` extensions, and injects
the sections into the shared template [`templates/base.html`](templates/base.html).

| Language | Content folder | Output page | Page title | Hero subtitle |
| --- | --- | --- | --- | --- |
| English | [`content/en/`](content/en) | [`index.html`](index.html) | Willian Pina \| Data Science Portfolio | Passionate about data, challenges, and technology. |
| Portuguese | [`content/pt/`](content/pt) | [`index_pt.html`](index_pt.html) | Willian Pina \| Portfólio em Ciência de Dados | Entusiasta por dados, desafios e tecnologia. |

The header of every page provides a language switch (**ENGLISH | PORTUGUÊS**) linking
`index.html` and `index_pt.html`.

`index-og.html` is an auxiliary page with Open Graph metadata (title *Data Science &
Geospatial AI Portfolio*, cover `images/og-cover.png`, 1200 × 630) that redirects to
`index.html`.

---

## 3. Site sections

| Section | Content | Source (EN / PT) |
| --- | --- | --- |
| Hero | Name, subtitle and links to LinkedIn, GitHub and e-mail | [`content/en/hero.md`](content/en/hero.md) · [`content/pt/hero.md`](content/pt/hero.md) |
| About / Sobre Mim | Profile summary, location (Brazil), focus areas, languages (Portuguese native, English advanced) and technical skills bars | [`content/en/about.md`](content/en/about.md) · [`content/pt/about.md`](content/pt/about.md) |
| My Journey / Minha Jornada | Education, professional experience and certifications on timelines | [`content/en/journey.md`](content/en/journey.md) · [`content/pt/journey.md`](content/pt/journey.md) |
| Projects / Projetos | Card grid with image, description, tags, links and category filters | [`content/en/projects.md`](content/en/projects.md) · [`content/pt/projects.md`](content/pt/projects.md) |
| Footer | Copyright line with the current year | [`content/en/footer.md`](content/en/footer.md) · [`content/pt/footer.md`](content/pt/footer.md) |

Technical skills listed in the About section: Python, SQL, Machine Learning, Geospatial AI,
GIS Tools and Generative AI.

Category filters available on the project grid: **All**, **Geospatial AI**, **Computer Vision**,
**NLP**, **Generative AI**, **Machine Learning**, **Data Analysis** and **Master's**.

---

## 4. Project catalog

Projects as defined in [`content/en/projects.md`](content/en/projects.md), in source order.

| # | Project | Categories (filter) | Tags | Links |
| ---: | --- | --- | --- | --- |
| 1 | Analysis of the Impacts of COVID-19 | Master's · Data Analysis | Master's · Data Science · Statistics · R Language | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/Analysis%20of%20the%20Impacts%20of%20COVID-19) · [Dataset](https://github.com/CSSEGISandData/COVID-19) |
| 2 | BBC News Classification | Master's · Machine Learning · NLP | Unsupervised Learning · Matrix Factorization · NLP | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/BBC%20News%20Classification) |
| 3 | Metastatic Cancer Detection in Digital Pathology Images | Master's · Computer Vision · Machine Learning | Computer Vision · TensorFlow · Medical Imaging | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/CNN%20Cancer%20Detection%20Project/CNN_Cancer_Detection_Project.ipynb) |
| 4 | Data Scientist Job Market Analysis | Data Analysis · Master's | Data Analysis · Data Visualization · Job Market Analytics | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Data%20Scientist%20Job%20Market%20UK/Final_Project.ipynb) |
| 5 | Predictive Analysis of ENEM 2022 | Master's · Machine Learning · Data Analysis | Supervised Learning · Data Science | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/ENEM%202022%20-%20Project/ENEM_2022_Project.ipynb) |
| 6 | Monet-Style Image Generation with Generative Adversarial Networks | Computer Vision · Generative AI · Machine Learning · Master's | Deep Learning · Computer Vision · TensorFlow | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/GAN%20Project/GAN-Project.ipynb) |
| 7 | Invasive Species Monitoring | Computer Vision · Machine Learning · Master's | CNN · Computer Vision · TensorFlow | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Invasive%20Species%20Monitoring/Invasive-%20Species-Monitoring-Project.ipynb) |
| 8 | Disaster Tweet Classification | NLP · Machine Learning · Master's | Text Classification · Machine Learning · TensorFlow | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/NLP%20Disaster%20Tweets%20Kaggle%20Mini-Project/NLP_Disaster_Tweets_Kaggle_Mini_Project.ipynb) |
| 9 | New York City Shooting Incident Analysis | Data Analysis · Master's | Data Analysis · Data Visualization · R Language | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/NYPD%20Shotting%20Incidents%20Project) |
| 10 | Single-Cell Perturbation Analysis | Data Analysis · Machine Learning · Master's | Unsupervised Learning · Bioinformatics · K-Means | [GitHub](https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Open%20Problems%20Single%20Cell%20Perturbation%20-%20Project/OPEN%20PROBLEMS%20SINGLE%20CELL%20PERTURBATIONS%20_MSDS.ipynb) |
| 11 | Global Renewable Energy Market Analysis and Projections to 2030 | Data Analysis · Machine Learning | Time Series · Sustainability · Data Science | [GitHub](https://github.com/willianpina/Freelancer_Projects/blob/main/Energy%20Market%20Data%20Analysis/energy-market-data-analysis_version2.ipynb) |
| 12 | Convolutional Neural Network Optimization on CIFAR-100 | Computer Vision · Machine Learning | Deep Learning · Computer Vision · Model Optimization | [GitHub](https://github.com/willianpina/Freelancer_Projects/blob/main/ML%20Model%20Optimization/FINAL_PROJECT23_V1.ipynb) |
| 13 | Geospatial Analysis for Detecting Hidden Illegal Mining in Sararé | Machine Learning · Geospatial AI | Geospatial AI · Remote Sensing · Satellite Imagery | [GitHub](https://github.com/willianpina/Operational-Geospatial-Model-Sarare/tree/master) |
| 14 | Geospatial Analysis of Housing Data — Brasília (DF) | Machine Learning · Geospatial AI · Data Analysis | Geospatial AI · Real Estate Analytics · OpenStreetMap | [GitHub](https://github.com/willianpina/Geospatial_Analysis_of_Housing_data) |
| 15 | Illegal Mining Structure Detection in the Sararé Indigenous Territory | Computer Vision · Machine Learning · Geospatial AI | Geospatial AI · Computer Vision · Environmental Monitoring | [GitHub](https://github.com/willianpina/Sarare-MiningStructureDetection) |
| 16 | Customer Satisfaction Analysis at British Airways | Data Analysis · Machine Learning | Data Science · Machine Learning · Customer Satisfaction Analysis | [GitHub](https://github.com/willianpina/British_Airlines/tree/master) · [Reviews Data Analysis](https://github.com/willianpina/Forage_Projects/blob/main/BRITISH%20AIRWAYS/reviews.ipynb) |
| 17 | PDF Summarizer with Text-to-Speech Conversion | NLP · Generative AI | NLP · Streamlit · Text-to-Speech | [GitHub](https://github.com/willianpina/summarize_large_pdf) · [App](https://huggingface.co/spaces/willianpina/summarizer_pdf) |
| 18 | Cloud Data Analytics for Fintech with BigQuery and SQL | Data Analysis | Cloud Analytics · BigQuery · SQL · Data Analysis | [GitHub](https://github.com/willianpina/cloud-data-analytics-fintech/tree/master) |
| 19 | SpaceX Launch Landing Prediction | Machine Learning · Data Analysis | Machine Learning · Data Science · Plotly Dash | [GitHub](https://github.com/willianpina/SpaceX-Launch-Landing-Prediction-Analysis) |
| 20 | SkyTrax Analytics | Data Analysis · Machine Learning · NLP | Data Analytics · NLP · Machine Learning | [GitHub](https://github.com/willianpina/SkyTrax_Project) |

Row 20 (SkyTrax Analytics) is present in the committed English page [`index.html`](index.html)
but not in the Markdown sources; see section 7.

---

## 5. Build and publication

Requirements: Python 3 with `jinja2` and `markdown` (no `requirements.txt` is versioned).

```bash
pip install jinja2 markdown
python build.py
```

`build.py` regenerates both pages:

```text
Página gerada: index.html
Página gerada: index_pt.html
Site gerado com sucesso
```

To preview locally, serve the repository root, for example:

```bash
python -m http.server 8000
```

The generated `index.html` and `index_pt.html` are committed to `master`, the default branch
of the repository.

---

## 6. Repository structure

```text
portifolio-pages/
├── build.py                 # Static site generator (Jinja2 + Markdown), renders EN and PT
├── content/
│   ├── en/                  # English content: about, hero, journey, projects, footer (.md)
│   └── pt/                  # Portuguese content: about, hero, journey, projects, footer (.md)
├── templates/
│   └── base.html            # Shared HTML template (head, Open Graph, header, sections, footer)
├── static/
│   └── style.css            # Site stylesheet
├── images/
│   ├── hero.jpeg            # Hero background
│   ├── og-cover.png         # Open Graph cover (1200 × 630)
│   └── projects/            # Project card images
├── icons/                   # LinkedIn, GitHub and e-mail icons
├── index.html               # Generated English page (published)
├── index_pt.html            # Generated Portuguese page (published)
├── index-og.html            # Open Graph landing page redirecting to index.html
└── .idea/                   # IDE configuration
```

---

## 7. Known implementation notes

These points were observed by rebuilding the site locally from the committed sources and
comparing the output with the committed HTML files. They are recorded for traceability and
are not changed by this documentation update.

- **SkyTrax Analytics card:** the committed [`index.html`](index.html) contains a SkyTrax
  Analytics card that is not defined in [`content/en/projects.md`](content/en/projects.md).
  Running `python build.py` regenerates `index.html` without that card (19 cards instead of 20).
  The Portuguese page is consistent: 19 cards in both the source and [`index_pt.html`](index_pt.html).
- **Open Graph URL in the template:** [`templates/base.html`](templates/base.html) declares
  `og:url` and `og:image` under `https://willianpina.github.io/portfolio-pages/` (without the
  second "i"), which returns HTTP 404. [`index-og.html`](index-og.html) uses the correct
  `https://willianpina.github.io/portifolio-pages/` path.

<div align="center">

<sub>Willian Pina · Data Science & Geospatial AI Portfolio · English / Português</sub>

</div>

<p class="section-index">02 / SISTEMAS PÚBLICOS AUDITADOS E PESQUISA</p>
<h2>Sistemas públicos e pesquisa</h2>
<p class="section-lead">
  Somente repositórios públicos. Cada dossiê principal apresenta contexto de decisão, arquitetura ou abordagem e evidência pública.
  A detecção de garimpo em Sararé é uma prova de conceito validada.
</p>

<p class="subsection-label mono">DOSSIÊS PRINCIPAIS</p>
<div class="dossier-list">
  <article class="dossier">
    <img src="images/projects/Geospatial_Analysis_of_Housing_Data.png" alt="Análise geoespacial de dados imobiliários — Brasília">
    <div class="dossier-body">
      <div class="dossier-head">
        <span class="dossier-id">01</span>
        <h3>Geospatial_Analysis_of_Housing_data</h3>
        <span class="pill">Repositório público</span>
      </div>
      <div class="dossier-fields">
        <div>
          <h4>Contexto de decisão</h4>
          <p>Os preços imobiliários em Brasília dependem tanto dos atributos do imóvel quanto da localização. É preciso ver como o acesso a amenidades urbanas altera o valor, além de um modelo puramente tabular.</p>
        </div>
        <div>
          <h4>Arquitetura / abordagem</h4>
          <p>Combina mais de 23 mil imóveis georreferenciados, limites do IBGE e mais de 64 mil pontos de interesse do OpenStreetMap. Distâncias a escolas, hospitais, parques e outras amenidades entram em modelos lineares e Random Forest, comparados a bases sem variáveis espaciais.</p>
        </div>
        <div class="dossier-field dossier-field--evidence">
          <h4>Evidência pública</h4>
          <a class="evidence-link" href="https://github.com/willianpina/Geospatial_Analysis_of_Housing_data" target="_blank" rel="noopener noreferrer">
            <span class="evidence-meta">
              <span class="evidence-source">GitHub</span>
              <span class="evidence-external" aria-hidden="true">↗</span>
            </span>
            <span class="evidence-repo">willianpina/Geospatial_Analysis_of_Housing_data</span>
            <span class="evidence-cta">Abrir repositório</span>
          </a>
        </div>
      </div>
    </div>
  </article>

  <article class="dossier">
    <img src="images/projects/terralens.png" alt="Painel municipal do Terralens em Sorriso, Mato Grosso">
    <div class="dossier-body">
      <div class="dossier-head">
        <span class="dossier-id">02</span>
        <h3>terralens</h3>
        <span class="pill">Repositório público</span>
      </div>
      <div class="dossier-fields">
        <div>
          <h4>Contexto de decisão</h4>
          <p>Os perímetros do Cadastro Ambiental Rural (CAR) e os alertas de desmatamento estão em bases públicas distintas. Crédito, fiscalização, regularização e pesquisa precisam de uma leitura auditável desses fatos, com fonte, data e licença.</p>
        </div>
        <div>
          <h4>Arquitetura / abordagem</h4>
          <p>Ingere snapshots públicos congelados do SICAR, MapBiomas Alerta, IBAMA, PRODES e DETER em um DuckDB somente leitura. Perguntas em linguagem natural viram um filtro fechado; a triagem em lote e o painel municipal mantêm cada fato rastreável. O sistema é uma leitura das bases públicas, não um parecer ambiental.</p>
        </div>
        <div class="dossier-field dossier-field--evidence">
          <h4>Evidência pública</h4>
          <a class="evidence-link" href="https://github.com/willianpina/terralens" target="_blank" rel="noopener noreferrer">
            <span class="evidence-meta">
              <span class="evidence-source">GitHub</span>
              <span class="evidence-external" aria-hidden="true">↗</span>
            </span>
            <span class="evidence-repo">willianpina/terralens</span>
            <span class="evidence-cta">Abrir repositório</span>
          </a>
        </div>
      </div>
    </div>
  </article>

  <article class="dossier">
    <img src="images/projects/Sarare_Mining_Structure_Detection.jpg" alt="Detecção de estruturas de garimpo em Sararé">
    <div class="dossier-body">
      <div class="dossier-head">
        <span class="dossier-id">03</span>
        <h3>Sarare-MiningStructureDetection</h3>
        <span class="pill">Prova de conceito</span>
      </div>
      <div class="dossier-fields">
        <div>
          <h4>Contexto de decisão</h4>
          <p>O monitoramento ambiental na Terra Indígena Sararé precisa de um modo repetível de testar se estruturas e maquinário de garimpo ilegal podem ser detectados em imagens de satélite de alta resolução.</p>
        </div>
        <div>
          <h4>Arquitetura / abordagem</h4>
          <p>Prova de conceito validada: preparação de rasters, treinamento YOLO, supressão espacial de não máximos e avaliação com IoU e métricas de distância. O repositório documenta um pipeline de pesquisa, não um sistema corporativo em produção.</p>
        </div>
        <div class="dossier-field dossier-field--evidence">
          <h4>Evidência pública</h4>
          <a class="evidence-link" href="https://github.com/willianpina/Sarare-MiningStructureDetection" target="_blank" rel="noopener noreferrer">
            <span class="evidence-meta">
              <span class="evidence-source">GitHub</span>
              <span class="evidence-external" aria-hidden="true">↗</span>
            </span>
            <span class="evidence-repo">willianpina/Sarare-MiningStructureDetection</span>
            <span class="evidence-cta">Abrir repositório</span>
          </a>
        </div>
      </div>
    </div>
  </article>
</div>

<p class="subsection-label mono">CATÁLOGO PÚBLICO COMPLETO</p>
<div class="projects-filters" role="toolbar" aria-label="Filtros de projetos">
  <button class="active" type="button" data-filter="all" aria-pressed="true">Todos</button>
  <button type="button" data-filter="geospatial" aria-pressed="false">Geospatial AI</button>
  <button type="button" data-filter="cv" aria-pressed="false">Visão Computacional</button>
  <button type="button" data-filter="nlp" aria-pressed="false">NLP e IA Generativa</button>
  <button type="button" data-filter="fullstack" aria-pressed="false">Full-Stack e Dados</button>
  <button type="button" data-filter="governance" aria-pressed="false">Governança e Política</button>
</div>

<div class="catalog-grid">
  <article class="catalog-card" data-category="geospatial fullstack">
    <img src="images/projects/Geospatial_Analysis_of_Housing_Data.png" alt="Dados Imobiliários de Brasília">
    <div class="catalog-body">
      <p class="catalog-kicker">GEOSPATIAL AI · FULL-STACK E DADOS</p>
      <h3>Análise Geoespacial de Dados Imobiliários — Brasília (DF)</h3>
      <p>Análise geoespacial de preços imobiliários em Brasília considerando características do imóvel, localização e pontos de interesse do OpenStreetMap.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/Geospatial_Analysis_of_Housing_data" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="geospatial fullstack governance nlp">
    <img src="images/projects/terralens.png" alt="Terralens">
    <div class="catalog-body">
      <p class="catalog-kicker">GEOSPATIAL AI · GOVERNANÇA E POLÍTICA</p>
      <h3>Terralens — Inteligência territorial auditável</h3>
      <p>Inteligência territorial auditável sobre o CAR e o MapBiomas Alerta, com consulta em linguagem natural, triagem em lote e painel municipal.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/terralens" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="geospatial cv">
    <img src="images/projects/Sarare_Mining_Structure_Detection.jpg" alt="Detecção de Garimpo em Sararé">
    <div class="catalog-body">
      <p class="catalog-kicker">GEOSPATIAL AI · VISÃO COMPUTACIONAL · PROVA DE CONCEITO</p>
      <h3>Detecção de Estruturas de Garimpo Ilegal em Sararé</h3>
      <p>Prova de conceito validada para detecção de estruturas e maquinário de garimpo ilegal em imagens de satélite com YOLO e pós-processamento espacial.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/Sarare-MiningStructureDetection" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="geospatial governance">
    <img src="images/projects/Geospatial_Terrain_Analysis_for_Detection.jpg" alt="Análise Geoespacial de Terreno">
    <div class="catalog-body">
      <p class="catalog-kicker">GEOSPATIAL AI · GOVERNANÇA E POLÍTICA</p>
      <h3>Análise Geoespacial para Detecção de Garimpo Oculto em Sararé</h3>
      <p>Modelo geoespacial por critérios que prioriza áreas de fiscalização com relevo, vegetação, hidrologia e acessibilidade.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/Operational-Geospatial-Model-Sarare/tree/master" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack governance">
    <img src="images/projects/Analysis_of_the_Impacts_of_COVID_19.jpeg" alt="Análise do Impacto da COVID-19">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS · GOVERNANÇA E POLÍTICA</p>
      <h3>Análise dos Impactos da COVID-19</h3>
      <p>Análise de dados globais da COVID-19 com foco em casos confirmados e óbitos em países com população superior à do Brasil.</p>
      <div class="catalog-links">
        <a href="https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/Analysis%20of%20the%20Impacts%20of%20COVID-19" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://github.com/CSSEGISandData/COVID-19" target="_blank" rel="noopener noreferrer">Dataset</a>
      </div>
    </div>
  </article>

  <article class="catalog-card" data-category="nlp">
    <img src="images/projects/BBC_News_Classification.jpg" alt="Classificação de Notícias BBC">
    <div class="catalog-body">
      <p class="catalog-kicker">NLP E IA GENERATIVA</p>
      <h3>Classificação de Notícias da BBC</h3>
      <p>Aprendizado não supervisionado com fatoração de matrizes para identificar e classificar categorias de notícias da BBC.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/BBC%20News%20Classification" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="cv">
    <img src="images/projects/Cancer_Detection.jpg" alt="Detecção de Câncer">
    <div class="catalog-body">
      <p class="catalog-kicker">VISÃO COMPUTACIONAL</p>
      <h3>Detecção de Câncer Metastático em Imagens de Patologia Digital</h3>
      <p>Classificação binária de imagens histopatológicas para detecção de câncer metastático em amostras de patologia digital.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/CNN%20Cancer%20Detection%20Project/CNN_Cancer_Detection_Project.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack">
    <img src="images/projects/Data_Scientist_Job_Market_UK.jpg" alt="Mercado de Trabalho no Reino Unido">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS</p>
      <h3>Análise do Mercado de Trabalho para Cientistas de Dados</h3>
      <p>Análise exploratória de vagas para cientistas de dados no Reino Unido, com salários, habilidades demandadas e trabalho remoto.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Data%20Scientist%20Job%20Market%20UK/Final_Project.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack governance">
    <img src="images/projects/ENEM_2022_Project.jpg" alt="ENEM 2022">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS · GOVERNANÇA E POLÍTICA</p>
      <h3>Análise Preditiva do ENEM 2022</h3>
      <p>Aprendizado supervisionado sobre microdados oficiais do INEP para analisar e prever o desempenho de estudantes no ENEM 2022.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/ENEM%202022%20-%20Project/ENEM_2022_Project.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="cv nlp">
    <img src="images/projects/Monet-Style-GAN.jpg" alt="GAN Estilo Monet">
    <div class="catalog-body">
      <p class="catalog-kicker">VISÃO COMPUTACIONAL · NLP E IA GENERATIVA</p>
      <h3>Geração de Imagens no Estilo Monet com GANs</h3>
      <p>Projeto com redes adversariais generativas para gerar imagens no estilo de Claude Monet a partir de pinturas e fotografias.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/GAN%20Project/GAN-Project.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="cv geospatial">
    <img src="images/projects/Invasive_Species_Monitoring.jpg" alt="Monitoramento de Espécies Invasoras">
    <div class="catalog-body">
      <p class="catalog-kicker">VISÃO COMPUTACIONAL</p>
      <h3>Monitoramento de Espécies Invasoras</h3>
      <p>Classificação de imagens com visão computacional e deep learning para identificar espécies invasoras em ambientes florestais.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Invasive%20Species%20Monitoring/Invasive-%20Species-Monitoring-Project.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="nlp">
    <img src="images/projects/NLP_Disaster_Tweets.jpeg" alt="Tweets sobre Desastres">
    <div class="catalog-body">
      <p class="catalog-kicker">NLP E IA GENERATIVA</p>
      <h3>Classificação de Tweets sobre Desastres</h3>
      <p>Classificação de tweets para identificar conteúdos relacionados a desastres reais.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/NLP%20Disaster%20Tweets%20Kaggle%20Mini-Project/NLP_Disaster_Tweets_Kaggle_Mini_Project.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack governance geospatial">
    <img src="images/projects/NYPD_Shotting_Incidents.jpg" alt="Incidentes com Armas em Nova York">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS · GOVERNANÇA E POLÍTICA</p>
      <h3>Análise de Incidentes com Armas em Nova York</h3>
      <p>Análise exploratória e espacial de registros históricos de incidentes com armas de fogo da NYPD.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/tree/main/NYPD%20Shotting%20Incidents%20Project" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack">
    <img src="images/projects/Single_Cell_Perturbations.jpeg" alt="Perturbações em Célula Única">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS</p>
      <h3>Análise de Perturbações em Célula Única</h3>
      <p>Aprendizado não supervisionado e fatoração de matrizes sobre respostas celulares a perturbações farmacológicas.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/MSDS_Colorado_Boulder/blob/main/Open%20Problems%20Single%20Cell%20Perturbation%20-%20Project/OPEN%20PROBLEMS%20SINGLE%20CELL%20PERTURBATIONS%20_MSDS.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack">
    <img src="images/projects/Energy_Market_Analysis_Data.jpeg" alt="Mercado Global de Energia Renovável">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS</p>
      <h3>Análise do Mercado Global de Energia Renovável</h3>
      <p>Estudo analítico do mercado global de energia renovável com dados da ONU, agrupamento e projeções de cenário.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/Freelancer_Projects/blob/main/Energy%20Market%20Data%20Analysis/energy-market-data-analysis_version2.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="cv">
    <img src="images/projects/Enhancing_Convolutional_Neural_Network_Performance.png" alt="Otimização de CNN com CIFAR-100">
    <div class="catalog-body">
      <p class="catalog-kicker">VISÃO COMPUTACIONAL</p>
      <h3>Otimização de Redes Convolucionais no CIFAR-100</h3>
      <p>Otimização de CNN para classificação de imagens no CIFAR-100 com ajustes arquiteturais e Snapshot Ensemble.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/Freelancer_Projects/blob/main/ML%20Model%20Optimization/FINAL_PROJECT23_V1.ipynb" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack nlp">
    <img src="images/projects/Airline_Reviews_Analysis.jpg" alt="Avaliações de Companhias Aéreas">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS · NLP E IA GENERATIVA</p>
      <h3>Análise de Satisfação de Clientes da British Airways</h3>
      <p>Agrupamento e regressão logística sobre avaliações de clientes para identificar padrões de satisfação.</p>
      <div class="catalog-links">
        <a href="https://github.com/willianpina/British_Airlines/tree/master" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://github.com/willianpina/Forage_Projects/blob/main/BRITISH%20AIRWAYS/reviews.ipynb" target="_blank" rel="noopener noreferrer">Análise de dados de avaliações</a>
      </div>
    </div>
  </article>

  <article class="catalog-card" data-category="nlp fullstack">
    <img src="images/projects/PDF_Summarizer.jpg" alt="Resumidor de PDFs">
    <div class="catalog-body">
      <p class="catalog-kicker">NLP E IA GENERATIVA · FULL-STACK E DADOS</p>
      <h3>Resumidor de PDFs com Conversão de Texto em Áudio</h3>
      <p>Aplicação em Streamlit que resume PDFs enviados e converte os resumos em áudio.</p>
      <div class="catalog-links">
        <a href="https://github.com/willianpina/summarize_large_pdf" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://huggingface.co/spaces/willianpina/summarizer_pdf" target="_blank" rel="noopener noreferrer">App</a>
      </div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack">
    <img src="images/projects/Fintech_Case_Study.jpg" alt="Estudo de Caso Fintech">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS</p>
      <h3>Análise de Dados em Nuvem para Fintech com BigQuery e SQL</h3>
      <p>Estudo de caso em analytics na nuvem com BigQuery e SQL para analisar empréstimos, distribuição regional e tendências de crédito.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/cloud-data-analytics-fintech/tree/master" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack geospatial">
    <img src="images/projects/spacex_launch_prediction.jpg" alt="Previsão de Pouso SpaceX">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS</p>
      <h3>Previsão de Pouso de Foguetes SpaceX</h3>
      <p>Análise de dados de lançamentos do Falcon 9 para identificar padrões de sucesso no pouso dos boosters, com dashboards e machine learning.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/SpaceX-Launch-Landing-Prediction-Analysis" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>

  <article class="catalog-card" data-category="fullstack nlp">
    <img src="images/projects/skytrax_project.jpg" alt="SkyTrax Analytics">
    <div class="catalog-body">
      <p class="catalog-kicker">FULL-STACK E DADOS · NLP E IA GENERATIVA</p>
      <h3>SkyTrax Analytics</h3>
      <p>Projeto de analytics de aviação que integra avaliações de passageiros e dados de companhias aéreas em dashboards e insights de machine learning.</p>
      <div class="catalog-links"><a href="https://github.com/willianpina/SkyTrax_Project" target="_blank" rel="noopener noreferrer">GitHub</a></div>
    </div>
  </article>
</div>

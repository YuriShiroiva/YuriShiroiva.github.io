"""Traduções usadas por build_en.py: cada trecho de texto das páginas em português -> inglês.

A chave é o texto exatamente como aparece na página (espaços repetidos viram um só).
Trechos que ficam iguais nas duas línguas vão em KEEP. Números sozinhos (0,87, 99,9%) são convertidos
automaticamente para ponto decimal.
"""

KEEP = {
    "Yuri Shiroiva", "Yuri", "Shiroiva", "Data Science", "Deep Learning", "GitHub", "LinkedIn", "PUCPR", "UFJF", "IBM",
    "Kaggle", "DeepLearning.AI", "Supervised ML: Regression and Classification", "Google", "Data Analytics", "IoTag",
    "LLM", "Claude · Vertex AI", "MCP", "Python", "Cassandra", "PostgreSQL", "CAN · ISOBUS · J1939", "GCP", "Optcore",
    "Streamlit", "Appsmith", "FolhaSã", "EfficientNet, Transfer learning, PyTorch, timm, FastAPI, ONNX, MLflow, pytest,",
    "pandas · Plotly · Prophet", "scikit-learn · pandas", "NetworkX · pandas", "Python · pandas", "pandas", "NumPy",
    "scikit-learn", "LightGBM", "SQL", "RAG", "LangChain", "Hugging Face", "Prompt engineering", "ETL / ELT", "GeoJSON",
    "PyTorch", "U-Net", "DeepLabV3+", "CNNs", "Ensembles", "Sentinel-2", "Stack", "Modern", "Claude API", "Google Cloud",
    "Docker", "yurishiroivabr@gmail.com", "Currículo (PT) ↓", "Resume (EN) ↓", "shiroiva",
    "Python · PyTorch · segmentation-models · Rasterio · xarray · Shapely", "Fig. 1", "Fig. 2", "Fig. 3", "Fig. 4",
    "Python · PyTorch · scikit-learn · pandas · Matplotlib", "Python · PyTorch · timm · FastAPI · ONNX · MLflow", "27 min",
    "Python · OpenCV · NumPy · Matplotlib", "PT", "EN",
}

TR = {
    # ---------------- comum (topo, menu, rodapé)
    "Curitiba, PR": "Curitiba, Brazil",
    "Curitiba, PR ·": "Curitiba, Brazil ·",
    "Data Science · IA · Python": "Data Science · AI · Python",
    "Formação": "Education",
    "IA Aplicada · PUCPR": "Applied AI · PUCPR",
    "Fale comigo": "Let's talk",
    "Idioma": "Language",
    "Voltar ao topo ↑": "Back to top ↑",
    "Navegação principal": "Main navigation",
    "Início": "Home",
    "Sobre": "About",
    "Experiência": "Experience",
    "Projetos": "Projects",
    "O que faço": "What I do",
    "Contato": "Contact",
    "Aberto a oportunidades": "Open to opportunities",
    "Cientista de dados, Engenheiro de IA, LLMs e agentes, Machine Learning, Deep Learning, Séries temporais, CAN bus e ISOBUS,":
        "Data scientist, AI engineer, LLMs and agents, Machine Learning, Deep Learning, Time series, CAN bus and ISOBUS,",
    "Abrir menu": "Open menu",
    "E-mail": "Email",
    "Todos os projetos": "All projects",
    "Próximo": "Next",
    "Próximo projeto": "Next project",
    "Papel": "Role",
    "Contexto": "Context",
    "Ano": "Year",
    "Autor": "Author",
    "Entrega": "Delivery",
    "Limitações e próximos passos": "Limitations and next steps",

    # ---------------- página inicial
    "Yuri Shiroiva | Cientista de Dados e Engenheiro de IA": "Yuri Shiroiva | Data Scientist and AI Engineer",
    "Portfólio de Yuri Shiroiva, cientista de dados e engenheiro de IA. Trabalho com LLMs, séries temporais, machine learning e deep learning com imagens de satélite.":
        "Portfolio of Yuri Shiroiva, data scientist and AI engineer. I work with LLMs, time series, machine learning and deep learning on satellite imagery.",
    "Cientista de dados e engenheiro de IA. LLMs, séries temporais, machine learning e deep learning.":
        "Data scientist and AI engineer. LLMs, time series, machine learning and deep learning.",
    "Olá! Eu sou": "Hi! I'm",
    "Ver projetos": "See projects",
    "Currículo": "Resume",
    "Cientista de dados · Engenheiro de IA": "Data Scientist · AI Engineer",
    "Data Science, LLMs e agentes, deep learning": "Data Science, LLMs and agents, deep learning",
    "LLMs &amp; Agentes": "LLMs &amp; Agents",
    "Há mais de 3 anos trabalho com dados e IA, hoje no agro. Coloco LLMs e agentes em produção, construo pipelines de séries temporais e pesquiso deep learning com imagens de satélite.":
        "I've been working with data and AI for over 3 years, currently in agtech. I ship LLMs and agents to production, build time series pipelines and research deep learning on satellite imagery.",
    "Role para conhecer": "Scroll to explore",
    "Sobre mim": "About me",
    "Sou cientista de dados e engenheiro de IA, com mais de 3 anos de experiência. Na IoTag, cuido do pipeline de dados e da parte de IA de uma plataforma que recebe a telemetria de máquinas agrícolas. Fora do trabalho, pesquiso deep learning com imagens de satélite. Sou curioso e adoro aprender coisas novas: quase todo projeto meu começou com a vontade de entender algo que eu ainda não sabia fazer.":
        "I'm a data scientist and AI engineer with over 3 years of experience. At IoTag, I'm responsible for the data pipeline and the AI layer of a platform that collects telemetry from agricultural machinery. Outside work, I research deep learning on satellite imagery. I'm curious and love learning new things: almost every project of mine started with wanting to understand something I didn't know how to do yet.",
    "2024 a 2026": "2024 to 2026",
    "2021 a 2023": "2021 to 2023",
    "2023 a 2024": "2023 to 2024",
    "Tecnólogo em Inteligência Artificial Aplicada": "Technologist Degree in Applied Artificial Intelligence",
    "Média 9,27 de 10 e Menção Honrosa pelo desempenho no curso.": "GPA of 9.27 out of 10 and an Honorable Mention for academic performance.",
    "Engenharia Elétrica (Robótica e Automação)": "Electrical Engineering (Robotics and Automation)",
    "Saí em 2024 para cursar IA Aplicada na PUCPR.": "Left in 2024 to study Applied AI at PUCPR.",
    "Certificados": "Certificates",
    "Generative AI Engineering e Generative AI Engineering with LLMs": "Generative AI Engineering and Generative AI Engineering with LLMs",
    "Computer Vision e Intermediate Machine Learning": "Computer Vision and Intermediate Machine Learning",
    "Data Science Professional e Applied Data Science": "Data Science Professional and Applied Data Science",
    "Idiomas": "Languages",
    "Português nativo, inglês técnico (leio bem documentação e artigos) e espanhol básico.":
        "Native Portuguese, technical English (I read documentation and papers comfortably) and basic Spanish.",
    "Desde 2024": "Since 2024",
    "Cientista de Dados / Engenheiro de IA": "Data Scientist / AI Engineer",
    "Cuido do pipeline de dados e da parte de IA da plataforma de telemetria de máquinas agrícolas.":
        "I'm responsible for the data pipeline and the AI layer of an agricultural machinery telemetry platform.",
    "Ver tudo o que fiz na IoTag": "See everything I did at IoTag",
    "O que fiz na IoTag": "What I did at IoTag",
    "Diagnóstico de máquinas com LLM": "LLM machine diagnostics",
    "Projetei do começo ao fim um recurso com o Claude na Vertex AI que resume a telemetria do Cassandra e entrega diagnósticos estruturados, validados por schema, para a equipe de data science. O diagnóstico de falhas caiu de 2 semanas para 5 dias.":
        "I designed end to end a feature with Claude on Vertex AI that summarizes telemetry from Cassandra and delivers structured, schema-validated diagnostics to the data science team. Fault diagnosis went from 2 weeks to 5 days.",
    "Agentes para o CAN bus": "Agents for the CAN bus",
    "Arquitetei um sistema com vários agentes de LLM que roda kernels Python em paralelo por servidores MCP para decifrar mensagens CAN sem documentação. O tempo por modelo de máquina caiu de 1 mês para 2 semanas, e mais de 20 sinais decodificados já estão em produção. Tudo é conferido com dados conhecidos e testado num conjunto separado.":
        "I architected a multi-agent LLM system that runs Python kernels in parallel through MCP servers to decode undocumented CAN messages. Time per machine model dropped from 1 month to 2 weeks, and more than 20 decoded signals are already in production. Everything is checked against known data and tested on a held-out set.",
    "Mais de 10 marcas": "10+ brands",
    "Criei um registro de plugins para a decodificação J1939/ISOBUS que isola cada marca do núcleo do pipeline. Com ele, a plataforma passou a suportar mais de 10 marcas e modelos de equipamento.":
        "I built a plugin registry for J1939/ISOBUS decoding that isolates each brand from the pipeline core. With it, the platform now supports more than 10 equipment brands and models.",
    "Dados de um fornecedor": "Data from a vendor",
    "Liberei os dados geoespaciais de mais de 200 talhões que estavam presos ao formato proprietário de um fornecedor, integrando esse formato ao pipeline de dados, sem depender da API do parceiro.":
        "I unlocked the geospatial data of more than 200 fields that were stuck in a vendor's proprietary format by integrating that format into the data pipeline, with no dependency on the partner's API.",
    "ISOXML automático": "Automated ISOXML",
    "Antes, um arquivo ISOXML era montado à mão para cada operação de cada máquina. Troquei isso por um modelo único gerado por um pipeline em Python, junto com mapas de cobertura em GeoJSON feitos a partir da telemetria bruta do CAN bus.":
        "ISOXML files used to be assembled by hand for every operation of every machine. I replaced that with a single template generated by a Python pipeline, along with GeoJSON coverage maps built from raw CAN bus telemetry.",
    "Histórico auditável": "Auditable history",
    "Modelei no Cassandra um esquema bitemporal que só acrescenta dados (append-only). Dá para reconstruir a configuração de qualquer operação de campo em qualquer ponto do histórico.":
        "I modeled a bi-temporal, append-only schema in Cassandra. The configuration of any field operation can be reconstructed at any point in its history.",
    "Correções em produção": "Production fixes",
    "Corrigi os totais de produto aplicado que iam para os clientes depois de achar dois defeitos no serviço de ingestão: a conversão de unidade na compensação do atraso de vazão e o escopo de uma agregação.":
        "I fixed the applied-product totals sent to customers after finding two defects in the ingestion service: the unit conversion in the flow delay compensation and the scope of an aggregation.",
    "Estagiário de Desenvolvimento de Software": "Software Development Intern",
    "Dashboards em Streamlit e Appsmith e tratamento de dados para clientes.": "Streamlit and Appsmith dashboards and data processing for clients.",
    "Ver tudo o que fiz na Optcore": "See everything I did at Optcore",
    "O que fiz na Optcore": "What I did at Optcore",
    "Dashboards para a diretoria": "Dashboards for leadership",
    "Evoluí os dashboards em Streamlit e Appsmith que a diretoria de uma empresa cliente usava para acompanhar os resultados da sua carteira de cerca de 30 clientes.":
        "I evolved the Streamlit and Appsmith dashboards that a client company's leadership used to track results across a portfolio of about 30 customers.",
    "Tratamento de dados": "Data processing",
    "Desenvolvi em Python a limpeza, a padronização e a deduplicação de dados de shoppings vindos de fontes diferentes, para um protótipo de análise de varejo.":
        "I built Python routines to clean, standardize and deduplicate shopping mall data coming from different sources, for a retail analytics prototype.",
    "Qualidade de dados": "Data quality",
    "Deduplicação": "Deduplication",
    "Ver projeto": "View project",
    "Talhões por satélite": "Field boundaries from satellite",
    "TCC": "Thesis",
    "Deep Learning, PyTorch, Sentinel-2, Segmentação, U-Net, Ensemble, Rasterio, GeoJSON,":
        "Deep Learning, PyTorch, Sentinel-2, Segmentation, U-Net, Ensemble, Rasterio, GeoJSON,",
    "Redes neurais: câmbio e CO₂": "Neural networks: exchange rate and CO₂",
    "LSTM, Séries temporais, Agrupamento, PyTorch, scikit-learn, pandas, Regressão,":
        "LSTM, Time series, Clustering, PyTorch, scikit-learn, pandas, Regression,",
    "Visão computacional": "Computer vision",
    "Falhas industriais": "Industrial defects",
    "Indústria 4.0": "Industry 4.0",
    "OpenCV, CLAHE, Canny, Morfologia, Segmentação, NumPy,": "OpenCV, CLAHE, Canny, Morphology, Segmentation, NumPy,",
    "Mais em dados": "More in data",
    "Covid-19 no Brasil": "Covid-19 in Brazil",
    "Análise exploratória dos casos no Brasil e previsão com ARIMA e Prophet.": "Exploratory analysis of cases in Brazil and forecasting with ARIMA and Prophet.",
    "Previsão de chuva na Austrália": "Rain prediction in Australia",
    "Comparei cinco modelos (regressão linear, KNN, árvore de decisão, regressão logística e SVM) para prever se vai chover no dia seguinte.":
        "I compared five models (linear regression, KNN, decision tree, logistic regression and SVM) to predict whether it will rain the next day.",
    "Redes de Game of Thrones": "Game of Thrones networks",
    "Grafos de quem interage com quem na 1ª e na 8ª temporada: métricas da rede, personagens mais centrais e comunidades.":
        "Graphs of who interacts with whom in seasons 1 and 8: network metrics, most central characters and communities.",
    "Registros duplicados com Levenshtein": "Duplicate records with Levenshtein",
    "Workshop de extensão em que ensinei a usar distância de edição para achar clientes duplicados numa base.":
        "An extension workshop where I taught how to use edit distance to find duplicate customers in a database.",
    "Mais no GitHub": "More on GitHub",
    "O que eu faço": "What I do",
    "Trabalho em quatro frentes que se conectam: dados, machine learning, LLMs e visão computacional. Também cuido da nuvem e das APIs para que tudo isso chegue em quem vai usar.":
        "I work on four connected fronts: data, machine learning, LLMs and computer vision. I also take care of the cloud and the APIs so all of it reaches the people who use it.",
    "Data Science e Machine Learning": "Data Science and Machine Learning",
    "Análise exploratória, estatística, séries temporais e modelos de machine learning, sempre com validação cruzada e métricas que façam sentido para o problema.":
        "Exploratory analysis, statistics, time series and machine learning models, always with cross-validation and metrics that make sense for the problem.",
    "Validação cruzada": "Cross-validation",
    "IA generativa e agentes": "Generative AI and agents",
    "LLMs rodando em produção: vários agentes trabalhando juntos, ferramentas via MCP, RAG e respostas estruturadas validadas por schema.":
        "LLMs running in production: multiple agents working together, tools via MCP, RAG and structured responses validated by schema.",
    "Engenharia de dados": "Data engineering",
    "Pipelines ETL/ELT para séries temporais com muito volume, modelagem no Cassandra e no PostgreSQL e rotinas de qualidade de dados, inclusive geoespaciais.":
        "ETL/ELT pipelines for high-volume time series, data modeling in Cassandra and PostgreSQL, and data quality routines, including for geospatial data.",
    "Visão computacional e deep learning": "Computer vision and deep learning",
    "Segmentação, classificação e detecção com PyTorch, usando ensembles, TTA e transfer learning. Já trabalhei com imagens de satélite, de lavoura e industriais.":
        "Segmentation, classification and detection with PyTorch, using ensembles, TTA and transfer learning. I've worked with satellite, crop and industrial imagery.",
    "Stack moderna": "Modern stack",
    "Moderna": "Modern",
    "Profissional em": "Proficient in",
    "Precisa de alguém para dados e IA?": "Need someone for data and AI?",
    "Vamos conversar.": "Let's talk.",
    "Currículo (PDF)": "Resume (PDF)",

    # ---------------- talhões
    "Detecção de talhões por satélite | Yuri Shiroiva": "Field boundary detection from satellite imagery | Yuri Shiroiva",
    "Meu TCC: deep learning para encontrar talhões agrícolas em imagens Sentinel-2 e entregar os polígonos numa plataforma web.":
        "My undergraduate thesis: deep learning that finds agricultural field boundaries in Sentinel-2 imagery and delivers the polygons in a web platform.",
    "Detecção de talhões agrícolas por satélite": "Agricultural field boundary detection from satellite imagery",
    "Deep learning com Sentinel-2: Dice mediano de 0,87, fine-tuning regional de 0,25 para 0,72 e separação de talhões.":
        "Deep learning on Sentinel-2: median Dice of 0.87, regional fine-tuning from 0.25 to 0.72 and separation of adjacent fields.",
    "TCC · IA Aplicada · PUCPR · 2026": "Thesis · Applied AI · PUCPR · 2026",
    "Meu TCC: um pipeline de deep learning que encontra cada talhão em imagens Sentinel-2 de várias datas e entrega os polígonos numa plataforma web.":
        "My undergraduate thesis: a deep learning pipeline that finds every field in multi-date Sentinel-2 imagery and delivers the polygons in a web platform.",
    "Título do trabalho:": "Thesis title:",
    "Segmentação Automática de Limites de Talhões Agrícolas com Redes Neurais Profundas e Imagens Sentinel-2 Multitemporais":
        "Automatic Segmentation of Agricultural Field Boundaries with Deep Neural Networks and Multitemporal Sentinel-2 Imagery",
    "Ver código no GitHub ↗": "View code on GitHub ↗",
    "Autor (pesquisa, modelagem e engenharia)": "Author (research, modeling and engineering)",
    "TCC de IA Aplicada na PUCPR": "Applied AI undergraduate thesis at PUCPR",
    "Três etapas lado a lado: imagem Sentinel-2, talhões detectados sobrepostos e máscara de instâncias com um talhão por cor":
        "Three stages side by side: Sentinel-2 image, detected fields overlaid and an instance mask with one color per field",
    "O problema": "The problem",
    "Desenhar talhões à mão dá muito trabalho. Eu queria automatizar isso usando só imagem de satélite gratuita e um computador comum.":
        "Drawing field boundaries by hand takes a lot of work. I wanted to automate it using only free satellite imagery and an ordinary computer.",
    "O talhão é a unidade básica da fazenda: é por ele que se planeja plantio, aplicação e colheita. No TCC, montei o caminho completo, da imagem do Sentinel-2 (10 m, gratuita) até polígonos com a área em hectares, e validei tudo num benchmark público para que qualquer pessoa possa reproduzir.":
        "A field is the basic unit of a farm: planting, spraying and harvesting are all planned around it. In my thesis, I built the full path, from the Sentinel-2 image (10 m, free) to polygons with their area in hectares, and validated everything on a public benchmark so anyone can reproduce it.",
    "Resultados principais": "Key results",
    "Dice mediano no teste, em 1.139 tiles do AI4Boundaries": "Median test Dice across 1,139 AI4Boundaries tiles",
    "Dice no Brasil depois do fine-tuning regional. Sem ajuste, era 0,25": "Dice in Brazil after regional fine-tuning. Without it, it was 0.25",
    "no F1 de objeto ao separar os talhões (de 0,455 para 0,594)": "in object F1 by separating adjacent fields (from 0.455 to 0.594)",
    "canais de entrada: 5 bandas em 6 datas diferentes": "input channels: 5 bands across 6 different dates",
    "Como funciona": "How it works",
    "Entrada multitemporal": "Multitemporal input",
    "Seis datas do Sentinel-2 com as bandas B2, B3, B4, B8 e o NDVI, somando 30 canais. Assim o modelo vê a cultura mudando ao longo do tempo, e não só a cor de um dia.":
        "Six Sentinel-2 dates with bands B2, B3, B4, B8 and NDVI, 30 channels in total. This way the model sees the crop change over time, not just its color on a single day.",
    "Ensemble de 6 redes": "Ensemble of 6 networks",
    "U-Net, DeepLabV3+ e U-Net++ com encoders ResNet-34/50. As previsões são combinadas e reforçadas com TTA (flips).":
        "U-Net, DeepLabV3+ and U-Net++ with ResNet-34/50 encoders. Predictions are combined and reinforced with TTA (flips).",
    "Pós-processamento": "Post-processing",
    "Limiar e área mínima calibrados na validação. Depois a máscara vira polígonos com Rasterio e Shapely.":
        "Threshold and minimum area calibrated on the validation set. Then the mask is turned into polygons with Rasterio and Shapely.",
    "Separação de talhões": "Field separation",
    "Um modelo de 3 classes (interior, borda e fundo) separa talhões vizinhos que a segmentação comum acabava juntando.":
        "A 3-class model (interior, boundary and background) separates neighboring fields that plain segmentation would merge.",
    "Um GeoJSON com um polígono e a área em hectares para cada talhão, servido por uma plataforma web com mapa.":
        "A GeoJSON with one polygon and its area in hectares for each field, served by a web platform with a map.",
    "Grade de exemplos: imagem Sentinel-2, mapa de probabilidade, talhões preditos e gabarito, com Dice entre 0,97 e 0,98":
        "Grid of examples: Sentinel-2 image, probability map, predicted fields and ground truth, with Dice between 0.97 and 0.98",
    "Do começo ao fim: imagem Sentinel-2, mapa de probabilidade e talhões previstos, comparados com o gabarito.":
        "End to end: Sentinel-2 image, probability map and predicted fields, compared with the ground truth.",
    "Generalização": "Generalization",
    "Na Europa o modelo foi muito bem. No Brasil, sem ajuste, ele quase não via os talhões.":
        "In Europe the model did very well. In Brazil, without fine-tuning, it barely saw the fields.",
    "O modelo foi treinado no AI4Boundaries, que é europeu. No benchmark Fields of The World (Brasil), o Dice caiu para cerca de 0,25. Fiz um fine-tuning com poucos dados locais e ele voltou para 0,72. A lição: reconhecer talhão depende muito da região e do sensor, e ajustar o modelo sai bem mais barato do que treinar outro do zero.":
        "The model was trained on AI4Boundaries, a European dataset. On the Fields of The World benchmark (Brazil), Dice dropped to about 0.25. I fine-tuned it with a small amount of local data and it went back up to 0.72. The lesson: recognizing fields depends heavily on the region and the sensor, and adapting a model is much cheaper than training a new one from scratch.",
    "Dice médio por cenário, de 0 a 1": "Mean Dice by scenario, from 0 to 1",
    "Dice médio, de 0 a 1": "Mean Dice, from 0 to 1",
    "Europa, onde foi treinado: Dice 0,77": "Europe, where it was trained: Dice 0.77",
    "Europa (onde foi treinado)": "Europe (where it was trained)",
    "Brasil sem ajuste: Dice 0,25": "Brazil without fine-tuning: Dice 0.25",
    "Brasil sem ajuste (zero-shot)": "Brazil without fine-tuning (zero-shot)",
    "Brasil depois do fine-tuning: Dice 0,72": "Brazil after fine-tuning: Dice 0.72",
    "Brasil depois do fine-tuning": "Brazil after fine-tuning",
    "Comparação no Brasil: imagem, gabarito, predição zero-shot quase vazia e predição após fine-tuning recuperando os talhões":
        "Comparison in Brazil: image, ground truth, a nearly empty zero-shot prediction and the fine-tuned prediction recovering the fields",
    "Sem ajuste, o modelo não enxerga o talhão brasileiro. Depois do fine-tuning, ele aparece.":
        "Without fine-tuning, the model can't see Brazilian fields. After fine-tuning, they show up.",
    "De pixel para talhão": "From pixels to fields",
    "Acertar os pixels não é a mesma coisa que encontrar os talhões.": "Getting the pixels right is not the same as finding the fields.",
    "O Dice mede área. Só que quem usa o sistema precisa de cada talhão como um polígono separado, e a segmentação comum juntava talhões vizinhos. Por isso treinei um modelo de 3 classes (interior, borda e fundo) e avaliei talhão por talhão, em 653 talhões de teste.":
        "Dice measures area. But users need each field as a separate polygon, and plain segmentation merged neighboring fields. So I trained a 3-class model (interior, boundary and background) and evaluated it field by field, on 653 test fields.",
    "Métricas de objeto, de 0 a 1": "Object metrics, from 0 to 1",
    "F1 de objeto (IoU ≥ 0,5), de 0 a 1": "Object F1 (IoU ≥ 0.5), from 0 to 1",
    "Baseline semântico: F1 de objeto 0,455": "Semantic baseline: object F1 0.455",
    "Baseline semântico": "Semantic baseline",
    "Borda + separação: F1 de objeto 0,594": "Boundary + separation: object F1 0.594",
    "Borda + separação": "Boundary + separation",
    "Panoptic Quality, de 0 a 1": "Panoptic Quality, from 0 to 1",
    "Baseline semântico: PQ 0,381": "Semantic baseline: PQ 0.381",
    "Borda + separação: PQ 0,512": "Boundary + separation: PQ 0.512",
    "Grade comparando imagem, gabarito de instâncias, baseline semântico que funde talhões e o modelo de borda que os separa":
        "Grid comparing the image, instance ground truth, the semantic baseline that merges fields and the boundary model that separates them",
    "O baseline junta talhões vizinhos. Com a cabeça de borda, eles ficam separados.":
        "The baseline merges neighboring fields. With the boundary head, they stay separate.",
    "Na plataforma": "In the platform",
    "Depois virou produto: você desenha uma área no mapa e recebe os talhões.":
        "Then it became a product: you draw an area on the map and get the fields back.",
    "O frontend, em React com Leaflet, recebe a área desenhada. O backend, em FastAPI, baixa as imagens Sentinel-2 L2A via STAC (sem precisar de login), roda o modelo de 3 classes com janela deslizante e TTA e devolve um polígono por talhão, com a área em hectares. Buscar as 6 datas e rodar o modelo leva de 30 a 60 segundos.":
        "The frontend, in React with Leaflet, receives the drawn area. The backend, in FastAPI, downloads Sentinel-2 L2A imagery via STAC (no login needed), runs the 3-class model with a sliding window and TTA, and returns one polygon per field with its area in hectares. Fetching the 6 dates and running the model takes 30 to 60 seconds.",
    "Exportação em GeoJSON, Shapefile e GeoPackage": "Export to GeoJSON, Shapefile and GeoPackage",
    "Detecção de pivôs centrais com transformada de Hough": "Center-pivot detection with the Hough transform",
    "Docker para CPU e GPU, com docker-compose": "Docker for CPU and GPU, with docker-compose",
    "Testes com pytest e CI no GitHub Actions": "Tests with pytest and CI on GitHub Actions",
    "Também apliquei a solução na IoTag, como projeto de extensão. Cinco profissionais de engenharia, ciência de dados e DevOps avaliaram a ferramenta com nota média de 4,6 de 5 em utilidade e precisão.":
        "I also deployed the solution at IoTag as a university extension project. Five professionals from engineering, data science and DevOps rated the tool 4.6 out of 5 on average for usefulness and accuracy.",
    "Três exemplos da plataforma: imagem Sentinel-2, talhões separados sobrepostos e máscara com um polígono por talhão":
        "Three platform examples: Sentinel-2 image, separated fields overlaid and a mask with one polygon per field",
    "A plataforma entregando um polígono para cada talhão.": "The platform delivering one polygon per field.",
    "Decisões de engenharia": "Engineering decisions",
    "Multitemporal em vez de RGB": "Multitemporal instead of RGB",
    "Testei segmentar uma única imagem RGB e desisti: cor e textura mudam demais de uma cena para outra. Com 6 datas, o modelo acompanha o ciclo da cultura.":
        "I tried segmenting a single RGB image and gave up: color and texture change too much from one scene to another. With 6 dates, the model follows the crop cycle.",
    "Pré-processamento idêntico": "Identical preprocessing",
    "A ordem das bandas e datas e a normalização por percentil (2 a 98) são iguais no treino e na inferência. Descobri que uma ordem errada zerava a previsão, então corrigi e deixei o código conferindo isso.":
        "Band and date order and the percentile normalization (2 to 98) are the same in training and inference. I found that a wrong order zeroed out the predictions, so I fixed it and made the code check for it.",
    "Avaliação sem vazamento": "Leak-free evaluation",
    "Usei a divisão oficial do FTW. Calibrei só na validação e calculei as métricas finais em 188 tiles de teste que o modelo nunca viu, com intervalos de confiança de 95% e tamanho de efeito (Cohen's d).":
        "I used the official FTW split. I calibrated only on validation and computed the final metrics on 188 test tiles the model had never seen, with 95% confidence intervals and effect size (Cohen's d).",
    "Hardware modesto": "Modest hardware",
    "Treinei numa GTX 1650, em fp32 (com fp16 dava NaN) e com batch pequeno. Deu trabalho, mas funcionou.":
        "I trained on a GTX 1650, in fp32 (fp16 produced NaN) and with a small batch size. It took effort, but it worked.",
    "Talhões muito pequenos (menos de 5% do tile) ainda são o ponto fraco, com Dice entre 0,18 e 0,49. Os grandes e médios ficam entre 0,70 e 0,93. Como próximos passos, quero mais exemplos de talhões pequenos, imagens com resolução maior e uma comparação com modelos fundacionais como o SAM.":
        "Very small fields (under 5% of the tile) are still the weak spot, with Dice between 0.18 and 0.49. Large and medium fields stay between 0.70 and 0.93. As next steps, I want more examples of small fields, higher-resolution imagery and a comparison with foundation models such as SAM.",

    # ---------------- redes neurais
    "Redes neurais: câmbio e CO₂ | Yuri Shiroiva": "Neural networks: exchange rate and CO₂ | Yuri Shiroiva",
    "LSTM em PyTorch para prever a cotação do dólar (R² de 0,92 no teste) e rede competitiva para agrupar veículos por cilindrada, eficiência e emissão de CO₂.":
        "An LSTM in PyTorch to forecast the US dollar exchange rate (R² of 0.92 on the test set) and a competitive network to cluster vehicles by engine size, efficiency and CO₂ emissions.",
    "Data Science · Redes Neurais · PUCPR · 2026": "Data Science · Neural Networks · PUCPR · 2026",
    "Redes neurais para prever o dólar e agrupar carros": "Neural networks to forecast the dollar and cluster cars",
    "Duas redes em PyTorch numa atividade de Redes Neurais da PUCPR: uma LSTM que prevê a cotação do dólar e uma rede competitiva que agrupa veículos pela relação entre cilindrada, eficiência e emissão de CO₂.":
        "Two PyTorch networks for a Neural Networks assignment at PUCPR: an LSTM that forecasts the US dollar exchange rate and a competitive network that clusters vehicles by the relationship between engine size, efficiency and CO₂ emissions.",
    "Autor (ajuste, treino e avaliação dos modelos)": "Author (tuning, training and evaluation of the models)",
    "Disciplina de Redes Neurais da PUCPR, a partir do código-base do curso": "Neural Networks course at PUCPR, built on the course's starter code",
    "Gráfico das previsões da LSTM para o dólar e gráfico de dispersão dos veículos agrupados por cilindrada e CO₂":
        "Chart of the LSTM dollar forecast and a scatter plot of vehicles clustered by engine size and CO₂",
    "de R² da LSTM no teste, em dados que ela não viu no treino": "LSTM R² on the test set, on data it never saw in training",
    "valores anteriores usados pela LSTM para prever o próximo": "previous values the LSTM uses to predict the next one",
    "de R² da curva entre eficiência e emissão de CO₂": "R² of the curve between efficiency and CO₂ emissions",
    "neurônios na rede competitiva, um para cada grupo de veículos": "neurons in the competitive network, one per vehicle group",
    "Prevendo o dólar": "Forecasting the dollar",
    "A LSTM acompanhou bem as subidas e descidas do dólar no teste.": "The LSTM closely followed the dollar's ups and downs on the test set.",
    "Ela olha os 10 últimos valores da série para prever o próximo. Usei uma camada LSTM com 64 neurônios, uma camada densa de 16 e treinei por 150 épocas com Adam. A normalização (MinMaxScaler) foi ajustada só com os dados de treino, para não vazar informação do teste.":
        "It looks at the last 10 values in the series to predict the next one. I used an LSTM layer with 64 units and a dense layer with 16, and trained for 150 epochs with Adam. The normalization (MinMaxScaler) was fit only on the training data, so no information leaked from the test set.",
    "R² da LSTM no treino e no teste": "LSTM R² on training and test",
    "R² da LSTM, de 0 a 1": "LSTM R², from 0 to 1",
    "Treino: 0,983": "Training: 0.983",
    "Treino": "Training",
    "Teste: 0,919": "Test: 0.919",
    "Teste": "Test",
    "Linha das previsões da LSTM sobreposta aos valores reais do dólar no conjunto de teste":
        "LSTM prediction line overlaid on the actual dollar values in the test set",
    "Previsões da LSTM (laranja) sobre os valores reais do dólar (azul) no conjunto de teste.":
        "LSTM predictions (orange) over the actual dollar values (blue) on the test set.",
    "Agrupando carros": "Clustering cars",
    "A rede competitiva separou os carros em grupos parecidos, sem ninguém dizer quais eram os grupos.":
        "The competitive network split the cars into similar groups without anyone telling it what the groups were.",
    "Cada um dos 5 neurônios vira o representante de um grupo de veículos. Depois ajustei uma curva polinomial em cada relação para ver a tendência e fazer previsões, como a emissão estimada de um carro com motor de 8,2 litros (cerca de 498 g/km).":
        "Each of the 5 neurons becomes the representative of a vehicle group. Then I fit a polynomial curve to each relationship to see the trend and make predictions, such as the estimated emissions of a car with an 8.2-liter engine (about 498 g/km).",
    "R² das curvas de tendência por relação": "R² of the trend curves by relationship",
    "R² da curva de tendência, de 0 a 1": "Trend curve R², from 0 to 1",
    "Cilindrada × eficiência: 0,63": "Engine size × efficiency: 0.63",
    "Cilindrada × eficiência": "Engine size × efficiency",
    "Cilindrada × CO₂: 0,65": "Engine size × CO₂: 0.65",
    "Cilindrada × CO₂": "Engine size × CO₂",
    "Eficiência × CO₂: 0,98": "Efficiency × CO₂: 0.98",
    "Eficiência × CO₂": "Efficiency × CO₂",
    "Gráfico de dispersão de veículos por cilindrada e emissão de CO₂, coloridos por grupo, com curva de tendência":
        "Scatter plot of vehicles by engine size and CO₂ emissions, colored by group, with a trend curve",
    "Veículos coloridos pelo grupo que a rede competitiva encontrou, com a curva de tendência entre cilindrada e CO₂.":
        "Vehicles colored by the group the competitive network found, with the trend curve between engine size and CO₂.",
    "O que os números mostram": "What the numbers show",
    "A cilindrada sozinha explica só parte da variação (R² perto de 0,64), enquanto eficiência e emissão andam quase juntas (R² de 0,98). Para melhorar, eu usaria mais variáveis, como tipo de combustível e peso do carro. Na LSTM, o R² caiu de 0,98 no treino para 0,92 no teste: ela generaliza bem, mas ainda erra nos picos mais bruscos.":
        "Engine size alone explains only part of the variation (R² around 0.64), while efficiency and emissions move almost together (R² of 0.98). To improve it, I would add more variables, such as fuel type and vehicle weight. For the LSTM, R² dropped from 0.98 in training to 0.92 on test: it generalizes well but still misses the sharpest spikes.",

    # ---------------- FolhaSã
    "FolhaSã: diagnóstico de doenças em folhas de tomate | Yuri Shiroiva": "FolhaSã: tomato leaf disease diagnosis | Yuri Shiroiva",
    "Classificador de 10 condições da folha do tomateiro com EfficientNet-B0. 99,9% de acurácia, F1-macro de 0,999, API em FastAPI e demo web.":
        "A classifier for 10 tomato leaf conditions with EfficientNet-B0. 99.9% accuracy, macro F1 of 0.999, a FastAPI API and a web demo.",
    "FolhaSã: diagnóstico de doenças em folhas de tomate": "FolhaSã: tomato leaf disease diagnosis",
    "Visão computacional · Práticas Extensionistas · PUCPR · 2026": "Computer vision · Extension Practice · PUCPR · 2026",
    "Um classificador que reconhece 10 condições da folha do tomateiro a partir de uma única foto. Acertou 99,9% das imagens de teste, que ele nunca tinha visto.":
        "A classifier that recognizes 10 tomato leaf conditions from a single photo. It got 99.9% of the test images right, images it had never seen.",
    "Autor (dados, modelo, API e interface)": "Author (data, model, API and interface)",
    "Práticas Extensionistas (prestação de serviço) na PUCPR": "Extension Practice (service project) at PUCPR",
    "Página de demonstração do FolhaSã aberta no navegador": "FolhaSã demo page open in the browser",
    "Quanto antes a doença aparece, menos a lavoura perde. A ideia era fazer o diagnóstico com uma foto.":
        "The earlier a disease is spotted, the less the crop loses. The idea was to diagnose it from a photo.",
    "Fiz como prestação de serviço, pensando no dia a dia de uma empresa de agtech. É um sistema completo de visão computacional, dos dados até a API, que reconhece nove doenças do tomateiro e a folha saudável.":
        "I built it as a service project, with the daily routine of an agtech company in mind. It is a complete computer vision system, from data to API, that recognizes nine tomato diseases and the healthy leaf.",
    "de acurácia no teste, em 2.180 imagens que não foram usadas no treino": "test accuracy, on 2,180 images not used in training",
    "erros em 2.180 folhas. Todo o resto foi classificado certo": "errors out of 2,180 leaves. Everything else was classified correctly",
    "de F1-macro: o modelo vai bem em todas as classes, inclusive nas raras": "macro F1: the model does well on every class, including the rare ones",
    "de treino numa GPU Tesla P100 na nuvem (30 épocas)": "of training on a cloud Tesla P100 GPU (30 epochs)",
    "Dados": "Data",
    "PlantVillage (tomate): 14.529 imagens divididas de forma estratificada em 10.169, 2.180 e 2.180 (treino, validação e teste). Imagens corrompidas ficaram de fora.":
        "PlantVillage (tomato): 14,529 images split in a stratified way into 10,169, 2,180 and 2,180 (training, validation and test). Corrupted images were left out.",
    "Transfer learning em duas fases": "Two-phase transfer learning",
    "Usei uma EfficientNet-B0 pré-treinada. Primeiro treinei só a cabeça, com o resto congelado, e depois liberei a rede inteira.":
        "I used a pretrained EfficientNet-B0. First I trained only the head with the rest frozen, then unfroze the whole network.",
    "Classes desbalanceadas": "Imbalanced classes",
    "Dei peso maior às classes raras na função de perda e escolhi o melhor modelo pelo F1-macro.":
        "I gave the rare classes a higher weight in the loss function and picked the best model by macro F1.",
    "Treino moderno": "Modern training",
    "Precisão mista (AMP), warmup com decaimento por cosseno, early stopping e checkpoints para retomar o treino.":
        "Mixed precision (AMP), warmup with cosine decay, early stopping and checkpoints to resume training.",
    "Modelo exportado para TorchScript e ONNX, API REST em FastAPI e uma página de demonstração em português.":
        "Model exported to TorchScript and ONNX, a REST API in FastAPI and a demo page in Portuguese.",
    "Página inicial do FolhaSã com o título Toda folha conta uma história":
        "FolhaSã home page with the headline “Toda folha conta uma história” (Every leaf tells a story)",
    "A página de demonstração que entreguei junto com o modelo.": "The demo page I delivered along with the model.",
    "O salto": "The jump",
    "Quando liberei a rede inteira, a acurácia de validação pulou de 0,63 para 0,97.":
        "When I unfroze the whole network, validation accuracy jumped from 0.63 to 0.97.",
    "Na primeira fase, só a cabeça aprende. Quando a rede toda passa a treinar, ela se ajusta às texturas das folhas e o resultado sobe de uma vez.":
        "In the first phase, only the head learns. Once the whole network trains, it adapts to the leaf textures and the result rises all at once.",
    "Curvas de perda e acurácia ao longo das épocas, com salto visível na segunda fase":
        "Loss and accuracy curves over the epochs, with a visible jump in the second phase",
    "Curva de treino, com as duas fases bem visíveis.": "Training curve, with both phases clearly visible.",
    "Todas as classes": "Every class",
    "As 10 classes passaram de 0,997 de F1, inclusive a mais rara.": "All 10 classes scored above 0.997 F1, including the rarest one.",
    "O vírus do mosaico tinha só 45 imagens no teste. Com o peso extra na função de perda, o modelo acertou todas (F1 = 1,0) em vez de ignorar essa classe.":
        "The mosaic virus had only 45 images in the test set. With the extra weight in the loss function, the model got all of them right (F1 = 1.0) instead of ignoring that class.",
    "Matriz de confusão com praticamente todos os valores na diagonal": "Confusion matrix with nearly all values on the diagonal",
    "Matriz de confusão no teste, com os 2 únicos erros fora da diagonal.": "Test confusion matrix, with the only 2 errors off the diagonal.",
    "Engenharia": "Engineering",
    "Configuração num lugar só": "Configuration in one place",
    "Um YAML tipado (OmegaConf com dataclasses) controla o experimento. Para trocar a EfficientNet por uma ResNet ou ConvNeXt, basta mudar uma linha.":
        "A typed YAML (OmegaConf with dataclasses) controls the experiment. To swap EfficientNet for a ResNet or ConvNeXt, you change a single line.",
    "Experimentos registrados": "Tracked experiments",
    "TensorBoard e MLflow ficam atrás da mesma interface, e cada execução salva métricas, curvas e relatórios.":
        "TensorBoard and MLflow sit behind the same interface, and every run saves metrics, curves and reports.",
    "Pronto para produção": "Production ready",
    "Exportei para TorchScript e ONNX conferindo se as saídas batem com o modelo original, e os checkpoints são carregados de forma segura.":
        "I exported to TorchScript and ONNX, checking that the outputs match the original model, and checkpoints are loaded safely.",
    "Sem GPU boa em casa": "No good GPU at home",
    "Minha GPU de 4 GB não dava conta, então levei o treino para uma Tesla P100 gratuita na nuvem e automatizei o ajuste da versão do PyTorch.":
        "My 4 GB GPU couldn't handle it, so I moved training to a free Tesla P100 in the cloud and automated the PyTorch version setup.",

    # ---------------- falhas
    "Detecção de falhas em peças metálicas | Yuri Shiroiva": "Defect detection in metal parts | Yuri Shiroiva",
    "Pipeline de visão computacional com OpenCV (CLAHE, Canny, morfologia e segmentação por forma) que detecta uma fissura em chapa metálica.":
        "A computer vision pipeline with OpenCV (CLAHE, Canny, morphology and shape-based segmentation) that detects a crack in a metal sheet.",
    "Detecção de falhas em peças metálicas": "Defect detection in metal parts",
    "Processamento de imagens · IA na Indústria 4.0 · PUCPR · 2026": "Image processing · AI in Industry 4.0 · PUCPR · 2026",
    "Um pipeline de visão computacional clássica, sem rede neural, que encontra e destaca uma rachadura numa chapa de metal.":
        "A classical computer vision pipeline, with no neural network, that finds and highlights a crack in a metal sheet.",
    "Disciplina IA na Indústria 4.0, na PUCPR": "AI in Industry 4.0 course at PUCPR",
    "Peça original, bordas detectadas pelo Canny e a fissura destacada em vermelho":
        "Original part, edges detected by Canny and the crack highlighted in red",
    "A ideia": "The idea",
    "Nem sempre precisa de deep learning. Neste caso, técnicas clássicas aplicadas uma depois da outra deram conta.":
        "You don't always need deep learning. Here, classical techniques applied one after another did the job.",
    "Cada técnica trabalha em cima do resultado da anterior, e salvei todas as imagens intermediárias para o relatório técnico.":
        "Each technique works on the output of the previous one, and I saved every intermediate image for the technical report.",
    "A peça é uma chapa sintética que o próprio script gera, sempre igual (semente fixa). Ela tem rebites e manchas de corrosão que o pipeline não pode confundir com a falha.":
        "The part is a synthetic sheet generated by the script itself, always the same (fixed seed). It has rivets and corrosion spots that the pipeline must not mistake for the defect.",
    "O pipeline": "The pipeline",
    "Escala de cinza": "Grayscale",
    "A cor não ajuda a achar a fissura, e com um canal só as próximas etapas ficam mais simples.":
        "Color doesn't help find the crack, and a single channel keeps the next steps simpler.",
    "Suavização gaussiana": "Gaussian blur",
    "Kernel 7×7 remove o ruído da superfície antes de procurar bordas.": "A 7×7 kernel removes surface noise before looking for edges.",
    "Realce com CLAHE": "CLAHE enhancement",
    "Equalização adaptativa (clip 2,0, grade 8×8) compensa a iluminação desigual da chapa.":
        "Adaptive equalization (clip 2.0, 8×8 grid) compensates for the uneven lighting on the sheet.",
    "Bordas com Canny": "Canny edges",
    "Limiares 50/150 destacam as transições fortes, que são a fissura e os rebites.":
        "Thresholds of 50/150 highlight the strong transitions, which are the crack and the rivets.",
    "Fechamento morfológico": "Morphological closing",
    "Elipse 5×5 em 2 iterações reconecta os trechos quebrados da fissura.": "A 5×5 ellipse over 2 iterations reconnects the broken parts of the crack.",
    "Segmentação por forma": "Shape-based segmentation",
    "Mantém só componentes longos (diagonal &gt; 60 px) e alongados (razão &gt; 2), descartando os rebites redondos.":
        "Keeps only long (diagonal &gt; 60 px) and elongated (ratio &gt; 2) components, discarding the round rivets.",
    "Resultado": "Result",
    "A fissura é pintada de vermelho e marcada com uma caixa “FALHA DETECTADA”.": "The crack is painted red and marked with a “DEFECT DETECTED” box.",
    "Painel com as oito etapas do pipeline, da imagem original ao resultado": "Panel with the eight pipeline steps, from the original image to the result",
    "As etapas lado a lado, da imagem original à falha detectada.": "The steps side by side, from the original image to the detected defect.",
    "Os limiares foram ajustados para esta cena. Em fotos reais, com iluminação e texturas variadas, o próximo passo seria calibrá-los num conjunto de imagens ou trocar a segmentação por um modelo treinado.":
        "The thresholds were tuned for this scene. On real photos, with varied lighting and textures, the next step would be to calibrate them on a set of images or replace the segmentation with a trained model.",
}

TR.update({
    "Risco de crédito com Home Credit": "Credit risk with Home Credit",
    "Da estimativa de inadimplência ao monitoramento, em cinco notebooks reproduzíveis no Kaggle.": "From default prediction to model monitoring, in five reproducible Kaggle notebooks.",
    "Machine learning aplicado a crédito": "Machine learning for credit risk",
    "A pergunta": "The question",
    "O que muda quando passamos de um ranking de risco para uma decisão de crédito?": "What changes when a risk ranking becomes a credit decision?",
    "O ponto de partida é a competição Home Credit Default Risk. Cada linha representa uma solicitação de crédito. O projeto usa o histórico disponível para estimar o risco e investiga separadamente a qualidade do ranking, das probabilidades e do limiar de decisão.": "The starting point is the Home Credit Default Risk competition. Each row represents a loan application. The project uses available history to estimate risk and examines ranking quality, probability estimates and decision thresholds separately.",
    "Os cinco notebooks": "The five notebooks",
    "Exploração e baseline": "Exploration and baseline",
    "Explora o desbalanceamento do alvo e treina um LightGBM usando apenas as tabelas de solicitações. A validação estratificada gera previsões fora da amostra de treinamento de cada fold, avaliadas por ROC-AUC e Average Precision.": "Explores class imbalance and trains LightGBM using only the application tables. Stratified validation produces predictions on each fold’s held-out records, evaluated with ROC-AUC and average precision.",
    "Atributos relacionais": "Relational features",
    "Agrega históricos de bureau, contratos anteriores, parcelas, saldos e cartões em uma linha por solicitação. A comparação com e sem essas variáveis mede a contribuição dos históricos no mesmo protocolo de validação.": "Aggregates bureau records, previous contracts, installments, balances and card histories into one row per application. Comparing models with and without these features measures the contribution of credit history under the same validation protocol.",
    "Ensemble com previsões fora do fold": "Ensembling out-of-fold predictions",
    "Combina LightGBM, XGBoost e CatBoost por blending e stacking. As previsões fora do fold alimentam o modelo de segundo nível.": "Combines LightGBM, XGBoost and CatBoost through blending and stacking. Out-of-fold predictions feed the second-level model.",
    "Calibração, SHAP e limiar": "Calibration, SHAP and thresholds",
    "Investiga se as probabilidades acompanham as frequências observadas, explora quais atributos influenciam as previsões com SHAP e examina como o custo dos erros afeta a escolha do limiar.": "Checks whether predicted probabilities match observed frequencies, uses SHAP to explore which features influence predictions, and examines how error costs affect the choice of threshold.",
    "Monitoramento de risco": "Risk monitoring",
    "Usa PSI para detectar mudanças de distribuição, inspeciona métricas por segmento e usa bootstrap para estimar incerteza. A avaliação de desempenho precisa de desfechos observados.": "Uses PSI to detect distribution shifts, inspects metrics by segment and uses bootstrapping to estimate uncertainty. Performance evaluation requires observed outcomes.",
    "Como reproduzir": "How to reproduce",
    "Baixe os notebooks, importe-os em ordem no Kaggle e anexe os dados da competição. Use FAST_MODE quando disponível para testar o fluxo. Os notebooks de calibração e monitoramento reexecutam as etapas de que dependem.": "Download the notebooks, import them into Kaggle in order and attach the competition dataset. Use FAST_MODE where available to test the workflow. The calibration and monitoring notebooks rerun the stages they depend on.",
    "Abrir a competição no Kaggle": "Open the Kaggle competition",
    "Escopo da avaliação": "Evaluation scope",
    "Os notebooks contêm código e instruções. As métricas e gráficos dependem da execução com os dados da competição. Uma aplicação real ainda exigiria validação temporal, revisão dos custos dos erros e governança do modelo.": "The notebooks contain code and instructions. Metrics and plots require running them with the competition data. A real-world application would also require temporal validation, a review of error costs and model governance.",
    "Python, LightGBM, XGBoost, CatBoost, SHAP,": "Python, LightGBM, XGBoost, CatBoost, SHAP,",
    "Risco de crédito com Home Credit | Yuri Shiroiva": "Credit risk with Home Credit | Yuri Shiroiva",
    "Python · LightGBM · XGBoost · CatBoost · SHAP": "Python · LightGBM · XGBoost · CatBoost · SHAP",
    "Home Credit": "Home Credit",
    "Nesta página": "On this page",
    "Base de treino": "Training data",
    "Só 8,07% das solicitações foram rotuladas com dificuldade de pagamento.": "Only 8.07% of applications were labeled as having repayment difficulties.",
    "Distribuição de TARGET em 307.511 solicitações": "TARGET distribution across 307,511 applications",
    "Sem dificuldade registrada": "No recorded repayment difficulty",
    "Com dificuldade registrada": "Recorded repayment difficulty",
    "282.686 (91,93%)": "282,686 (91.93%)",
    "24.825 (8,07%)": "24,825 (8.07%)",
    "Dados da competição": "Competition data",
    "Contagens na tabela 4.6 de Cvitkovic": "Counts in Cvitkovic’s table 4.6",
    "Com esse desbalanceamento, classificar todas as solicitações como negativas daria 91,93% de acurácia. O baseline usa ROC-AUC e Average Precision para avaliar o ranking de risco.": "With this class imbalance, predicting the negative class for every application would yield 91.93% accuracy. The baseline uses ROC-AUC and average precision to evaluate the risk ranking.",
    "Simulador de decisão": "Decision simulator",
    "Quanto custa deixar um caso de risco passar?": "What is the cost of missing a high-risk case?",
    "O notebook 04 testa custos hipotéticos de 1 para um falso alerta e 10 para um caso de risco que passa sem alerta. Nesta simulação, varie a probabilidade e o custo para comparar a perda esperada de cada ação.": "Notebook 04 tests hypothetical costs of 1 for a false alert and 10 for a missed case. Change the probability and cost in this simulation to compare the expected loss of each action.",
    "Perda esperada por solicitação (cenário hipotético)": "Expected loss per application (hypothetical scenario)",
    "Probabilidade de dificuldade": "Probability of repayment difficulty",
    "Custo de um caso sem alerta": "Cost of a missed case",
    "10×": "10×",
    "Sinalizar risco": "Flag as high risk",
    "Seguir sem alerta": "Proceed without an alert",
    "Limiar teórico para sinalizar risco": "Theoretical threshold for flagging risk",
    "Exemplo inicial com probabilidade de 12%. As duas barras usam a mesma escala em cada cenário.": "The initial example uses a probability of 12%. Both bars share the same scale within each scenario.",
    "Se a probabilidade estimada for p, a perda de sinalizar é (1 − p) × 1 e a de seguir sem alerta é p × o custo do caso perdido. O limiar teórico é o ponto em que as perdas se igualam. No notebook, o limiar é escolhido empiricamente no conjunto de desenvolvimento e avaliado em uma amostra reservada.": "For an estimated probability p, the expected loss of flagging is (1 − p) × 1 and the expected loss of proceeding without an alert is p × the missed-case cost. The theoretical threshold is where the two losses are equal. The notebook selects the threshold empirically on the development set and evaluates it on a holdout sample.",
})

TR.update({
    "Home Credit Default Risk — Credit Risk Intelligence": "Home Credit Default Risk — Credit Risk Intelligence",
    "Home Credit Default Risk — Credit Risk Intelligence | Yuri Shiroiva": "Home Credit Default Risk — Credit Risk Intelligence | Yuri Shiroiva",
    "Classificação desbalanceada, calibração e monitoramento de risco de crédito em cinco notebooks Python.": "Imbalanced classification, calibration and credit risk monitoring in five Python notebooks.",
    "Ir para o estudo de caso": "Skip to the case study",
    "Solicitações rotuladas na base": "Labeled applications in the dataset",
    "Classe positiva na base": "Positive class in the dataset",
    "Métodos no protocolo comparativo": "Methods in the comparative protocol",
    "307.511": "307,511",
    "Arquitetura": "Architecture",
    "Desempenho": "Performance",
    "Diagnósticos": "Diagnostics",
    "Notebooks": "Notebooks",
    "O ponto de partida é a competição Home Credit Default Risk. Cada linha representa uma solicitação de crédito. O estudo combina os dados da solicitação com históricos de crédito para investigar três questões: quem tem maior risco, quão confiável é a probabilidade estimada e quais erros surgem ao aplicar um limiar.": "The study starts from the Home Credit Default Risk competition. Each row represents one credit application. The study combines application data with credit history to investigate three questions: who ranks higher in risk, how reliable the estimated probability is, and what errors arise at a decision threshold.",
    "O notebook 04 testa custos hipotéticos de 1 para um falso alerta e 10 para um caso de risco que passa sem alerta. Nesta simulação, varie a probabilidade e os custos para comparar a perda esperada de cada ação.": "Notebook 04 tests hypothetical costs of 1 for a false alert and 10 for a missed case. Change the probability and both costs to compare the expected loss of each action.",
    "Custo de um falso alerta": "False-alert cost",
    "A perda esperada de sinalizar é (1 − p) × custo do falso alerta. A de seguir sem alerta é p × custo do caso perdido. O limiar teórico iguala as perdas sob essas premissas.": "The expected loss of flagging is (1 − p) × false-alert cost. The expected loss of proceeding is p × missed-case cost. The theoretical threshold equalizes the two losses under those assumptions.",
    "Análise do limiar com dados rotulados": "Threshold analysis with labeled data",
    "A V4 escolhe o limiar com previsões calibradas por cross-fitting no desenvolvimento. O holdout avalia o limiar fixado no desenvolvimento. Os custos são hipotéticos e o sinal indica risco para revisão.": "V4 selects the threshold using cross-fitted calibrated development predictions. The holdout evaluates the threshold fixed on development data. Costs are hypothetical and flags indicate risk for review.",
    "Aguardando os agregados da V4. A matriz de confusão e a curva de custo serão exibidas após a integração.": "Waiting for V4 aggregates. The confusion matrix and cost curve will appear after integration.",
    "Home Credit Dataset": "Home Credit Dataset",
    "Data Validation": "Data Validation",
    "Feature Engineering": "Feature Engineering",
    "Model Training": "Model Training",
    "Cross-Validation": "Cross-Validation",
    "Ensemble Learning": "Ensemble Learning",
    "Probability Calibration": "Probability Calibration",
    "Explainability": "Explainability",
    "Decision Analysis": "Decision Analysis",
    "Model Monitoring": "Model Monitoring",
    "Arquitetura técnica": "Technical architecture",
    "Fluxo dos notebooks. A validação de dados inclui checagens de chaves, rótulos e qualidade. O monitoramento implementado compara amostras da competição.": "Notebook workflow. Data validation includes key, label and quality checks. The implemented monitoring compares competition samples.",
    "Implementado nos notebooks: preparação relacional, experimentos de classificação, calibração e diagnóstico offline.": "Implemented in the notebooks: relational preparation, classification experiments, calibration and offline diagnostics.",
    "Escopo conceitual: comparação por safras temporais, acompanhamento de desfechos e governança de decisões em produção.": "Conceptual scope: time-cohort comparisons, outcome tracking and production decision governance.",
    "Pendente": "Pending",
    "Tabela de métricas comparativas": "Comparative metrics table",
    "Cinco métodos na mesma amostra rotulada": "Five methods on the same labeled sample",
    "Modelo": "Model",
    "LightGBM": "LightGBM",
    "XGBoost": "XGBoost",
    "CatBoost": "CatBoost",
    "Blending": "Blending",
    "Stacking": "Stacking",
    "ROC-AUC": "ROC-AUC",
    "Average Precision": "Average Precision",
    "Brier Score": "Brier Score",
    "Model Performance — Comparative Evaluation": "Model Performance — Comparative Evaluation",
    "Aguardando execução/validação": "Awaiting execution and validation",
    "Amostra de avaliação: holdout estratificado de 20% do application_train da V3, com semente 42. Tamanho observado pendente.": "Evaluation sample: V3 stratified 20% holdout from application_train, seed 42. Observed sample size pending.",
    "A V3 usa quatro folds estratificados no desenvolvimento completo, ou três em FAST_MODE. O blending usa uma média simples e o stacking usa regressão logística treinada com previsões fora do fold. A comparação usa scores brutos no mesmo holdout.": "V3 uses four stratified development folds in full mode or three in FAST_MODE. Blending is a simple average and stacking uses logistic regression fitted on out-of-fold predictions. The comparison uses raw scores from the same holdout.",
    "ROC-AUC e Average Precision favorecem valores maiores. Brier Score favorece valores menores. Destaques indicam a melhor estimativa pontual por coluna.": "Higher ROC-AUC and average precision are better. Lower Brier score is better. Highlights mark the best point estimate in each column.",
    "Model Diagnostics & Explainability": "Model Diagnostics & Explainability",
    "Model Discrimination": "Model Discrimination",
    "ROC mostra a relação entre recall e taxa de falsos positivos. Precision–Recall evidencia o custo em precisão ao recuperar mais positivos. A prevalência do holdout é a referência para interpretar Average Precision.": "ROC shows the trade-off between recall and false-positive rate. Precision?recall shows the precision cost of recovering more positives. Holdout prevalence is the reference for interpreting average precision.",
    "Aguardando curvas ROC e Precision–Recall. Importe v3_holdout_predictions.csv para gerar as curvas e preencher a tabela comparativa.": "Waiting for ROC and precision–recall curves. Import v3_holdout_predictions.csv to generate both curves and populate the comparison table.",
    "Explainable AI": "Explainable AI",
    "O TreeExplainer analisa um LightGBM de 500 árvores configurado para explicabilidade, ajustado no desenvolvimento. O summary plot mostra direção e dispersão das contribuições e a importância global usa a média de |SHAP| em até 250 observações do holdout. Waterfall descreve uma previsão individual. Essas contribuições representam associações aprendidas pelo modelo. Inferência causal exigiria um desenho de avaliação próprio.": "TreeExplainer analyzes a separate LightGBM configured with 500 trees and fitted on the development set. The summary plot shows contribution direction and spread, and global importance averages |SHAP| over up to 250 holdout observations. A waterfall explains an individual prediction. These contributions reflect associations learned by the model. Causal inference would require a separate study design.",
    "Aguardando a importância SHAP da V4 e a imagem do summary plot. O waterfall é opcional e depende de exportação adicional.": "Waiting for V4 SHAP importance and a summary-plot image. The optional waterfall requires a separate export.",
    "A curva de confiabilidade compara a probabilidade média prevista com a frequência observada por faixa. ROC-AUC mede ordenação. Brier mede erro quadrático das probabilidades e Log Loss penaliza previsões erradas com alta confiança. A V4 compara o blend bruto e calibrado no holdout.": "The reliability curve compares mean predicted probability with observed frequency by bin. ROC-AUC measures ranking. Brier measures squared probability error and log loss penalizes confident errors. V4 compares the raw and calibrated blend on the holdout.",
    "Aguardando as previsões calibradas e métricas de holdout da V4.": "Waiting for V4 calibrated predictions and holdout metrics.",
    "Data Drift & Monitoring": "Data Drift & Monitoring",
    "O PSI resume diferenças de distribuição entre desenvolvimento e holdout. Diferenças de distribuição exigem métricas com rótulos para investigar degradação preditiva. A V5 calcula métricas por segmento e intervalos bootstrap no holdout. O split é aleatório e a comparação é transversal. Os scores de referência são OOF e os de avaliação vêm da inferência no holdout, o que também pode alterar a distribuição.": "PSI summarizes distribution differences between development and holdout. Investigating predictive degradation requires labeled performance metrics. V5 computes segment metrics and bootstrap intervals on the holdout. The split is random and the comparison is cross-sectional. Reference scores are out-of-fold, and evaluation scores come from holdout inference, which can also affect the distribution.",
    "Aguardando PSI, métricas por segmento e intervalos bootstrap da V5. Distribuições por população exigem gráficos adicionais da execução.": "Waiting for V5 PSI, segment metrics and bootstrap intervals. Population distributions require additional plots from the run.",
    "V1 — Baseline Modeling": "V1 — Baseline Modeling",
    "Python · Pandas · LightGBM · scikit-learn": "Python · Pandas · LightGBM · scikit-learn",
    "v1_cv_metrics.csv": "v1_cv_metrics.csv",
    "Estabelecer um baseline de LightGBM com atributos da solicitação.": "Establish a LightGBM baseline with application features.",
    "Ferramentas": "Tools",
    "Competências": "Skills",
    "Exploração do alvo, classificação desbalanceada e validação estratificada.": "Target exploration, imbalanced classification and stratified validation.",
    "Evidência disponível": "Available evidence",
    "Código disponível. Execução ainda sem saída publicada.": "Code available. Run output has yet to be published.",
    "Saída esperada": "Expected output",
    "Ver no GitHub": "View on GitHub",
    "Baixar notebook": "Download notebook",
    "V2 — Advanced Feature Engineering": "V2 — Advanced Feature Engineering",
    "Pandas · NumPy · LightGBM": "Pandas · NumPy · LightGBM",
    "experimentos_v2.csv": "experimentos_v2.csv",
    "Medir a contribuição dos históricos no mesmo particionamento da V2.": "Measure the contribution of credit history within the same V2 split.",
    "Junções por chave, agregação por solicitação e atributos financeiros e temporais.": "Key-based joins, application-level aggregation and financial and temporal features.",
    "V3 — Ensemble Learning": "V3 — Ensemble Learning",
    "LightGBM · XGBoost · CatBoost · scikit-learn": "LightGBM · XGBoost · CatBoost · scikit-learn",
    "v3_model_comparison.csv": "v3_model_comparison.csv",
    "Comparar três modelos de boosting, blending e stacking num holdout comum.": "Compare three boosting models, blending and stacking on a common holdout.",
    "Gradient boosting, previsões OOF e regressão logística no segundo nível.": "Gradient boosting, OOF predictions and second-level logistic regression.",
    "V4 — Explainable AI & Calibration": "V4 — Explainable AI & Calibration",
    "SHAP · scikit-learn · Matplotlib": "SHAP · scikit-learn · Matplotlib",
    "v4_calibration_holdout_metrics.csv": "v4_calibration_holdout_metrics.csv",
    "Avaliar as probabilidades do blend e explicar um LightGBM separado.": "Evaluate blend probabilities and explain a separate LightGBM.",
    "Calibração sigmoide e isotônica, Brier Score e otimização de limiar.": "Sigmoid and isotonic calibration, Brier score and threshold optimization.",
    "V5 — Model Risk Management": "V5 — Model Risk Management",
    "Pandas · NumPy · scikit-learn · Matplotlib": "Pandas · NumPy · scikit-learn · Matplotlib",
    "v5_psi_features.csv": "v5_psi_features.csv",
    "Investigar estabilidade e incerteza no holdout rotulado.": "Investigate stability and uncertainty on the labeled holdout.",
    "PSI, drift, análise por segmentos, bootstrap e comunicação de risco.": "PSI, drift, segment analysis, bootstrap and risk communication.",
    "Research & Development Pipeline": "Research & Development Pipeline",
    "Para reproduzir, importe os notebooks no Kaggle, anexe a base da competição e comece com FAST_MODE quando disponível. Faça uma execução completa para obter métricas comparáveis.": "To reproduce, import the notebooks into Kaggle, attach the competition dataset, and start with FAST_MODE where available. Run the full experiment for comparable results.",
    "Abrir a competição no Kaggle": "Open the Kaggle competition",
    "Contrato de integração dos resultados": "Results integration contract",
})

TR.update({
    "É possível prever dificuldades de pagamento?": "Can we predict repayment difficulties?",
    "É possível prever dificuldades de pagamento? | Yuri Shiroiva": "Can we predict repayment difficulties? | Yuri Shiroiva",
    "Uma investigação sobre classificação, calibração e decisões de risco de crédito com dados do Home Credit.": "An investigation into classification, calibration, and credit risk decisions using Home Credit data.",
    "O histórico de crédito melhorou a ordenação de risco. No holdout da comparação, o LightGBM teve a maior ROC-AUC, de 0,7900. A calibração isotônica do blend reduziu ligeiramente o erro das probabilidades, enquanto o limiar escolhido no desenvolvimento sinalizou 28,46% das solicitações do holdout.": "Credit history improved risk ranking. LightGBM had the highest holdout ROC-AUC at 0.7900. Isotonic calibration of the blend slightly reduced probability error, while the threshold selected on development data flagged 28.46% of holdout applications.",
    "Uma análise de risco precisa ordenar solicitações para revisão, estimar a frequência esperada de dificuldades e tornar explícito o custo de errar. Esses objetivos pedem métricas diferentes.": "A risk analysis needs to rank applications for review, estimate the expected frequency of repayment difficulties, and make error costs explicit. Each objective calls for different metrics.",
    "Na base de treino, prever a classe negativa para todas as solicitações já daria 91,93% de acurácia e recuperaria zero casos positivos. A primeira hipótese do estudo é que os dados da solicitação permitem construir um ranking melhor do que uma referência sem informação.": "In the training set, predicting the negative class for every application would yield 91.93% accuracy and recover zero positive cases. The first hypothesis is that application data can rank risk better than an uninformative reference.",
    "O problema": "The problem",
    "Figura 1. Quantas solicitações registraram dificuldade de pagamento?": "Figure 1. How many applications recorded repayment difficulty?",
    "A tabela application_train reúne 307.511 solicitações com um rótulo binário de dificuldade de pagamento. A competição fornece também registros históricos de crédito, contratos anteriores, parcelas, cartões e saldos. A unidade de análise é a solicitação atual.": "The application_train table contains 307,511 applications with a binary repayment-difficulty label. The competition also provides credit bureau records, previous contracts, installments, card activity, and balances. The current application is the unit of analysis.",
    "A classe positiva responde por 8,07% da base. Essa prevalência ajuda a interpretar a Average Precision, especialmente quando passamos de um ranking para um limiar concreto de revisão.": "The positive class accounts for 8.07% of the dataset. This prevalence helps interpret average precision, especially when moving from a ranking to a specific review threshold.",
    "Os dados": "The data",
    "Comecei com LightGBM e atributos da solicitação. A V1 usa três folds estratificados em FAST_MODE. Cada fold avalia registros que o modelo daquele fold ainda não viu.": "I started with LightGBM and application attributes. V1 uses three stratified folds in FAST_MODE. Each fold evaluates records its model has yet to see.",
    "ROC-AUC mede a capacidade de ordenar um caso positivo acima de um negativo. Average Precision resume a precisão ao longo do recall e informa quantos dos casos priorizados tendem a ser positivos. Nesta rodada, a ROC-AUC variou de 0,7405 a 0,7560.": "ROC-AUC measures the ability to rank a positive case above a negative one. Average precision summarizes precision as recall changes and helps quantify how many prioritized cases tend to be positive. In this run, ROC-AUC ranged from 0.7405 to 0.7560.",
    "Fonte: v1_cv_metrics.csv. Métricas calculadas por fold na subamostra da V1.": "Source: v1_cv_metrics.csv. Metrics computed per fold on the V1 subsample.",
    "Construindo o primeiro modelo": "Building the first model",
    "Primeiro modelo": "Baseline",
    "Para testar a segunda hipótese, agreguei os históricos por solicitação antes de treinar. Contagens de contratos, estatísticas de saldo e renda, atrasos e atributos temporais passam a compor uma única linha por solicitação. As duas variantes da V2 usam os mesmos folds.": "To test the second hypothesis, I aggregated credit histories by application before training. Contract counts, balance and income statistics, delays, and temporal features become one row per application. Both V2 variants use the same folds.",
    "Fonte: experimentos_v2.csv. ROC-AUC calculada sobre previsões fora do fold na V2.": "Source: experimentos_v2.csv. ROC-AUC computed on V2 out-of-fold predictions.",
    "Com o histórico, a ROC-AUC OOF subiu de 0,7681 para 0,7862, uma diferença de 0,0182. Essa é uma comparação pareada pelo particionamento da V2. A V1 e o holdout da V3 respondem a perguntas distintas.": "With credit history, out-of-fold ROC-AUC rose from 0.7681 to 0.7862, a difference of 0.0182. The comparison uses matching V2 splits. V1 and the V3 holdout answer different questions.",
    "O histórico de crédito acrescenta informação?": "Does credit history add information?",
    "Histórico relacional": "Credit history",
    "Comparei LightGBM, XGBoost e CatBoost com uma média de pesos iguais e um stacking logístico. O segundo nível é treinado com previsões fora do fold no desenvolvimento. Os cinco métodos são avaliados no mesmo holdout estratificado de 20%, com semente 42.": "I compared LightGBM, XGBoost, and CatBoost with an equal-weight blend and logistic stacking. The second level is fitted on out-of-fold development predictions. All five methods are evaluated on the same stratified 20% holdout, using seed 42.",
    "Aguardando métricas da V3.": "Awaiting V3 metrics.",
    "Amostra de avaliação: holdout estratificado de 20% do application_train da V3, com semente 42. Tamanho observado pendente.": "Evaluation sample: V3 stratified 20% holdout from application_train, seed 42. Observed sample size pending.",
    "Aguardando as curvas do holdout da V3.": "Awaiting V3 holdout curves.",
    "No holdout de 61.503 solicitações, LightGBM obteve a maior ROC-AUC (0,7900), a maior Average Precision (0,2945) e o menor Brier Score (0,06536). A diferença de ROC-AUC entre LightGBM e stacking foi de aproximadamente 0,0017. O experimento fornece estimativas pontuais e não mede a incerteza dessa diferença.": "On the 61,503-application holdout, LightGBM had the highest ROC-AUC (0.7900), highest average precision (0.2945), and lowest Brier score (0.06536). Its ROC-AUC lead over stacking was about 0.0017. The experiment gives point estimates and does not quantify uncertainty in that difference.",
    "O que o LightGBM usa para ordenar risco?": "What does LightGBM use to rank risk?",
    "A análise SHAP usa um LightGBM explicativo de 500 árvores, ajustado no desenvolvimento e avaliado para explicação em 250 casos do holdout. O ranking agregado usa a média da magnitude das contribuições. A variável APP_EXT_MEAN, média dos scores externos, lidera esse ranking. O SHAP descreve associações aprendidas pelo modelo.": "The SHAP analysis uses a separate 500-tree LightGBM fitted on development data and explained on 250 holdout cases. The aggregate ranking uses the mean magnitude of contributions. APP_EXT_MEAN, the mean of external scores, leads this ranking. SHAP describes associations learned by the model.",
    "Aguardando a importância SHAP exportada pela V4.": "Awaiting SHAP importance exported by V4.",
    "Fonte: v4_shap_feature_importance.csv. As contribuições referem-se ao LightGBM explicativo e são medidas na escala de saída do TreeExplainer.": "Source: v4_shap_feature_importance.csv. Contributions refer to the explanatory LightGBM and use the TreeExplainer output scale.",
    "Modelos mais complexos são melhores?": "Are more complex models better?",
    "Comparação de modelos": "Model comparison",
    "Um ranking pode funcionar bem e ainda produzir probabilidades sistematicamente altas ou baixas. A curva de calibração compara a probabilidade média prevista com a frequência observada em grupos por quantis. O Brier Score mede o erro quadrático das probabilidades e o Log Loss penaliza erros com alta confiança.": "A ranking can work well while producing probabilities that are systematically high or low. The calibration curve compares average predicted probability with observed frequency in quantile bins. The Brier score measures squared probability error, and log loss penalizes confident mistakes.",
    "Aguardando o holdout calibrado da V4.": "Awaiting V4 calibrated holdout results.",
    "No blend estudado na V4, a calibração isotônica reduziu o Brier de 0,06552 para 0,06548 e o Log Loss de 0,23623 para 0,23597. A Average Precision caiu de 0,29185 para 0,28499. A correção de escala teve um ganho pequeno nas métricas probabilísticas e alterou a ordenação por empates.": "For the blend studied in V4, isotonic calibration reduced Brier from 0.06552 to 0.06548 and log loss from 0.23623 to 0.23597. Average precision fell from 0.29185 to 0.28499. Rescaling slightly improved probability metrics and changed the ranking through ties.",
    "Podemos confiar nas probabilidades?": "Can we trust the probabilities?",
    "Calibração": "Calibration",
    "Figura 5. Em que ponto vale sinalizar o risco?": "Figure 5. At what point does a risk flag reduce expected loss?",
    "Em um cenário hipotético, sinalizar tem perda esperada (1 − p) × custo de falso alerta. Seguir sem sinal tem perda p × custo de um caso perdido. O cruzamento das duas retas é o limiar teórico. Altere os custos e a probabilidade para observar as consequências dessas premissas.": "In a hypothetical scenario, flagging has expected loss (1 − p) × false-alert cost. Proceeding without a flag has loss p × missed-case cost. The crossing of the two lines is the theoretical threshold. Change the costs and probability to see the consequences of these assumptions.",
    "Fonte: cálculo analítico sob custos hipotéticos. As curvas são teóricas.": "Source: analytical calculation under hypothetical costs. The curves are theoretical.",
    "Como o limiar se comporta nos dados rotulados?": "How does the threshold behave on labeled data?",
    "A análise abaixo muda o limiar e os custos apenas no desenvolvimento. A avaliação independente mantém o limiar de 9% da V4, selecionado com previsões calibradas por cross-fitting e custos de 1 e 10. Um sinal representa encaminhamento para revisão.": "The analysis below changes thresholds and costs on development data only. The independent evaluation keeps the V4 threshold of 9%, selected with cross-fitted calibrated predictions and costs of 1 and 10. A flag means referral for review.",
    "Aguardando os agregados rotulados da V4.": "Awaiting labeled V4 aggregates.",
    "No holdout, esse ponto sinalizou 17.505 solicitações (28,46%). Recuperou 68,54% dos casos positivos e teve precisão de 19,44%. O volume de revisão é parte central da decisão sobre a utilidade do limiar.": "On the holdout, this point flagged 17,505 applications (28.46%). It recovered 68.54% of positive cases, with 19.44% precision. Review volume is central to deciding whether a threshold is useful.",
    "Da previsão à decisão": "From prediction to decision",
    "Decisão": "Decision",
    "A V5 compara 246.008 observações de desenvolvimento com 61.503 do holdout, um split aleatório. O PSI mede mudanças nas proporções por faixa; os scores OOF do desenvolvimento e os scores inferidos no holdout também diferem no modo de geração. O PSI do score foi 0,0273 neste ensaio.": "V5 compares 246,008 development observations with 61,503 holdout observations from a random split. PSI measures changes in bin proportions; out-of-fold development scores and inferred holdout scores also differ in how they are generated. Score PSI was 0.0273 in this diagnostic run.",
    "Aguardando os agregados de monitoramento da V5.": "Awaiting V5 monitoring aggregates.",
    "Fonte: v5_psi_features.csv, v5_segments.csv, v5_bootstrap_ci.csv, v5_data_quality.csv e relatório de monitoramento da V5.": "Source: v5_psi_features.csv, v5_segments.csv, v5_bootstrap_ci.csv, v5_data_quality.csv, and the V5 monitoring report.",
    "No limiar congelado, a taxa de sinalização foi de 47,18% no grupo de até 30 anos e 12,66% acima de 60. As prevalências também diferiram entre esses grupos. Os resultados por faixa são diagnósticos e não estabelecem equidade. O intervalo bootstrap de 95% para ROC-AUC do blend calibrado foi de 0,7818 a 0,7940 no holdout.": "At the frozen threshold, the flag rate was 47.18% for applicants aged 30 or younger and 12.66% above age 60. Prevalence also differed between these groups. These segment results are diagnostic and do not establish fairness. The calibrated blend’s 95% bootstrap ROC-AUC interval was 0.7818 to 0.7940 on the holdout.",
    "O que acontece quando os dados mudam?": "What happens when the data changes?",
    "Monitoramento": "Monitoring",
    "O histórico acrescentou capacidade de discriminação no experimento relacional. No holdout, o ensemble não trouxe ganho pontual sobre o LightGBM, e a calibração do blend produziu uma melhora pequena no erro probabilístico. O limiar expõe um compromisso entre recuperar dificuldades reais e gerar alertas para revisão.": "Credit history improved discrimination in the relational experiment. On the holdout, the ensemble showed no point-estimate gain over LightGBM, and calibrating the blend slightly improved probability error. The threshold exposes a trade-off between detecting repayment difficulties and generating alerts for review.",
    "Para aplicação bancária, seriam necessários validação por safras de originação, controle de vazamento temporal, análise de equidade e custos representativos da operação. Também seria preciso monitorar desfechos com uma janela de observação definida e estabelecer governança para mudanças de política.": "A banking application would require validation by origination cohort, checks for temporal leakage, fairness analysis, and operationally representative costs. It would also need outcome monitoring over a defined observation window and governance for policy changes.",
    "Limitações e conclusões": "Limitations and conclusions",
    "Conclusões": "Conclusions",
    "Baseline e validação cruzada": "Baseline and cross-validation",
    "Ver no GitHub": "View on GitHub",
    "Baixar notebook": "Download notebook",
    "Engenharia relacional": "Relational feature engineering",
    "Boosting e ensembles": "Boosting and ensembles",
    "Explicabilidade, calibração e limiar": "Explainability, calibration, and threshold",
    "Monitoramento e incerteza": "Monitoring and uncertainty",
    "O código usa Python, Pandas, NumPy, scikit-learn, LightGBM, XGBoost, CatBoost, SHAP e Matplotlib no ambiente Kaggle. Anexe a base da competição a cada notebook. O contrato de integração descreve os arquivos de saída e o importador que calcula os agregados públicos.": "The code uses Python, Pandas, NumPy, scikit-learn, LightGBM, XGBoost, CatBoost, SHAP, and Matplotlib in Kaggle. Attach the competition dataset to each notebook. The integration contract describes the exports and the importer that computes public aggregates.",
    "Repositório GitHub": "GitHub repository",
    "Dataset no Kaggle": "Kaggle dataset",
    "Contrato de integração dos resultados": "Results integration contract",
    "Metodologia e código": "Methods and code",
    "Ir para o estudo de caso": "Skip to the case study",
    "← Portfólio": "← Portfolio",
    "Home Credit Default Risk": "Home Credit Default Risk",
    "26 nov. 2026": "Nov 26, 2026",
    "8 min de leitura": "8 min read",
    "GitHub": "GitHub",
    "Sumário": "Contents",
    "Neste artigo": "In this article",
    "Data Science · IA · Python": "Data Science · AI · Python",
})

TR.update({"Na V3, a execução completa usa quatro folds estratificados no desenvolvimento. As previsões dos modelos-base no holdout são médias entre folds. Na V4, a calibração e o limiar são escolhidos no desenvolvimento antes de calcular as métricas no holdout. Para reproduzir, salve as saídas de cada notebook em pastas distintas.": "In the full V3 run, development uses four stratified folds. Holdout predictions for the base models are averaged across folds. V4 selects the calibrator and threshold on development data before computing holdout metrics. To reproduce the study, save each notebook’s outputs in a separate directory."})

TR.update({
    "Com o histórico de crédito, a ROC-AUC fora do fold passou de 0,7681 para 0,7862. Para entender o que essa diferença diz sobre o risco, é preciso começar pelo que o modelo tenta detectar.": "With credit history, out-of-fold ROC-AUC rose from 0.7681 to 0.7862. To understand what that difference says about risk, start with what the model is trying to detect.",
    "Sumário do artigo": "Article contents",
    "Perda esperada sob duas ações": "Expected loss under two actions",
    "Ver o cenário teórico de perda esperada": "Explore the theoretical expected-loss scenario",
})

TR.update({"Ver as métricas dos cinco modelos": "View metrics for all five models"})

TR.update({
    "Solicitações e históricos → atributos por solicitação → validação cruzada e holdout → calibração → decisão → estabilidade.": "Applications and histories → application-level features → cross-validation and holdout → calibration → decision → stability.",
    "Baseline e validação": "Baseline and validation",
    "LightGBM e métricas de discriminação por fold estratificado.": "LightGBM and discrimination metrics by stratified fold.",
    "Atributos relacionais": "Relational features",
    "Agregações do histórico de crédito e comparação fora do fold.": "Credit-history aggregates and out-of-fold comparison.",
    "Ensembles": "Ensembles",
    "Comparação de boosting, blending e stacking no mesmo holdout.": "Comparison of boosting, blending, and stacking on a common holdout.",
    "Explicabilidade e calibração": "Explainability and calibration",
    "SHAP do LightGBM, confiabilidade probabilística e limiares.": "LightGBM SHAP, probability reliability, and thresholds.",
    "Estabilidade e segmentos": "Stability and segments",
    "PSI, desempenho por faixa etária e incerteza por bootstrap.": "PSI, performance by age group, and bootstrap uncertainty.",
    "Cientista de dados, Engenheiro de IA, LLMs e agentes, Machine Learning, Deep Learning, Séries temporais, CAN bus e ISOBUS": "Data Scientist, AI Engineer, LLMs and agents, Machine Learning, Deep Learning, Time Series, CAN bus and ISOBUS",
})

TR.update({
    "V4.1 · Um experimento independente com LightGBM": "V4.1 · An independent LightGBM experiment",
    "A V4.1 usa a média das previsões de três modelos LightGBM ajustados em validação cruzada. A execução usou 125 atributos, semente 42 e 61.503 observações de holdout. O blend da V4 original permanece acima, com seu próprio protocolo e resultado.": "V4.1 averages predictions from three LightGBM models fitted in cross-validation. The run used 125 features, seed 42, and 61,503 holdout observations. The original V4 blend remains above with its own protocol and results.",
    "Resultados da calibração V4.1 indisponíveis.": "V4.1 calibration results unavailable.",
    "No holdout da V4.1, as probabilidades originais tiveram o menor Brier Score e o menor Log Loss. A calibração isotônica ficou próxima dessas métricas e a sigmoide aumentou o erro nas duas.": "On the V4.1 holdout, the original probabilities had the lowest Brier score and log loss. Isotonic calibration stayed close on both metrics, and sigmoid calibration increased both errors.",
    "Quais contribuições movem o score do LightGBM explicativo V4.1?": "Which contributions move the explanatory V4.1 LightGBM score?",
    "O SHAP explica um LightGBM separado, ajustado em todo o desenvolvimento, em uma amostra de 300 observações. Os valores descrevem contribuições do modelo, sem interpretação causal. O eixo segue a escala de saída do explainer; o pacote não documenta a unidade exata.": "SHAP explains a separate LightGBM fitted on the entire development set, using a sample of 300 observations. The values describe model contributions without a causal interpretation. The axis uses the explainer output scale; the export does not document the exact unit.",
    "Agregados SHAP da V4.1 indisponíveis.": "V4.1 SHAP aggregates unavailable.",
    "Fonte: v4_1_shap_individual.csv e v4_1_shap_feature_importance.csv. As contagens de valores ausentes são exibidas separadamente. A distribuição inclui suas contribuições quando calculadas pelo explainer.": "Source: v4_1_shap_individual.csv and v4_1_shap_feature_importance.csv. Missing feature values are counted separately. Their contributions remain in the distribution when calculated by the explainer.",
})

TR.update({
    "Estudo complementar V4.1 · LightGBM": "Supplementary study V4.1 · LightGBM",
    "Experimento independente do blend da V4. Média de três LightGBM em validação cruzada, 125 atributos, semente 42 e 61.503 observações de holdout.": "An experiment independent of the V4 blend. Mean of three cross-validated LightGBM models, 125 features, seed 42, and 61,503 holdout observations.",
    "Resultados da calibração V4.1 indisponíveis.": "V4.1 calibration results unavailable.",
    "Ver histogramas SHAP do LightGBM explicativo": "View SHAP histograms for the explanatory LightGBM",
    "O SHAP explica um LightGBM separado, ajustado em todo o desenvolvimento. Os histogramas agregam contribuições de 300 observações e incluem contribuições finitas para atributos ausentes. A unidade exata da saída do explainer segue sem confirmação.": "SHAP explains a separate LightGBM fitted on the entire development set. The histograms aggregate contributions from 300 observations and include finite contributions for missing features. The explainer’s exact output unit remains unconfirmed.",
    "Agregados SHAP da V4.1 indisponíveis.": "V4.1 SHAP aggregates unavailable.",
    "Protocolo e fontes da V4.1": "V4.1 protocol and sources",
})

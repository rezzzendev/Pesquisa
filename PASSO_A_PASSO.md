# Passo a passo

Siga na ordem. Marque `[x]` ao concluir cada item.

- **Parte 1 (hoje):** entender os resultados e montar o pôster no modelo da orientadora.
- **Parte 2 (depois do pôster):** iniciação científica, com a revisão sistemática e o artigo.

---

# PARTE 1: HOJE (pôster)

O modelo da orientadora (resumo do **IX CEPE/UEG**, Moraes et al.) é um **estudo bibliométrico** com duas figuras: a **Figura 1**, o protocolo de pesquisa (questões → técnicas → recuperação → seleção → execução), e a **Figura 2**, o **mapa de coocorrência do VOSviewer ao lado de uma tabela com os termos de cada cluster**. O texto descreve cada cluster. Por isso, hoje você **não precisa ler os 31 artigos**. Só 2 resumos, para escrever a introdução e a discussão.

## Passo 1: ler 2 resumos (≈ 30 min)

- [ ] **Armbrust et al. (2010). A view of cloud computing.** *Communications of the ACM*, 53(4), 50–58.
  [Abrir](https://doi.org/10.1145/1721654.1721672) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/1721654.1721672)
  **O que entender:** a referência mais citada da sua base. Procure como os autores explicam a **elasticidade** (pagar só pelo que usa, escalar para cima e para baixo) e por que isso evita pagar pela capacidade de pico o tempo todo. Isso vai para a **introdução**.

- [ ] **Yadav et al. (2026). A lightweight heuristic for cost-efficient IaaS auto-scaling of small-scale web applications.** *Scientific Reports*.
  [Abrir](https://doi.org/10.1038/s41598-026-59763-6) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1038/s41598-026-59763-6)
  **O que entender:** o artigo mais próximo do seu tema (aplicações web pequenas, de 2 a 8 VMs). Procure: qual problema as organizações pequenas têm com o autoscaling, com o que os autores comparam e quanto economizam (≈ 42% em relação ao limiar fixo). Isso serve de exemplo concreto na **discussão do Cluster 2**.

Anote, para cada um, 2 ou 3 frases com as suas palavras.

## Passo 2: abrir e entender os mapas no VOSviewer (≈ 1 h)

### 2.1 Abrir um mapa
1. No terminal, digite `vosviewer` (ou abra pelo menu de aplicativos).
2. No painel da esquerda, clique em **Open…**.
3. Em **VOSviewer map file**, escolha `resultados/mapas/palavras_chave_map.txt`.
4. Em **VOSviewer network file**, escolha `resultados/mapas/palavras_chave_network.txt`.
5. Clique em **OK**.

Use sempre os arquivos da pasta **`resultados/mapas/`** (já com as posições e os clusters calculados), não os de `resultados/vosviewer/`.

### 2.2 Como ler o mapa
- **Círculo:** uma palavra-chave. Quanto **maior**, mais documentos usam a palavra.
- **Cor:** o **cluster**, um grupo de palavras que aparecem juntas nos mesmos artigos. Cada cluster é uma **área de pesquisa**.
- **Linha:** as duas palavras aparecem juntas em artigos. Quanto mais **perto**, mais relacionadas.

### 2.3 Como operar
- **Zoom:** roda do mouse. **Mover:** arrastar com o botão esquerdo.
- **Passar o mouse sobre um círculo:** mostra o cluster, o número de ocorrências e a força dos links.
- **Clicar num círculo:** destaca só as ligações daquela palavra. Clique em **autoscaling** e veja com quais termos ele se liga.
- **Abas no topo:**
  - **Network Visualization:** a visão por clusters (cores = áreas).
  - **Overlay Visualization:** a cor indica o **ano médio** em que o termo aparece. Amarelo é recente e azul é antigo. Se as cores não mudarem, no painel da direita escolha a pontuação *Avg. pub. year* em **Colors/Scores**.
  - **Density Visualization:** um mapa de calor; as áreas mais quentes são as mais estudadas.
- **Painel da direita:** em **Labels**, ajuste o tamanho e quantos rótulos aparecem; em **Weights**, escolha *Occurrences*.
- **Salvar uma imagem:** botão **Screenshot** (ou menu Save/Screenshot). As imagens prontas já estão em `resultados/imagens/`.

### 2.4 O que abrir e o que entender em cada mapa

**a) Palavras-chave: `palavras_chave_map.txt` + `palavras_chave_network.txt`** → responde **Q1** (quais são as áreas de pesquisa).
- [ ] Identifique os **6 clusters** pela cor e dê um nome a cada um (ex.: "segurança e IoT", "gestão de recursos e autoscaling"…). Use a tabela abaixo.
- [ ] Clique em **autoscaling**, **costs** e **elasticity** e anote com o que se ligam.
- [ ] Note que o **Cluster 2 é o do seu tema**.

| Cluster | Nº de termos | Principais termos (ocorrências) |
|---|---|---|
| 1 | 90 | cloud computing (5198); internet of things (500); security (393); model (282); internet (269); big data (265); framework (247); privacy (167); service (156); challenges (143); architecture (133) |
| 2 | 58 | resource management (455); machine learning (281); **costs (246)**; **autoscaling (241)**; computational modeling (163); **elasticity (150)**; reinforcement learning (140); scalability (130); deep learning (121); prediction (119); kubernetes (97); containers (86); microservices (79); workload prediction (77) |
| 3 | 46 | optimization (665); algorithm (447); quality of service (437); scheduling (318); task scheduling (260); cost (236); load balancing (198); workflow scheduling (177); cost optimization (177); genetic algorithm (164); scientific workflows (133) |
| 4 | 45 | management (439); virtual machines (363); performance (348); virtualization (287); energy efficiency (275); service level agreement (216); data centers (193); energy consumption (165); placement (149); consolidation (123) |
| 5 | 35 | resource allocation (511); edge computing (349); allocation (279); fog computing (200); servers (191); task analysis (135); deep reinforcement learning (96); mobile cloud computing (80); mobile edge computing (71) |
| 6 | 26 | serverless computing (455); resource provisioning (427); simulation (159); mapreduce (118); spot instances (81); cost efficiency (80); fault tolerance (78); high performance computing (67); openstack (48) |

**b) Mesmo mapa, aba Overlay Visualization** → responde **Q2** (quais temas são recentes).
- [ ] Veja quais termos estão amarelos (recentes) e quais estão azuis (antigos). Ano médio de alguns termos:

| Mais recentes | Ano médio | Mais antigos | Ano médio |
|---|---|---|---|
| costs | 2024,1 | virtual machines | 2019,1 |
| serverless computing | 2023,4 | spot instances | 2019,3 |
| kubernetes | 2023,3 | elasticity | 2018,9 |
| | | pricing | 2018,9 |

**c) Países: `paises_map.txt` + `paises_network.txt`** → responde **Q3** (participação do Brasil).
- [ ] Encontre o **Brazil** e veja com quais países ele colabora (clique nele).
- Números: China (2.124 documentos), EUA (1.928), Índia (1.777)… **Brasil em 14º, com 284 documentos (2,8%)**. Só 4 têm autor de Goiás, e nenhum trata de custo para PMEs.

**d) Referências cocitadas: `cocitacao_refs_map.txt` + `cocitacao_refs_network.txt`** → a base teórica da área.
- [ ] Veja os maiores círculos: Armbrust (2010), Calheiros (2011, CloudSim), Buyya (2009). São os "clássicos" para citar na introdução.

**e) Fontes: `cocitacao_fontes_*`** → onde a área publica: IEEE Access, Future Generation Computer Systems, IEEE Transactions on Cloud Computing.

### 2.5 Análise de desempenho (números para Q3)
- [ ] Abra `resultados/tabelas/desempenho.txt`. São as métricas do bloco "Análise de Performance" da Figura 1 do modelo:
  - 10.132 publicações, 22.877 autores, 95,9% em coautoria (3,92 autores por artigo em média);
  - 192.407 citações (média de 18,99), 80,6% citadas ao menos uma vez, **h-index do conjunto: 159**;
  - autor com mais documentos: **Buyya, R (145)**; instituição com mais documentos: **Univ Melbourne (173)**;
  - detalhes em `autores.csv`, `instituicoes.csv`, `mais_citados.csv` e `producao_por_ano.csv` (mesma pasta).
- Cuidado: nomes curtos como "Wang, Y" podem juntar pessoas diferentes (homônimos). Cite isso como limitação se usar o ranking de autores.

### 2.6 Tabela de termos por cluster (para a Figura 2)
- [ ] Abra `resultados/tabelas/clusters_palavras_chave.csv`: os **20 termos mais frequentes de cada um dos 6 clusters**, uma coluna por cluster, igual à tabela ao lado do mapa no modelo.
- [ ] No pôster, coloque o mapa (`palavras_chave_rede.png`) e essa tabela **lado a lado**, como na Figura 2 do modelo.

## Passo 3: escrever o pôster no modelo da orientadora (≈ 2 a 3 h)

Siga as seções **na mesma ordem do modelo**. A interpretação dos clusters é a parte principal e deve ser escrita com as suas palavras.

- [ ] **Título:** ex.: *"Custo e elasticidade em computação em nuvem: estudo bibliométrico na Web of Science com foco em FinOps"* (ajuste como preferir).
- [ ] **Autores:** você (IC), a orientadora (PQ), a instituição e o e-mail, como no modelo.
- [ ] **Resumo** (4 a 5 frases): estudo exploratório; objetivo; base WoS; período; 10.132 documentos; principal achado (6 áreas de pesquisa e a lacuna brasileira).
- [ ] **Palavras-chave:** ex.: FinOps; Computação em nuvem; Autoscaling; Bibliometria; VOSviewer.
- [ ] **Introdução** (1 parágrafo curto):
  - o problema: PMEs pagam pela capacidade de pico na nuvem (use Armbrust, 2010);
  - o que é FinOps;
  - a bibliometria como método (Donthu et al., 2021);
  - as questões de pesquisa, adaptadas das 4 do modelo:
    - **Q1:** Quais são as principais áreas de pesquisa sobre custo e elasticidade em computação em nuvem? → mapa de coocorrência (clusters)
    - **Q2:** Quais são as abordagens metodológicas adotadas? → termos de método nos clusters (machine learning, reinforcement learning, genetic algorithm, simulation, prediction) e o overlay por ano
    - **Q3:** Quais são os autores, instituições, países e periódicos que constituem a área? → análise de desempenho (2.5), países e fontes; o Brasil em 14º
    - **Q4:** Quais são as redes entre esses constituintes e a estrutura intelectual da área? → redes de coautoria entre países e cocitação de referências e de fontes
  - Assim como o modelo, o pôster pode **responder Q1 em detalhe** e as outras de forma breve.
- [ ] **Material e Métodos:** o protocolo em 4 passos (Donthu et al., 2021; Moraes; Kafure, 2020).
  1. **Objetivos e escopo:** custo e elasticidade em nuvem; o volume (10.132 documentos) justifica a análise bibliométrica.
  2. **Técnicas:** coocorrência de palavras-chave, coautoria entre países e cocitação de referências.
  3. **Coleta e limpeza:**
     - Web of Science Core Collection, campo TS (título, resumo e palavras-chave), coleta em 22/11/2026, período 2002–2027;
     - string de busca (está na seção 1 do `README.md`); a primeira versão retornou 28.180 registros e foi refinada;
     - exportação em 21 lotes, junção num único arquivo com um programa em C e remoção de duplicatas pelo identificador UT (0 duplicatas);
     - limpeza: sinônimos de palavras-chave unificados (ex.: *auto-scaling* = *autoscaling*), países do Reino Unido unificados, referências anônimas descartadas.
  4. **Análise:** VOSviewer 1.6.21; normalização *association strength*; agrupamento (clustering) VOS; palavras com ≥ 20 ocorrências (300 termos).
  - **Figura 1: refazer o protocolo do modelo com os seus dados**, nos mesmos blocos:
    | Bloco do modelo | O que colocar |
    |---|---|
    | Questões de pesquisa | Q1 a Q4 acima |
    | Técnicas, métricas e ferramentas | **Desempenho:** total de publicações, publicações por ano, citações, média de citações, h-index. **Mapeamento:** cocitação (referências e fontes), co-word (palavras-chave), coautoria (países). **Rede:** agrupamento VOS. **Ferramenta:** VOSviewer |
    | Recuperação de documentos | a string de busca e a base: Web of Science (campo TS) |
    | Seleção de estudos | deleção de duplicados (0, pelo UT) e os critérios de inclusão e exclusão (abaixo) |
    | Execução da análise | QA1–QA7, aplicadas na leitura dos artigos selecionados (etapa seguinte da pesquisa) |
  - **Critérios de inclusão e exclusão, adaptados do modelo:**
    - **CI1:** documentos com resumo e palavras-chave em inglês ou português, relacionados a custo e elasticidade em computação em nuvem (definidos pela string).
    - **CE1:** estudos que não abordam as questões de pesquisa.
    - **CE2:** tipos não elegíveis (editoriais, cartas, retratações).
    - **CE3:** versões duplicadas do mesmo trabalho (manter a mais recente).
  - **Atenção, para descrever com exatidão:** os **mapas do VOSviewer usaram os 10.132 registros** (só a remoção de duplicados pelo UT). Os critérios CE1–CE3 foram aplicados na **triagem para a revisão sistemática** (10.132 → 123 → 31; ver `resultados/prisma/prisma_contagens.txt`). Escreva assim no método.
- [ ] **Resultados e Discussão:**
  - **Figura 2:** o mapa `resultados/imagens/palavras_chave_rede.png` **ao lado** da tabela de termos por cluster (2.6). Legenda no formato do modelo: *"Figura 2 – Mapa de coocorrência das 300 palavras-chave mais frequentes (≥ 20 ocorrências) e principais termos de cada cluster. Fonte: elaborado pelo autor no VOSviewer. String de busca: TS=(…)"*.
  - **Q1:** 1 ou 2 frases por cluster ("O Cluster 1 trata de…"), destacando o Cluster 2 (autoscaling, custos, elasticidade) com o exemplo do artigo de Yadav et al. (2026).
  - **Q2 a Q4, de forma breve** (1 ou 2 frases cada):
    - Q2: abordagens predominantes (aprendizado de máquina e por reforço, algoritmos genéticos, simulação) e os temas recentes do overlay (custos, serverless, Kubernetes);
    - Q3: Buyya e a Univ. of Melbourne lideram; China, EUA e Índia; o Brasil em 14º (2,8%), com pouca produção goiana;
    - Q4: os clássicos da cocitação (Armbrust, 2010; Calheiros, 2011) e os principais periódicos.
- [ ] **Considerações finais** (3 a 4 frases): responda Q1 a Q3 e cite os trabalhos futuros (revisão sistemática dos 31 artigos selecionados e estimativa de custo para PMEs).
- [ ] **Agradecimentos** (se houver).
- [ ] **Referências:**
  - ARMBRUST, M. et al. A view of cloud computing. *Communications of the ACM*, v. 53, n. 4, p. 50–58, 2010.
  - DONTHU, N. et al. How to conduct a bibliometric analysis: An overview and guidelines. *Journal of Business Research*, v. 133, p. 285–296, 2021.
  - MORAES, L. L.; KAFURE, I. Bibliometria e ciência de dados: um exemplo de busca e análise de dados da Web of Science (WoS). *RDBCI*, v. 18, e020016, 2020.
  - VAN ECK, N. J.; WALTMAN, L. Software survey: VOSviewer, a computer program for bibliometric mapping. *Scientometrics*, v. 84, p. 523–538, 2010.
  - YADAV, D. et al. A lightweight heuristic for cost-efficient IaaS auto-scaling of small-scale web applications. *Scientific Reports*, 2026.

## Passo 4: revisar e preparar a fala (≈ 1 h)
- [ ] Encaixar o texto no modelo de pôster que a orientadora enviar.
- [ ] Pouco texto e números em destaque (10.132 documentos; 6 clusters; Brasil em 14º).
- [ ] Usar as imagens de `resultados/imagens/`. Se ficarem pixeladas, gere maiores no VOSviewer (Screenshot com escala maior).
- [ ] Revisar com a orientadora e exportar em PDF.
- [ ] **Fala de 1 a 2 minutos:** problema → protocolo em 4 passos → 6 áreas de pesquisa → o Cluster 2 é o do tema → o Brasil aparece pouco → próxima etapa.
- [ ] Respostas prontas para:
  - Por que só a Web of Science?
  - Como os dados foram limpos?
  - O que significa cada cluster?
  - Onde a IA foi usada? (Ver a seção "Divisão do trabalho e uso de IA" no README.)

## Passo 5: salvar no GitHub
```bash
git add -A
git commit -m "Pôster: <o que foi feito>"
git push
```

---

# PARTE 2: DEPOIS DO PÔSTER (iniciação científica)

## Passo 6: conferir o que foi feito por script
- [ ] **Coleta:** rodar `gcc -O2 -Wall -o merge_wos merge_wos.c && ./merge_wos wos_export wos_completo.txt` e conferir "Total lidos: 10132 | gravados: 10132".
- [ ] **Triagem:**
  1. Abrir `analise/triagem_resumos.csv` no LibreOffice e ler o título e a justificativa de cada uma das 123 linhas.
  2. Preencher "Conferido pelo autor" com S; se discordar, trocar a Decisao/Codigo e anotar o motivo.
  3. Rodar `python3 analise/triagem_prisma.py wos_completo.txt resultados`.
- Critérios:
  - **R1:** a economia não é custo de nuvem de quem contrata.
  - **R2:** compara só com outros algoritmos acadêmicos.
  - **R3:** a carga está fora do cenário web/negócio.
  - **R4:** o autoscaling é periférico no artigo.

## Passo 7: ler os 31 artigos (revisão sistemática)

Para cada artigo, leia o resumo, a seção de avaliação/experimentos e a conclusão (15 a 20 min). Anote em `resultados/prisma/leitura_final.csv` (mesma numeração):
- **Incluir (S/N)**
- **Linha de base:** com o que o artigo compara (fixo, autoscaler padrão ou outro algoritmo)
- **Economia medida (%)**
- **Impacto no SLA/latência**
- **Avaliação:** nuvem real ou simulação
- **QA1 a QA7 (S/N)**, as questões de qualidade da Figura 1 do modelo, já como colunas na planilha:
  - QA1: os objetivos estão claros?
  - QA2: o contexto está descrito?
  - QA3: os métodos estão descritos?
  - QA4: houve experimento controlado ou estudo de caso?
  - QA5: os resultados estão claros?
  - QA6: os resultados representam o contexto (nuvem/PME)?
  - QA7: o estudo tem valor para esta pesquisa?
- se excluir, o motivo

Se o link não abrir, use o link da CAPES (logado no Portal de Periódicos) ou procure o título no Google Scholar.

### Prioridade 1 (ler primeiro)

1. [ ] **A lightweight heuristic for cost-efficient IaaS auto-scaling of small-scale web applications** (2026)  
   [Abrir](https://doi.org/10.1038/s41598-026-59763-6) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1038/s41598-026-59763-6)  
   O que buscar: Essencial: auto-scaling para aplicações web de pequena escala (2 a 8 VMs, organizações pequenas); −41,9% vs limiar fixo, com SLA de P99

2. [ ] **A Cost-Efficient Container Orchestration Strategy in Kubernetes-Based Cloud Computing Infrastructures with Heterogeneous Resources** (2020)  
   [Abrir](https://doi.org/10.1145/3378447) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/3378447)  
   O que buscar: Kubernetes com recursos heterogêneos; −23% a −32% vs Kubernetes padrão; 98 citações

3. [ ] **Trace-Driven Scaling of Microservice Applications** (2023)  
   [Abrir](https://doi.org/10.1109/ACCESS.2023.3260069) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/ACCESS.2023.3260069)  
   O que buscar: Baseline é o HPA do Kubernetes (padrão de mercado); −34% de custo e −92% de violações

4. [ ] **Predictive Autoscaling with a Safety Net for Microservices** (2026)  
   [Abrir](https://doi.org/10.1007/978-3-032-23304-2_22) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1007/978-3-032-23304-2_22)  
   O que buscar: Mostra o trade-off custo × SLA: economia de 12% piora o SLA; com SLA garantido, custa 6% a mais (trace da Alibaba)

5. [ ] **Automated Demand-driven Resource Scaling in Relational Database-as-a-Service** (2016)  
   [Abrir](https://doi.org/10.1145/2882903.2903733) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/2882903.2903733)  
   O que buscar: Autoscaling de banco relacional como serviço (o BD da PME); 1,5x a 3x mais barato com latência comparável

6. [ ] **FOX: Cost-Awareness for Autonomic Resource Management in Public Clouds** (2018)  
   [Abrir](https://doi.org/10.1145/3184407.3184415) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/3184407.3184415)  
   O que buscar: Efeito do modelo de cobrança (por hora/segundo) no custo real do autoscaling; −34% na EC2

7. [ ] **SERVERLESS DATABASES: FUTURE TRENDS IN CLOUD DATABASE MANAGEMENT AND COST OPTIMIZATION** (2025)  
   [Abrir](https://doi.org/10.70102/afts.2025.1833.307) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.70102/afts.2025.1833.307)  
   O que buscar: BD serverless (Aurora Serverless) vs RDS PostgreSQL fixo; até −45% em carga com picos, com custo de cold start

8. [ ] **BurScale: Using Burstable Instances for Cost-Effective Autoscaling in the Public Cloud** (2019)  
   [Abrir](https://doi.org/10.1145/3357223.3362706) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/3357223.3362706)  
   O que buscar: Instâncias burstable (t2/t3) + autoscaling; −50% com o mesmo desempenho; opção típica de PME

9. [ ] **Autoflex: Service Agnostic Auto-scaling Framework for IaaS Deployment Models** (2013)  
   [Abrir](https://doi.org/10.1109/CCGrid.2013.74) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/CCGrid.2013.74)  
   O que buscar: Autoflex: −37% vs prática reativa, com violação de SLO de 0,008% (34 citações)

10. [ ] **Techniques for Optimizing Cloud Footprint** (2013)  
   [Abrir](https://doi.org/10.1109/IC2E.2013.14) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/IC2E.2013.14)  
   O que buscar: Caso real em produção (Netflix); até −50% no custo operacional

### Prioridade 2

11. [ ] **RHAS: robust hybrid auto-scaling for web applications in cloud computing** (2021)  
   [Abrir](https://doi.org/10.1007/s10586-020-03148-5) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1007/s10586-020-03148-5)  
   O que buscar: Autoscaling híbrido (reativo + preditivo) para aplicações web; −14% de custo com melhora de SLA

12. [ ] **Gwydion: Efficient auto-scaling for complex containerized applications in Kubernetes through Reinforcement Learning** (2025)  
   [Abrir](https://doi.org/10.1016/j.jnca.2024.104067) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1016/j.jnca.2024.104067)  
   O que buscar: Autoscaling no Kubernetes com microsserviços reais (Online Boutique); compara com o mecanismo padrão

13. [ ] **Erlang: Application-Aware Autoscaling for Cloud Microservices** (2024)  
   [Abrir](https://doi.org/10.1145/3627703.3650084) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/3627703.3650084)  
   O que buscar: Compara com autoscaling por limiar de CPU/memória (prática de mercado); −19,3% atendendo a latência-alvo

14. [ ] **AutoScaleAI: An AI-Powered Framework for Cloud Resource Optimization Using Telemetry Analytics** (2026)  
   [Abrir](https://doi.org/10.1109/ACCESS.2026.3677437) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/ACCESS.2026.3677437)  
   O que buscar: Compara com políticas por limiar (prática comum); −38% de custo

15. [ ] **A reliable and cost-efficient auto-scaling system for web applications using heterogeneous spot instances** (2016)  
   [Abrir](https://doi.org/10.1016/j.jnca.2016.03.001) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1016/j.jnca.2016.03.001)  
   O que buscar: Autoscaling de aplicações web com instâncias spot; disponibilidade e custo (64 citações)

16. [ ] **An adaptive auto-scaling framework for cloud resource provisioning** (2023)  
   [Abrir](https://doi.org/10.1016/j.future.2023.05.017) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1016/j.future.2023.05.017)  
   O que buscar: Auto-scaling adaptativo vs regras de limiar; −48% no custo de MySQL

17. [ ] **A Pluggable Autoscaling Service for Open Cloud PaaS Systems** (2012)  
   [Abrir](https://doi.org/10.1109/UCC.2012.12) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/UCC.2012.12)  
   O que buscar: Autoscaler para PaaS e aplicações web; spot reduz custo em 91%

18. [ ] **A benefit-aware on-demand provisioning approach for multi-tier applications in cloud computing** (2013)  
   [Abrir](https://doi.org/10.1007/s11704-013-2201-8) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1007/s11704-013-2201-8)  
   O que buscar: Aplicações multicamadas (web + BD); −30% vs abordagem sem custo, com menos violações de SLA

19. [ ] **Joint Autoscaling of Containers and Virtual Machines for Cost Optimization in Container Clusters** (2024)  
   [Abrir](https://doi.org/10.1007/s10723-023-09732-4) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1007/s10723-023-09732-4)  
   O que buscar: Autoscaling conjunto de containers e VMs, com aplicação real; ~20% mais barato

20. [ ] **Cost-Optimized Predictive Autoscaling of Cloud Resources Using Game-Theoretic Queuing Theory** (2025)  
   [Abrir](https://doi.org/10.1109/SOUTHEASTCON56624.2025.10971700) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/SOUTHEASTCON56624.2025.10971700)  
   O que buscar: Preditivo vs reativo tradicional; −30% mantendo resposta abaixo de 100 ms

21. [ ] **AROF: adaptive resource optimization framework for Kubernetes cluster using workload forecasting** (2025)  
   [Abrir](https://doi.org/10.1080/17445760.2025.2605532) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1080/17445760.2025.2605532)  
   O que buscar: Baseline são os autoscalers padrão do Kubernetes; −81% de violações de SLA e +22,4% de eficiência de custo

22. [ ] **Spock: Exploiting Serverless Functions for SLO and Cost Aware Resource Procurement in Public Cloud** (2019)  
   [Abrir](https://doi.org/10.1109/CLOUD.2019.00043) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/CLOUD.2019.00043)  
   O que buscar: Serviços web com VMs + funções serverless vs só VMs; −33% (54 citações)

23. [ ] **Cost-Availability Aware Scaling: Towards Optimal Scaling of Cloud Services** (2023)  
   [Abrir](https://doi.org/10.1007/s10723-023-09718-2) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1007/s10723-023-09718-2)  
   O que buscar: Custo × disponibilidade no escalonamento ('manter o nível de serviço'); −6% a −18%

24. [ ] **DeltaScaling : How resources scalability/termination can be taken place Economically?** (2015)  
   [Abrir](https://scholar.google.com/scholar?q=DeltaScaling%20%3A%20How%20resources%20scalability/termination%20can%20be%20taken%20place%20Economically%3F) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://scholar.google.com/scholar?q=DeltaScaling%20%3A%20How%20resources%20scalability/termination%20can%20be%20taken%20place%20Economically%3F)  
   O que buscar: Escalonamento e término de VMs considerando a cobrança; −30% com cerca de 1% de violações

25. [ ] **FitScale: Scalability of Legacy Applications Through Migration to Cloud** (2016)  
   [Abrir](https://doi.org/10.1007/978-3-319-46295-0_8) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1007/978-3-319-46295-0_8)  
   O que buscar: Migração de sistemas legados para nuvem com escalonamento vertical; ~5x menor custo; cenário de empresas

26. [ ] **Cost-Efficient VM Configuration Algorithm in the Cloud using Mix Scaling Strategy** (2017)  
   [Abrir](https://scholar.google.com/scholar?q=Cost-Efficient%20VM%20Configuration%20Algorithm%20in%20the%20Cloud%20using%20Mix%20Scaling%20Strategy) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://scholar.google.com/scholar?q=Cost-Efficient%20VM%20Configuration%20Algorithm%20in%20the%20Cloud%20using%20Mix%20Scaling%20Strategy)  
   O que buscar: Escalonamento misto (vertical + horizontal) para serviços de empresas; −31%

27. [ ] **Auto-scaling web applications in clouds: A cost-aware approach** (2017)  
   [Abrir](https://doi.org/10.1016/j.jnca.2017.07.012) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1016/j.jnca.2017.07.012)  
   O que buscar: Auto-scaling de aplicações web com consciência de custo; −7%, controlando oscilação (70 citações)

28. [ ] **RightCapacity: SLA-driven Cross-Layer Cloud Elasticity Management** (2013)  
   [Abrir](https://scholar.google.com/scholar?q=RightCapacity%3A%20SLA-driven%20Cross-Layer%20Cloud%20Elasticity%20Management) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://scholar.google.com/scholar?q=RightCapacity%3A%20SLA-driven%20Cross-Layer%20Cloud%20Elasticity%20Management)  
   O que buscar: SLA-driven para provedor SaaS; −30% com cerca de 1% de violações

29. [ ] **AutoBurst: Autoscaling Burstable Instances for Cost-effective Latency SLOs** (2024)  
   [Abrir](https://doi.org/10.1145/3698038.3698530) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1145/3698038.3698530)  
   O que buscar: AutoBurst: autoscaling com burstable e SLO de latência; −25%

30. [ ] **Machine Learning-Driven Resource Provisioning in Modern Cloud Environments: A Taxonomic Survey** (2026)  
   [Abrir](https://scholar.google.com/scholar?q=Machine%20Learning-Driven%20Resource%20Provisioning%20in%20Modern%20Cloud%20Environments%3A%20A%20Taxonomic%20Survey) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://scholar.google.com/scholar?q=Machine%20Learning-Driven%20Resource%20Provisioning%20in%20Modern%20Cloud%20Environments%3A%20A%20Taxonomic%20Survey)  
   O que buscar: Revisão relacionada (provisionamento com ML, 35 estudos): usar em 'trabalhos relacionados'

31. [ ] **Instance Type Selection in Proactive Horizontal Auto-Scaling** (2016)  
   [Abrir](https://doi.org/10.1109/CloudCom.2016.28) · [CAPES](https://ez163.periodicos.capes.gov.br/login?url=https://doi.org/10.1109/CloudCom.2016.28)  
   O que buscar: Escolha do tipo de instância no autoscaling preditivo; até −50%


## Passo 8: estender o cálculo para Azure e Google Cloud
1. Ler o início de `analise/calculo_custos.py` (os parâmetros) e rodar `python3 analise/calculo_custos.py dados/precos_aws_sa-east-1.csv resultados`.
2. Escolher as máquinas equivalentes na região São Paulo:
   - Azure `brazilsouth`: VM da série B (ex.: B2s), PostgreSQL Flexible Server.
   - Google `southamerica-east1`: e2-medium, Cloud SQL.
3. Levantar os preços:
   - **Azure:** a API pública, ex.: `https://prices.azure.com/api/retail/prices?$filter=armRegionName eq 'brazilsouth' and armSkuName eq 'Standard_B2s'`.
   - **Google:** as páginas oficiais de preço; anote a URL e a data. O desconto *sustained use* não vale para a série E2.
4. Criar `dados/precos_azure_brazilsouth.csv` e `dados/precos_gcp_southamerica-east1.csv` no formato do arquivo da AWS.
5. Adaptar o script para aceitar o provedor e gerar a tabela de 5 cenários × 3 provedores.
6. Interpretar: *a economia muda entre os provedores? Por quê?*

## Passo 9: síntese e artigo
- [ ] Tabela de síntese dos artigos incluídos e a faixa de economia (mínimo, mediana e máximo), só dos que comparam com o fixo ou com o autoscaler padrão.
- [ ] Comparar com o cálculo da PME típica.
- [ ] Escrever o artigo (introdução, método, resultados, discussão, conclusão), revisar com a orientadora e submeter.

---

## Comandos úteis
```bash
vosviewer                                                            # abrir o VOSviewer
python3 analise/triagem_prisma.py wos_completo.txt resultados        # refazer a triagem
python3 analise/calculo_custos.py dados/precos_aws_sa-east-1.csv resultados   # refazer o cálculo
python3 analise/metricas_desempenho.py wos_completo.txt resultados   # métricas de desempenho e tabela dos clusters
```

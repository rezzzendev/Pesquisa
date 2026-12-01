# Pôster: texto

## Título

Custo e elasticidade em computação em nuvem sob a ótica do FinOps: estudo bibliométrico e perspectivas para PMEs

## Autores

Matheus Rodrigues de Rezende (IC)¹*, Lena Lucia de Moraes (PQ)¹

¹ Universidade Estadual de Goiás (UEG)

\* matheus.rezende@aluno.ueg.br

## Resumo

Este estudo bibliométrico mapeia a produção científica sobre custo e elasticidade em computação em nuvem, sob a ótica do FinOps. Foram recuperados 10.132 documentos da Web of Science, analisados no VOSviewer por meio de coocorrência de palavras-chave, coautoria entre países e cocitação de referências. Identificaram-se seis áreas de pesquisa, entre elas a de autoscaling e redução de custos, tema recente e em crescimento. O Brasil responde por apenas 2,8% dos documentos, e nenhum deles trata do custo de nuvem para pequenas e médias empresas, o que indica uma lacuna de pesquisa.

**Palavras-chave:** FinOps; Computação em nuvem; Elasticidade; Autoscaling; Bibliometria.

## Introdução

A computação em nuvem permite contratar recursos sob demanda e pagar apenas pelo uso, o que dá a pequenas e médias empresas (PMEs) acesso aos mesmos recursos das grandes, sem investimento inicial em hardware (ARMBRUST et al., 2010). Porém, quando os recursos são contratados de forma fixa, a empresa enfrenta o superprovisionamento, pagando por máquinas ociosas, ou o subprovisionamento, em que o serviço satura e os usuários deixam o site. A elasticidade, por meio do autoscaling, ajusta os recursos à demanda e é uma das práticas do FinOps, a gestão colaborativa dos custos de nuvem entre tecnologia, finanças e negócio. Para as PMEs, com orçamento menor e sem equipes dedicadas, esse ajuste é ao mesmo tempo mais necessário e mais difícil (YADAV et al., 2026). Diante do grande volume de publicações sobre o tema, este estudo utiliza a análise bibliométrica (DONTHU et al., 2021) para responder: Q1) quais são as principais áreas de pesquisa sobre custo e elasticidade em nuvem; Q2) quais abordagens metodológicas são adotadas; Q3) quais autores, instituições, países e periódicos constituem a área; e Q4) quais são as redes e a estrutura intelectual da área.

## Material e Métodos

Este estudo mapeia a produção científica sobre custo e elasticidade em computação em nuvem, como primeira etapa de uma pesquisa sobre como reduzir os custos de IaaS mantendo a qualidade do serviço. Seguiu-se o protocolo bibliométrico em quatro passos de Donthu et al. (2021) e Moraes e Kafure (2020), adequado porque o volume de documentos torna inviável a leitura individual, enquanto os mapas permitem identificar como os temas se relacionam.

Os dados foram coletados na Web of Science Core Collection, base que reúne publicações revisadas por pares e exporta dados estruturados, em 22/11/2026, buscando-se a string no título, resumo e palavras-chave (campo TS). Obtiveram-se 10.132 documentos, exportados em 21 lotes e unidos em um único arquivo, sem duplicatas; sinônimos de palavras-chave foram unificados (ex.: *auto-scaling* e *autoscaling*).

No VOSviewer 1.6.21 foram gerados três mapas:

- a coocorrência de palavras-chave, que mostra quais temas aparecem juntos nos artigos, com as palavras de pelo menos 20 ocorrências (300 termos), para manter o mapa legível e representativo;
- a coautoria entre países, que mostra quais países escrevem trabalhos juntos;
- a cocitação de referências, que mostra quais obras são citadas juntas e formam a base teórica da área.

As métricas de desempenho (publicações, citações e h-index) complementam a análise (Figura 1).

### Figura 1: conteúdo dos 5 blocos (montar como diagrama no modelo)

1. **Questões de pesquisa**
   - Q1: Quais são as principais áreas de pesquisa sobre custo e elasticidade em computação em nuvem?
   - Q2: Quais abordagens metodológicas são adotadas?
   - Q3: Quais autores, instituições, países e periódicos constituem a área?
   - Q4: Quais são as redes entre esses constituintes e a estrutura intelectual da área?
2. **Técnicas, métricas e ferramentas**
   - Análise de desempenho: total de publicações, citações, média de citações, h-index
   - Mapeamento da ciência: coocorrência de palavras-chave, coautoria entre países, cocitação de referências
   - Análise de rede: agrupamento (clustering) VOS
   - Ferramenta: VOSviewer 1.6.21
3. **Recuperação de documentos**
   - Base: Web of Science Core Collection, campo TS (título, resumo e palavras-chave), coleta em 22/11/2026
   - String: termos de nuvem/elasticidade AND termos de custo (completa na legenda da Figura 2)
4. **Seleção de estudos**
   - Documentos retornados pela string → remoção de duplicados (0) → 10.132 documentos analisados
5. **Execução da análise**
   - Mapas e métricas no VOSviewer: 300 palavras-chave (≥ 20 ocorrências), 6 clusters

## Resultados e Discussão

### Figura 2: legenda (mapa + tabela de termos lado a lado)

Figura 2 – Mapa de coocorrência das 300 palavras-chave mais frequentes (≥ 20 ocorrências) e principais termos de cada cluster. Fonte: elaborado pelo autor no VOSviewer (2026). String de busca: TS=(("cloud computing" OR "cloud service*" OR "public cloud" OR "cloud infrastructure*" OR "cloud resource*" OR "cloud provider*" OR "cloud application*" OR serverless OR "function as a service" OR "spot instance*" OR autoscal* OR "auto-scal*" OR "auto scal*" OR "elastic cloud" OR "cloud elasticity") AND ("cost optimi*" OR "cost reduction" OR "cost saving*" OR "cost-effective*" OR "cost effective*" OR "cost-aware" OR "cost aware" OR "cost-efficien*" OR "cost efficien*" OR "monetary cost*" OR "operational cost*" OR "cost model*" OR "cost minimi*" OR "pricing model*" OR "pay-as-you-go" OR "pay-per-use" OR FinOps OR "over-provision*" OR overprovision* OR "right-siz*" OR rightsiz* OR "resource provisioning")).

### Q1: áreas de pesquisa

- Cluster 1 (Computação em nuvem, segurança e privacidade): O Cluster 1, o maior do mapa (90 termos), reúne estudos sobre a segurança e a privacidade de dados pessoais e sensíveis gerados em grande volume por dispositivos de Internet das Coisas (IoT), que podem estar armazenados de maneira não segura na nuvem.
- Cluster 2 (Autoscaling, elasticidade e custo): O Cluster 2 reúne estudos sobre o ajuste automático de recursos conforme a demanda, frequentemente com aprendizado de máquina para prever a carga. Yadav et al. (2026), por exemplo, obtiveram, em simulação, redução de 41,9% no custo de pequenas aplicações web em relação a uma política de autoscaling por limiar fixo.
- Cluster 3 (Otimização e escalonamento): O Cluster 3 reúne estudos sobre algoritmos que automatizam a priorização das tarefas e a escolha da máquina virtual que vai executá-las, evitando sobrecarga e deterioração do serviço, de modo a otimizar o custo e garantir a qualidade de serviço.
- Cluster 4 (Virtualização e eficiência energética): O Cluster 4 reúne estudos, do ponto de vista do provedor, sobre a consolidação de máquinas virtuais em menos servidores físicos para reduzir o consumo de energia e os custos dos data centers, mantendo o SLA, a disponibilidade e a qualidade do serviço.
- Cluster 5 (Computação edge e fog): O Cluster 5 reúne estudos sobre o processamento de dados perto do usuário, em servidores na borda da rede, para reduzir a latência, e sobre como decidir onde cada tarefa será processada (no dispositivo, na borda ou na nuvem).
- Cluster 6 (Provisionamento de recursos e serverless): O Cluster 6 reúne estudos sobre formas de contratar recursos que reduzem o custo, como a computação serverless, em que se paga por execução, e as instâncias spot, com desconto em troca do risco de interrupção, o que exige mecanismos de tolerância a falhas.

### Q2: abordagens metodológicas e temas recentes

As abordagens mais frequentes são o aprendizado de máquina (281 ocorrências), os algoritmos genéticos (164), a simulação (159), o aprendizado por reforço (140) e o aprendizado profundo (121), muitas vezes aplicados à previsão da carga de trabalho. A visualização por ano médio de publicação (overlay) mostra que os temas mais recentes são custos (2024), computação serverless (2023) e Kubernetes (2023), enquanto máquinas virtuais (2019) e elasticidade (2018) aparecem em estudos mais antigos. Isso indica que a atenção da área está se deslocando para o custo e para modelos mais novos de contratação de recursos.

### Q3: autores, instituições, países e periódicos

Os 10.132 documentos somam 192.407 citações (h-index 159). Buyya, R. é o autor com mais documentos (145) e a University of Melbourne, a instituição mais produtiva (173). China (2.124 documentos), Estados Unidos (1.928) e Índia (1.777) lideram a produção. O Brasil ocupa a 14ª posição, com 284 documentos (2,8%), colaborando principalmente com China, Índia, Austrália, Estados Unidos, Espanha, Coreia do Sul, Canadá e França. Apenas 4 documentos têm autores de Goiás, e nenhum trata de custo de nuvem para pequenas e médias empresas.

### Q4: redes e estrutura intelectual

Na rede de cocitação, as referências centrais são Armbrust et al. (2010), sobre os fundamentos econômicos da nuvem, Calheiros et al. (2011), o simulador CloudSim, e Buyya et al. (2009), que formam a base teórica da área. Os periódicos mais cocitados são IEEE Access, Future Generation Computer Systems e IEEE Transactions on Cloud Computing.

## Considerações finais

A pesquisa sobre custo e elasticidade em nuvem se organiza em seis áreas, entre as quais o autoscaling voltado à redução de custos (Cluster 2) aparece como tema recente e em crescimento, com potencial de pesquisa. A área é liderada por China, Estados Unidos e Índia, enquanto o Brasil participa com apenas 2,8% dos documentos e há poucos estudos em Goiás, nenhum deles tratando do custo de nuvem para pequenas e médias empresas. Como próxima etapa, será feita uma revisão sistemática dos estudos sobre autoscaling e uma estimativa de quanto uma PME pode economizar ao substituir a capacidade fixa pelo autoscaling, sobretudo quando não há uma equipe dedicada à gestão da nuvem.

## Referências

ARMBRUST, M. et al. A view of cloud computing. *Communications of the ACM*, v. 53, n. 4, p. 50–58, 2010.

DONTHU, N. et al. How to conduct a bibliometric analysis: An overview and guidelines. *Journal of Business Research*, v. 133, p. 285–296, 2021.

MORAES, L. L.; KAFURE, I. Bibliometria e ciência de dados: um exemplo de busca e análise de dados da Web of Science (WoS). *RDBCI*, v. 18, e020016, 2020.

VAN ECK, N. J.; WALTMAN, L. Software survey: VOSviewer, a computer program for bibliometric mapping. *Scientometrics*, v. 84, p. 523–538, 2010.

YADAV, D. et al. A lightweight heuristic for cost-efficient IaaS auto-scaling of small-scale web applications. *Scientific Reports*, 2026.

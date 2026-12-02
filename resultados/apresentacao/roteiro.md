# Roteiro da apresentação

Tempo total: cerca de 12 a 15 minutos (aproximadamente 1 minuto por slide).
Os trechos em **negrito** são as frases-chave. Se não der para decorar tudo, decore pelo menos essas; o resto pode ser dito com as suas palavras.

---

## Slide 1: Capa (30 s)

> Boa tarde. Meu nome é Matheus Rodrigues de Rezende, sou aluno de iniciação científica da UEG, orientado pela professora Lena Lúcia de Moraes.
> Vou apresentar **um estudo bibliométrico sobre custo e elasticidade em computação em nuvem, sob a ótica do FinOps, com foco nas pequenas e médias empresas.**
> Esta é a primeira etapa de uma pesquisa maior sobre autoscaling como forma de reduzir custos de nuvem.

## Slide 2: O problema (1 min 30 s)

> Para entender o problema, imagine uma PME que, no pico de vendas, precisa de 10 servidores, mas no resto do ano usa só 2.
> Se ela contratar 10 servidores fixos, **paga por máquinas paradas a maior parte do tempo**. Isso é o superprovisionamento.
> Se contratar só 2, **o serviço satura no pico, fica lento e o cliente desiste do site**. Isso é o subprovisionamento.
> A saída é a elasticidade: com o autoscaling, **os recursos acompanham a demanda e a empresa paga apenas pelo que usa** (Armbrust et al., 2010).
> Assim, a PME tem acesso aos mesmos recursos que uma grande empresa, sem precisar investir em hardware.

## Slide 3: FinOps e as PMEs (1 min)

> Isso se relaciona com o FinOps, que é **a gestão dos custos de nuvem feita em conjunto por tecnologia, finanças e negócio**.
> Para a PME, esse ajuste é **ao mesmo tempo mais necessário e mais difícil**:
> - mais necessário porque o orçamento é menor, então qualquer desperdício pesa no caixa;
> - mais difícil porque normalmente não há uma equipe dedicada à nuvem, e as ferramentas de autoscaling das grandes empresas exigem semanas de histórico e dezenas de parâmetros (Yadav et al., 2026).

## Slide 4: Questões de pesquisa (45 s)

> O estudo responde a quatro perguntas:
> - Q1: quais são as principais áreas de pesquisa sobre custo e elasticidade em nuvem;
> - Q2: quais abordagens são usadas;
> - Q3: quem produz essa pesquisa, ou seja, autores, instituições, países e periódicos;
> - Q4: como esses trabalhos se conectam, isto é, a estrutura intelectual da área.
>
> **O foco principal é a Q1.**

## Slide 5: Método (1 min)

> Seguimos o protocolo bibliométrico em quatro passos de Donthu et al. (2021) e Moraes e Kafure (2020).
> Escolhemos a bibliometria porque **são mais de dez mil documentos: ler um por um seria inviável**. Os mapas mostram como os temas se relacionam, e assim conseguimos focar nos que conversam com a nossa pesquisa.
> Usamos três técnicas:
> - **coocorrência de palavras-chave**, que mostra quais temas aparecem juntos nos artigos;
> - **coautoria entre países**, que mostra quais países escrevem trabalhos juntos;
> - **cocitação**, que mostra quais obras são citadas juntas e formam a base da área.

## Slide 6: Coleta (45 s)

> A coleta foi feita na **Web of Science**, que reúne trabalhos revisados por pares e por isso dá mais credibilidade, em 22 de novembro de 2026.
> A string buscou termos de nuvem e elasticidade combinados com termos de custo, no título, no resumo e nas palavras-chave.
> Vieram **10.132 documentos**, exportados em 21 lotes, sem nenhuma duplicata.
> No mapa ficaram as palavras com pelo menos 20 ocorrências, 300 no total. **Palavras muito raras trariam temas que não têm relação com a pesquisa e deixariam o mapa ilegível.**

## Slide 7: Mapa de coocorrência (1 min)

> Este é o mapa de coocorrência gerado no VOSviewer.
> Cada círculo é uma palavra-chave, e **quanto maior o círculo, mais vezes ela aparece**. As linhas ligam palavras que aparecem juntas nos mesmos artigos.
> As cores são os clusters, grupos de palavras que andam juntas. O mapa mostra **seis grandes áreas de pesquisa**.

## Slide 8: As seis áreas (1 min 30 s)

> Resumindo cada uma:
> 1. **Segurança e privacidade**: dados pessoais e sensíveis, gerados em grande volume por dispositivos IoT, que podem estar guardados de forma insegura na nuvem.
> 2. **Autoscaling, elasticidade e custo**: ajustar os recursos automaticamente à demanda. **É a área desta pesquisa.**
> 3. **Otimização e escalonamento**: decidir a prioridade das tarefas e para qual VM vai cada requisição, para não sobrecarregar e manter a qualidade.
> 4. **Virtualização e energia**: a visão do provedor, que junta VMs em menos servidores físicos para gastar menos energia sem quebrar o SLA.
> 5. **Edge e fog**: processar perto do usuário para reduzir a latência, e decidir onde cada tarefa será processada.
> 6. **Serverless e spot**: formas mais baratas de contratar recursos, mas com risco de interrupção, que precisa ser gerenciado.

## Slide 9: Cluster 2 (1 min)

> No cluster 2 aparecem termos como autoscaling, elasticidade, custos, aprendizado de máquina e Kubernetes.
> Um exemplo: Yadav e colaboradores (2026) **reduziram em 41,9% o custo de pequenas aplicações web**, com 75,9% menos violações de SLA.
> **Atenção ao dizer isso:** a comparação é entre um autoscaling inteligente e um autoscaling por limiar fixo, e o resultado é de **simulação**. Não é uma comparação com servidores fixos.

## Slide 10: Q2, temas recentes (1 min)

> O gráfico mostra o ano médio em que cada termo aparece.
> **Custo é o tema mais recente (2024)**, seguido de serverless e Kubernetes. Máquinas virtuais e elasticidade aparecem em estudos mais antigos.
> Isso indica que **a área está se deslocando para o custo**.
> As abordagens mais usadas são aprendizado de máquina, algoritmos genéticos, simulação e aprendizado por reforço, muitas vezes para prever a carga.

## Slide 11: Q3, produção (45 s)

> A produção cresce desde 2009 e se mantém alta. O ano de 2026 está incompleto porque a coleta foi em novembro.
> São **mais de 192 mil citações**, com h-index 159.
> O autor mais produtivo é Rajkumar Buyya, e a instituição mais produtiva é a Universidade de Melbourne.

## Slide 12: Q3, o Brasil (1 min)

> **China, Estados Unidos e Índia lideram.**
> **O Brasil está em 14º, com 284 documentos, só 2,8% do total.** Colabora principalmente com China, Índia, Austrália e Estados Unidos.
> E o mais importante para nós: **só 4 documentos têm autores de Goiás, e nenhum trata de custo de nuvem para PMEs.** É aí que está a lacuna.

## Slide 13: Q4, estrutura intelectual (45 s)

> Na rede de cocitação, as obras que formam a base da área são Armbrust et al. (2010), sobre a economia da nuvem, Calheiros et al. (2011), que criou o simulador CloudSim, e Buyya et al. (2009).
> Os periódicos mais citados são IEEE Access, Future Generation Computer Systems e IEEE Transactions on Cloud Computing.

## Slide 14: Considerações finais (1 min)

> Para concluir:
> - **a pesquisa sobre custo e elasticidade em nuvem se organiza em seis áreas**, e o autoscaling voltado ao custo é um tema recente e em crescimento;
> - **há uma lacuna**: o Brasil tem pouca participação, Goiás menos ainda, e ninguém estudou o custo de nuvem para PMEs;
> - **a próxima etapa** é uma revisão sistemática sobre autoscaling e uma estimativa de quanto uma PME economizaria ao trocar a capacidade fixa pelo autoscaling, principalmente quando não tem equipe dedicada.
>
> **Obrigado. Fico à disposição para perguntas.**

## Slide 15: Referências

Deixe o slide na tela durante as perguntas.

---

## Perguntas prováveis e como responder

**"O estudo prova que o autoscaling economiza?"**
Não. A bibliometria mostra **o que está sendo pesquisado**, não se a técnica funciona. A economia de 41,9% é de um artigo específico, em simulação. Medir a economia para uma PME é justamente a próxima etapa.

**"Por que a Web of Science e não o Google Scholar?"**
Porque ela reúne trabalhos revisados por pares e exporta os dados num formato que o VOSviewer lê.

**"Por que pelo menos 20 ocorrências?"**
Para manter o mapa legível e representativo. Palavras raras trariam temas sem relação com a pesquisa.

**"Vocês excluíram algum artigo?"**
Não, nesta etapa entraram todos os 10.132 documentos nos mapas. A seleção de artigos para leitura acontece na próxima etapa, a revisão sistemática.

**"O que é FinOps?"**
É a gestão dos custos de nuvem feita em conjunto por tecnologia, finanças e negócio, para gastar só o necessário.

**"Qual a diferença entre coautoria e cocitação?"**
Coautoria mostra quem escreve junto, que no nosso caso são países. Cocitação mostra quais obras são citadas juntas por outros artigos.

**"Por que limiar fixo e não VM fixa?"**
No estudo do Yadav, as duas políticas comparadas são de autoscaling. A de limiar fixo sobe ou desce máquinas quando, por exemplo, a CPU passa de 70%. A proposta deles é mais leve e adaptativa.

---

## Dicas

- Fale olhando para o público, não para o slide. O slide serve só de apoio.
- No slide 7, aponte o cluster 2 no mapa enquanto fala.
- Se faltar tempo, encurte os slides 6, 11 e 13.
- No PowerPoint, use o **modo apresentador** (Alt+F5): as notas de cada slide aparecem só para você.

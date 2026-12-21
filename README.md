Diário de Uso de IA (AI Usage Diary)
Ideia
Um aplicativo web pessoal de Diário de Uso de IA, onde estudantes universitários podem registrar cada vez que utilizam uma ferramenta de inteligência artificial generativa.

Cada registro contém:

Data de utilização;
Ferramenta de IA utilizada;
Objetivo do uso;
Nível de utilidade (1 a 5);
O que o estudante aprendeu.
Público-alvo
Estudantes de graduação em Ciência da Computação e Sistemas de Informação que utilizam ferramentas de IA em atividades acadêmicas e programação e precisam declarar seu uso aos professores.

Problema
Aproximadamente metade das conversas entre estudantes e ferramentas de IA busca respostas diretas (Anthropic, 2025), e uma maior confiança na IA está associada a uma redução do pensamento crítico (Lee et al., CHI 2025).

Entretanto, os estudantes não possuem um registro organizado de como utilizam essas ferramentas. Por isso, podem ter dificuldades para refletir sobre quais atividades delegaram à IA, o que realmente aprenderam e como declarar corretamente esse uso em trabalhos acadêmicos.

Diferencial
As ferramentas de IA armazenam o histórico das conversas, mas não incentivam a reflexão sobre o aprendizado nem ajudam na elaboração de declarações de uso em atividades acadêmicas.

Aplicativos de anotações e planilhas são genéricos e exigem mais tempo para preencher.

Este diário busca tornar o processo mais rápido e simples, permitindo registrar cada utilização em menos de 30 segundos e incentivando uma pequena reflexão sobre o que foi aprendido.

Como funciona
Um aplicativo web desenvolvido com Flask e SQLite.

Os usuários poderão:

Criar novos registros de uso de IA;
Visualizar todos os registros salvos;
Pesquisar registros específicos;
Editar registros existentes;
Excluir registros.
O sistema contará com validação dos campos obrigatórios, das datas e das notas de utilidade.

Tecnologias
Python
Flask
SQLite
HTML
CSS
Armazenamento
Todos os registros serão armazenados localmente utilizando SQLite.

📚 Documentação do Projeto
Abaixo estão organizadas as etapas de desenvolvimento do projeto.

Documento das etapas 1 a 6 do Projeto 1 (SI 26.2). O CRUD está no repositório, e o README explica como rodar.

---

## 1. Desk Research

**O que eu queria descobrir:** como estudantes universitários usam IA nos estudos e o que acontece com a forma como eles pensam quando esse uso não é registrado nem revisto.

Usei duas fontes: uma com dados reais de uso e uma acadêmica. Não incluí notícias nem vídeos, porque as duas já davam base suficiente para o problema.

**Board no Figma (Template de Desk Research):** https://www.figma.com/board/H9J10hVGFE1hmAdeh3Zowk

![Board do Desk Research](docs/boards/01-desk-research.png)

### Fonte 1 · Dados: Anthropic Education Report (abril de 2025)

A Anthropic analisou cerca de 1 milhão de conversas anonimizadas de contas com e-mail de universidade na Claude.ai. Dessas, 574.740 eram sobre estudo. O que mais me chamou atenção:

- Cerca de **47%** das conversas eram "diretas": o estudante queria a resposta ou o conteúdo com pouco diálogo.
- Nas respostas, a IA fazia sobretudo tarefas de **criar** (39,8%) e **analisar** (30,2%), que são os níveis mais altos da Taxonomia de Bloom. O próprio relatório levanta o risco de o estudante terceirizar esse tipo de raciocínio.
- Os autores admitem uma limitação importante: eles só observam **o que o estudante pede**, não como ele usa a resposta depois.

Link: https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude (acessado em 19/12/2026)

### Fonte 2 · Acadêmica: Lee et al., CHI 2025 (Microsoft Research e Carnegie Mellon)

O artigo *The Impact of Generative AI on Critical Thinking* fez um survey com 319 profissionais, que deram 936 exemplos de uso de IA no trabalho. O resultado principal: quanto **maior a confiança na IA**, **menos** pensamento crítico; quanto maior a autoconfiança da pessoa, mais ela questiona. O pensamento crítico passa a ser verificar, integrar respostas e se responsabilizar pelo resultado.

A amostra é de profissionais, não de estudantes. Mesmo assim, considero útil como pista sobre o comportamento.

Link: https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/ · DOI: https://doi.org/10.1145/3706598.3713778 (acessado em 19/12/2026)

### O que juntei das duas

1. O uso de IA por universitários é grande e envolve tarefas de raciocínio de alto nível.
2. A relação da pessoa com a IA importa: confiar demais se associa a verificar menos.
3. **A lacuna:** os dados vêm de análise de logs feita por terceiros e de surveys pontuais. Nenhuma das duas fontes dá ao estudante um registro contínuo do **próprio** uso, justamente o que o relatório da Anthropic diz não conseguir medir.

**Referências**

- Handa, K. et al. *Anthropic Education Report: How University Students Use Claude.* Anthropic, 2025.
- Lee, H.-P. et al. *The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers.* CHI '25, ACM, 2025. https://doi.org/10.1145/3706598.3713778

---

## 2. Canvas do Problema (Cabeludo)

| Bloco | O que escrevi |
|-------|---------------|
| **Tema** | Diário de Uso de IA |
| **O problema cabeludo** | Quase metade das conversas de estudantes com IA é de "resposta direta" (Anthropic, 2025), e a IA faz principalmente tarefas de criar e analisar. Confiar mais na IA se associa a pensar menos criticamente (Lee et al., 2025). Mesmo assim, o estudante não tem registro do próprio uso: não sabe o quanto delega nem o que aprendeu. |
| **Público-alvo direto** | Estudantes de graduação, como os de SI e CC, que usam IA em trabalhos, estudo e código |
| **Público-alvo indireto** | Professores, que precisam avaliar autoria e ler declarações de uso de IA; a instituição, que tem regras diferentes por disciplina; futuros empregadores |
| **Gambiarras** | Confiar na memória, procurar no histórico de cada ferramenta, tirar prints, anotar solto e escrever a declaração de uso “de cabeça” na hora da entrega. Minha solução precisa ser mais fácil de usar do que essas gambiarras. |
| **Desafios** | *Técnico:* o histórico fica espalhado entre ferramentas. *Humano:* registrar dá trabalho no momento, e encarar o próprio uso pode incomodar, então o hábito morre rápido. *Contextual:* as regras sobre IA mudam de disciplina para disciplina. |
| **Oportunidades** | O estudante passa a enxergar o quanto delega e o que aprendeu. A declaração de uso de IA, que já é exigida na disciplina, sai de registros reais. A conversa com o professor fica mais honesta. Para a universidade como um todo, o ganho é um uso de IA mais transparente e consciente. |

**Board no Figma (Canvas do Problema Cabeludo):** https://www.figma.com/board/1FkYg1V24ZCIWvZ64L0glt

![Canvas do Problema Cabeludo](docs/boards/02-canvas-problema-cabeludo.png)

**Em uma frase:** estudantes que usam IA no dia a dia não têm um registro leve e reflexivo desse uso, e por isso não conseguem declará-lo com precisão nem perceber o quanto estão delegando.

---

## 3. Máquina do Tempo

**Ponto de partida.** O recorte é o registro e a reflexão sobre o uso de IA por estudantes universitários. Ele é relevante (afeta quem estuda hoje), observável (há dados nas fontes do desk research) e aberto (ainda não há solução consolidada). Os sinais que encontrei nas fontes:

- *Tendência:* adoção crescente de IA entre estudantes.
- *Dor persistente:* a dúvida sobre cola e sobre perda de habilidades, que o relatório da Anthropic cita.
- *Lacuna:* as ferramentas guardam o histórico, mas não ajudam a refletir nem a declarar.

**Passado (contexto).** A ajuda externa vinha de livros, monitores, colegas e buscadores. A busca tradicional na web costuma entregar respostas diretas, sem diálogo (Anthropic, 2025). Existia o hábito de citar a fonte, e isso deixava um rastro do que cada trabalho usou.

**Presente (problema).** A IA conversa, escreve e resolve em segundos, e o uso é informal. As gambiarras são memória, prints e histórico solto. O que funciona é a rapidez. O que não funciona é que depois ninguém sabe dizer como usou, e a declaração fica vaga.

**Futuro (mundo ideal).** Registrar leva segundos. O estudante vê seu padrão de uso, o que aprendeu e o que só delegou. A declaração de uso sai pronta dos registros. O ganho é mais autonomia para o estudante e mais confiança entre aluno e professor.

**Board no Figma (Máquina do Tempo):** https://www.figma.com/board/eRUXN2tblJstxew4AzTkVZ

![Máquina do Tempo](docs/boards/03-maquina-do-tempo.png)

---

## 4. Ideação (6-3-5) e Matriz de Priorização

O 6-3-5 é uma dinâmica de grupo, então fiz uma adaptação individual: escrevi 3 ideias e fui evoluindo cada uma em mais duas rodadas, como se passasse a folha para o colega ao lado.

| Ideia | Rodada 1 | Rodada 2 | Rodada 3 |
|-------|----------|----------|----------|
| **A. Diário manual (CRUD)** | Formulário com data, ferramenta, finalidade, utilidade e aprendizado | Busca por ferramenta ou finalidade | Campo "o que aprendi" para forçar a reflexão |
| **B. Painel de estatísticas** | Gráfico de uso por ferramenta | Comparar semanas e ver tendências | Alerta quando quase todo o uso é "direto" |
| **C. Gerador de declaração de uso** | Gera o texto da declaração a partir dos registros | Filtro por período e por disciplina | Modelos de texto por professor |

**Matriz de Priorização (Impacto x Esforço)**

| Ideia | Impacto (1 a 5) | Esforço (1 a 5) | Quadrante |
|-------|-----------------|-----------------|-----------|
| A. Diário manual | 4 | 2 | **Quick Win** |
| B. Painel de estatísticas | 3 | 4 | Cuidado / Descarte neste semestre |
| C. Gerador de declaração | 3 | 2 | Fill-in |

```
 Impacto
   alto |  Grandes Projetos      |  Quick Wins
        |                        |    [A]
        |------------------------+--------------------
   baixo|  Cuidado / Descarte    |  Fill-ins
        |    [B]                 |    [C]
        +------------------------+--------------------
                 alto  <-  Esforço  ->  baixo
```

**Escolha: a ideia A.** Ela resolve o núcleo do problema com pouco esforço e é a base das outras duas: sem registros, não existe painel nem declaração.

---

## 5. Don't Build This (ideia A)

Escrevi a ideia seguindo as dicas da disciplina: usuário específico, problema real, diferencial e como funciona. O texto foi feito em inglês, que é o idioma que a ferramenta recomenda.

> **Idea:** A personal "AI Usage Diary" web app where university students log each time they use a generative AI tool: date, tool, purpose, usefulness (1–5) and what they learned. Records are stored locally, and students can search, edit and delete them.
>
> **Target user:** Undergraduate Computer Science and Information Systems students who use AI tools for coursework and programming and must declare their AI use to professors.
>
> **Problem:** About half of student–AI conversations seek direct answers (Anthropic, 2025), and higher confidence in AI is linked to less critical thinking (Lee et al., CHI 2025). Yet students have no record of their own usage, so they cannot reflect on what they delegated or write an accurate AI-use declaration.
>
> **Differentiator:** AI tools keep chat history but do not prompt reflection or support course-level declarations. Notes apps and spreadsheets are generic and slow to fill in. This diary takes under 30 seconds per entry and asks for a short "what I learned" reflection.
>
> **How it works:** A web form (Flask + SQLite) with create, list, edit and delete, validation of required fields, date and score, and local storage only.

**Análise crítica: os maiores riscos que enxergo e como pretendo lidar com eles**

1. **Concorrência genérica.** Uma planilha ou um bloco de notas resolve o registro. Minha resposta é o diferencial: um cadastro em menos de 30 segundos e um campo de reflexão ("o que aprendi") que as ferramentas genéricas não pedem.
2. **Baixa adesão.** O risco real é o hábito de registrar sumir em poucos dias. Por isso o formulário é curto, só tem 5 campos e só 2 são de texto livre obrigatório.
3. **Dependência de ação manual.** Como o registro é manual, ele depende de honestidade do estudante. Isso é uma limitação assumida: o produto é uma ferramenta de reflexão pessoal, não de fiscalização.

**Descrição final da ideia (depois da análise):** o Diário de Uso de IA é um registro pessoal e leve, em que o estudante anota em segundos cada uso de IA, dá uma nota de utilidade e escreve o que aprendeu. O objetivo é criar consciência sobre quanto se delega e facilitar a declaração de uso exigida nas disciplinas.

---

## 6. Canvas de Modelagem Prática e esboço das telas

### Requisitos

**Tema da elicitação:** como o sistema pode ajudar estudantes a registrar e refletir sobre o uso que fazem de IA?

Fiz o brainwriting individualmente, em 3 rodadas, escrevendo as necessidades no formato “O sistema deve...”:

1. **Rodada 1:** registrar um uso de IA; mostrar os registros; corrigir um registro.
2. **Rodada 2** (complementando a rodada 1): pedir uma nota de utilidade e o que aprendi; impedir datas futuras; apagar um registro.
3. **Rodada 3:** buscar registros; gerar o texto da declaração de uso; mostrar um gráfico por semana.

Depois agrupei as ideias parecidas (cadastro, consulta, edição e exclusão, qualidade dos dados e extras), transformei em requisitos objetivos e classifiquei cada um como Essencial, Desejável ou Opcional. Evitei termos vagos como “fácil” ou “rápido” e escrevi critérios que dá para verificar.

**Lista final de requisitos:**

| Prioridade | Requisito |
|-----------|-----------|
| Essencial | O sistema deve permitir cadastrar um registro com data, ferramenta, finalidade, utilidade (1 a 5) e aprendizado (opcional). |
| Essencial | O sistema deve listar os registros do mais recente para o mais antigo. |
| Essencial | O sistema deve permitir editar qualquer campo de um registro existente. |
| Essencial | O sistema deve excluir um registro somente depois de o usuário confirmar. |
| Essencial | O sistema deve recusar registros sem ferramenta, sem finalidade, com data futura ou com utilidade fora de 1 a 5, mostrando a mensagem de erro correspondente. |
| Essencial | Os dados devem continuar disponíveis depois de fechar e reabrir o sistema (SQLite local). |
| Desejável | O sistema deve permitir buscar por trecho da ferramenta ou da finalidade. |
| Desejável | O sistema deve gerar o texto da declaração de uso de IA a partir dos registros de um período. |
| Opcional | O sistema deve mostrar um gráfico de uso por ferramenta e por semana. |

Dos requisitos acima, a versão entregue cobre todos os essenciais e a busca (desejável).

### Canvas

| Item | Definição |
|------|-----------|
| **Entidade** | `Registro` (um uso de IA) |
| **Campos** | `id` (automático), `data` (obrigatória, não futura), `ferramenta` (obrigatória), `finalidade` (obrigatória), `utilidade` (inteiro de 1 a 5, obrigatória), `aprendizado` (opcional) |
| **Create** | Formulário "Novo registro": valida e grava |
| **Read** | Lista com busca por ferramenta ou finalidade |
| **Update** | Formulário de edição já preenchido |
| **Delete** | Exclusão com confirmação. Um *soft delete* ficaria para uma versão futura |
| **Armazenamento** | SQLite (`diario_ia.db`) |
| **Validação** | Campos obrigatórios, data válida e não futura, utilidade de 1 a 5 |
| **Tecnologia** | Python 3 e Flask |

Link do project modelo canva:
[Vídeo de demonstração]([COLE_O_LINK_AQUI](https://www.figma.com/design/MYwdnGhdUOgoQElnX3L5bM/Problem-Canvas-%E2%80%94-Di%C3%A1rio-de-Uso-de-IA?node-id=0-1&t=onkHSEEDggJZJuTl-0)
### Esboço das telas (protótipo não funcional)

As 3 funcionalidades essenciais que escolhi mostrar: cadastrar, listar e a mensagem de erro.

**Tela 1 · Lista de registros**

![Lista de registros](docs/wireframes/01-lista.png)

**Tela 2 · Novo registro / Editar**

![Formulário](docs/wireframes/02-formulario.png)

**Tela 3 · Erro de validação**

![Erro de validação](docs/wireframes/03-erro-validacao.png)

**Fluxo de cadastro**

![Fluxo de cadastro](docs/wireframes/04-fluxo.png)

**Fluxo básico:** botão "+ Novo", depois o formulário, "Salvar", e o registro aparece na lista.

---

## Extra · Visão do Produto

Para **estudantes universitários que usam IA nos estudos**,
cujo **problema é não ter um registro do próprio uso, nem como refletir sobre ele ou declará-lo**,
o **Diário de Uso de IA**
é um **aplicativo web de registro pessoal**
que **permite anotar em segundos cada uso de IA e o que se aprendeu**.
Diferentemente de **planilhas, bloco de notas e do histórico solto de cada ferramenta**,
o nosso produto **pede uma reflexão rápida a cada registro e prepara o terreno para a declaração de uso**.

---

## Declaração de uso de IA

Usei o Claude (Anthropic) neste projeto. Ele me ajudou a:

- buscar e resumir as duas fontes do desk research (o Anthropic Education Report e o artigo de Lee et al., CHI 2025), citadas acima com link;
- escrever o código do CRUD (Flask e SQLite) e os testes das quatro operações e das validações;

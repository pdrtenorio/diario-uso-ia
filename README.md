# Diário de Uso de IA (AI Usage Diary)

## Ideia
Um aplicativo web pessoal de Diário de Uso de IA, onde estudantes universitários podem registrar cada vez que utilizam uma ferramenta de inteligência artificial generativa.

Cada registro contém:
- Data de utilização;
- Ferramenta de IA utilizada;
- Objetivo do uso;
- Nível de utilidade (1 a 5);
- O que o estudante aprendeu.

## Público-alvo
Estudantes de graduação em Ciência da Computação e Sistemas de Informação que utilizam ferramentas de IA em atividades acadêmicas e programação e precisam declarar seu uso aos professores.

## Problema
Aproximadamente metade das conversas entre estudantes e ferramentas de IA busca respostas diretas (Anthropic, 2025), e uma maior confiança na IA está associada a uma redução do pensamento crítico (Lee et al., CHI 2025).

Entretanto, os estudantes não possuem um registro organizado de como utilizam essas ferramentas. Por isso, podem ter dificuldades para refletir sobre quais atividades delegaram à IA, o que realmente aprenderam e como declarar corretamente esse uso em trabalhos acadêmicos.

## Diferencial
As ferramentas de IA armazenam o histórico das conversas, mas não incentivam a reflexão sobre o aprendizado nem ajudam na elaboração de declarações de uso em atividades acadêmicas.

Aplicativos de anotações e planilhas são genéricos e exigem mais tempo para preencher.

Este diário busca tornar o processo mais rápido e simples, permitindo registrar cada utilização em menos de 30 segundos e incentivando uma pequena reflexão sobre o que foi aprendido.

## Como funciona
Um aplicativo web desenvolvido com Flask e SQLite.

Os usuários poderão:
- Criar novos registros de uso de IA;
- Visualizar todos os registros salvos;
- Pesquisar registros específicos;
- Editar registros existentes;
- Excluir registros.

O sistema contará com validação dos campos obrigatórios, das datas e das notas de utilidade.

## Tecnologias
- Python
- Flask
- SQLite
- HTML
- CSS

## Armazenamento
Todos os registros serão armazenados localmente utilizando SQLite.

---

## 📚 Documentação do Projeto

Abaixo estão organizadas as etapas de desenvolvimento do projeto.

### Etapas 1 a 6

A documentação completa está disponível em:

➡️ [Visualizar todas as etapas](ETAPAS.md)

### Materiais Visuais

Os registros das atividades, pesquisas, canvas e protótipos estão disponíveis na pasta:

➡️ [Acessar documentos e imagens](docs/)

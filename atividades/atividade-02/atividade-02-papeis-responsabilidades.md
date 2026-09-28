# Atividade 2: Organização da Qualidade no LocalEats

**Unidade Curricular:** Qualidade de Software
**Projeto:** LocalEats
**Modalidade:** Individual
**Integrante:** Rafael de Souza Santos

---

## Tarefa 1: Diagnóstico da situação

| Problema identificado | Possível consequência para o produto ou para a equipe |
|---|---|
| Os critérios para considerar uma funcionalidade pronta não estão claros. | Cada pessoa entende "pronto" de um jeito. Funcionalidades incompletas ou sem teste chegam aos usuários, e surgem discussões sobre o que deveria ter sido feito. |
| Alguns integrantes acreditam que somente o QA deve testar. | A qualidade fica concentrada em uma pessoa. Desenvolvedores entregam sem testar, os defeitos são descobertos tarde e o QA vira gargalo. |
| Defeitos são identificados, mas nem sempre registrados ou acompanhados. | Defeitos são esquecidos ou corrigidos sem prioridade, voltam a acontecer e não há histórico para saber o que foi resolvido. |

**A qualidade do LocalEats deve ser responsabilidade exclusiva do profissional de QA? Justifiquem.**

Não. O QA contribui com técnicas de teste e visão crítica do produto, mas a qualidade é construída ao longo de todo o desenvolvimento. O responsável pelo produto define o que é qualidade por meio dos critérios de aceitação, o desenvolvedor constrói com cuidado e cria testes unitários, e a liderança técnica garante as práticas de revisão. Se só o QA for responsável, os defeitos são encontrados tarde e a equipe deixa de se sentir dona do resultado. Por isso a qualidade é uma responsabilidade compartilhada.

---

## Tarefa 2: Papéis e competências

Como o trabalho é individual, o integrante Rafael de Souza Santos analisou os quatro papéis definidos.

| Integrante | Papel analisado | Responsabilidades relacionadas à qualidade | Competências técnicas | Competências comportamentais |
|---|---|---|---|---|
| Rafael | Responsável pelo produto (PO) | Definir os critérios de aceitação, priorizar a correção dos defeitos e aprovar a disponibilização da versão. | Escrita de requisitos e histórias de usuário, critérios de aceitação, gestão de backlog. | Comunicação com a equipe, visão de negócio, tomada de decisão. |
| Rafael | Desenvolvedor | Implementar a funcionalidade, criar testes unitários, revisar o código dos colegas e corrigir defeitos. | Programação, testes unitários, controle de versão (Git) e revisão de código. | Colaboração, responsabilidade pelo próprio código, abertura a críticas. |
| Rafael | QA (analista de qualidade) | Planejar e executar testes do sistema, revisar requisitos, registrar e acompanhar defeitos, dar parecer sobre a qualidade da versão. | Técnicas de teste (partição de equivalência, valor limite, tabela de decisão, transição de estados), escrita de casos de teste, ferramenta de registro de defeitos. | Pensamento crítico, atenção a detalhes, comunicação clara para relatar defeitos sem gerar conflito. |
| Rafael | Liderança técnica | Garantir as práticas de qualidade (revisão de código, testes obrigatórios), apoiar a decisão técnica de liberar a versão e conduzir a publicação. | Arquitetura, integração e entrega contínuas (CI/CD), critérios de revisão de código. | Liderança, mentoria, organização e mediação de conflitos. |

Observação: certificações (por exemplo, CTFL, para a área de testes) podem ser usadas como desenvolvimento profissional, mas não substituem a experiência nem são obrigatórias para o papel.

---

## Tarefa 3: Matriz de responsabilidades (RACI)

Legenda: R = Responsável, A = Aprovador, C = Consultado, I = Informado. "A/R" indica que o mesmo papel executa e responde pelo resultado.

| Atividade de qualidade | Responsável pelo produto | Desenvolvedor | QA | Liderança técnica |
|---|---|---|---|---|
| Definir critérios de aceitação | A/R | C | C | I |
| Revisar requisitos | A | R | R | C |
| Implementar a funcionalidade | I | R | I | A |
| Revisar o código | I | R | I | A |
| Criar testes unitários | I | A/R | C | I |
| Planejar e executar testes do sistema | C | C | A/R | I |
| Registrar e acompanhar defeitos | I | C | A/R | I |
| Priorizar a correção dos defeitos | A/R | C | C | C |
| Aprovar a disponibilização da versão | A | I | C | R |

Verificação das regras: todas as atividades têm pelo menos um R e um único A.

**Lacuna ou conflito encontrado**

A atividade "Registrar e acompanhar defeitos" está concentrada no QA (A/R). Se o QA estiver ausente ou sobrecarregado, os defeitos deixam de ser registrados, o que repete o problema relatado pela direção. Para reduzir o risco, os desenvolvedores também devem registrar os defeitos que encontram nas revisões de código e nos testes unitários, ficando o QA responsável por conferir o acompanhamento.

---

## Práticas recomendadas

| Prática recomendada | Problema que ajuda a resolver | Papéis envolvidos |
|---|---|---|
| Definição de Pronto (Definition of Done) com critérios de aceitação escritos, incluindo revisão de código e testes unitários. | Critérios de "pronto" pouco claros e a ideia de que somente o QA testa. | Responsável pelo produto, desenvolvedor, QA, liderança técnica |
| Registro e triagem de defeitos em uma ferramenta única (por exemplo, issues do GitHub), com responsável, prioridade e status, revisados em uma reunião curta e periódica. | Defeitos não registrados ou acompanhados e falta de clareza sobre a prioridade da correção. | QA, desenvolvedor, responsável pelo produto |

---

## Uso de inteligência artificial

**Ferramenta utilizada:**
Claude (Anthropic).

**Como foi utilizada:**
Como apoio para propor os problemas organizacionais a partir do contexto do enunciado, sugerir os papéis, as competências e uma primeira versão da matriz RACI e das práticas de QA.

**Como as respostas foram verificadas:**
Conferi se a matriz cumpre as regras do enunciado (pelo menos um R e um único A por atividade), se os problemas correspondem às situações relatadas e se as práticas se ligam a esses problemas. Ajustei o que não fazia sentido para mim e me preparei para justificar cada decisão na defesa.

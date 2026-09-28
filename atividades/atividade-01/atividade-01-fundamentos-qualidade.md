# Atividade 1: Fundamentos e Características da Qualidade no LocalEats

**Unidade Curricular:** Qualidade de Software
**Projeto:** LocalEats (https://local-eats-unisenac.vercel.app/)
**Modalidade:** Individual
**Integrante:** Rafael de Souza Santos

---

## Tarefa 1: Fundamentos da qualidade

| Tipo | Necessidade | Interessado | Consequência se não for atendida |
|---|---|---|---|
| Explícita | O cadastro deve exigir senha com no mínimo 3 caracteres (regra informada no campo Senha do formulário "Criar Conta"). | Usuário e LocalEats | Contas com senhas mais fracas do que a regra anunciada e perda de confiança na interface. |
| Explícita | O usuário deve conseguir pesquisar restaurantes por culinária ou localização (campo "Buscar por culinária ou localização..." e funcionalidades descritas). | Usuário que procura um restaurante | O usuário não encontra restaurantes adequados e pode deixar de usar o aplicativo. |
| Implícita | Contas devem ser criadas somente com dados minimamente válidos (senha e e-mail coerentes). | LocalEats (negócio) | Cadastros com dados inconsistentes podem dificultar o contato e a recuperação de acesso, prejudicando pedidos. |
| Implícita | O sistema deve estar disponível e responder com rapidez ao pesquisar restaurantes e fazer pedidos. | Usuário | Lentidão ou indisponibilidade levam ao abandono do pedido e à perda de vendas para os restaurantes. |

**Um sistema que implementa todas as funcionalidades explicitamente solicitadas pode, ainda assim, apresentar baixa qualidade?**

Sim. Ter a funcionalidade não garante que ela atenda bem às necessidades de quem a usa. No LocalEats, a necessidade implícita de aceitar apenas dados minimamente válidos no cadastro mostra isso: a tela de "Criar Conta" existe e cria contas, mas, na exploração, aceitou uma senha de 2 caracteres mesmo com o campo indicando "Min. 3 caracteres". A funcionalidade está presente, porém o comportamento não corresponde ao que o próprio sistema anuncia. Qualidade é atender necessidades explícitas e implícitas, e não apenas listar funcionalidades.

---

## Tarefa 2: Exploração da aplicação

| Integrante | Funcionalidade | O que foi realizado | O que foi observado | Evidência |
|---|---|---|---|---|
| Rafael de Souza Santos | Criar conta | (1) Uso esperado: cadastro com nome "cadastrocorreto", e-mail "rafael@gmail.com" e senha de 3 caracteres. (2) Uso alternativo: cadastro com nome "rafael", e-mail "as@ss.s" e senha de 2 caracteres. | (1) O cadastro foi concluído e o usuário entrou no sistema, com a saudação "Olá, cadastrocorreto". (2) O campo Senha exibe o texto "Min. 3 caracteres", mas o cadastro com 2 caracteres foi aceito: o usuário entrou direto no sistema, com a saudação "Olá, rafael", e depois foi possível fazer login normalmente com essas credenciais. O e-mail "as@ss.s" também foi aceito. | `rafael-criar-conta-valido.png`, `rafael-logado-conta-valida.png`, `rafael-criar-conta-senha-2-caracteres.png`, `rafael-logado-senha-2-caracteres.png` |

Evidências (pasta `evidencias/`):

**Uso esperado: formulário preenchido e resultado**

![Cadastro válido](evidencias/rafael-criar-conta-valido.png)

![Usuário logado após cadastro válido](evidencias/rafael-logado-conta-valida.png)

**Uso alternativo: senha com 2 caracteres e resultado**

![Cadastro com senha de 2 caracteres](evidencias/rafael-criar-conta-senha-2-caracteres.png)

![Usuário logado após cadastro com senha de 2 caracteres](evidencias/rafael-logado-senha-2-caracteres.png)

---

## Tarefa 3: Requisitos e características de qualidade

| Integrante | Requisito de Qualidade | Característica ou subcaracterística | Justificativa | Como avaliar |
|---|---|---|---|---|
| Rafael de Souza Santos | O sistema deve rejeitar o cadastro quando a senha tiver menos de 3 caracteres e informar o motivo ao usuário, de acordo com a regra exibida no formulário ("Min. 3 caracteres"). | Adequação funcional > Correção funcional (ISO/IEC 25010) | A correção funcional trata de o sistema entregar o resultado correto. No LocalEats, o formulário anuncia uma regra e o sistema se comporta de outro modo ao aceitar 2 caracteres. Outras características poderiam se aplicar (por exemplo, Usabilidade > Proteção contra erros do usuário), mas a predominante é a correção funcional, porque o problema é o resultado não seguir a regra definida. | Cadastrar contas com senhas de 0, 1, 2, 3 e 4 caracteres e comparar o resultado com a regra. Contar quantos cadastros abaixo do mínimo foram aceitos indevidamente (o esperado é zero) e verificar se aparece uma mensagem clara de erro nos casos rejeitados. |

---

## Uso de inteligência artificial

**Ferramenta utilizada:**
Claude (Anthropic).

**Como foi utilizada:**
Como apoio para organizar a estrutura do documento, redigir as necessidades, o requisito de qualidade e a justificativa da característica, a partir das capturas de tela e das observações feitas por mim no site.

**Como as respostas foram verificadas:**
Os testes e as capturas de tela foram feitos por mim diretamente no LocalEats. Conferi o texto com o enunciado da atividade e com o que observei no site, ajustando o que não correspondia ao comportamento visto.

# Atividade 3: Estratégia e Projeto de Testes do LocalEats

**Unidade Curricular:** Qualidade de Software
**Projeto:** LocalEats (https://local-eats-unisenac.vercel.app/)
**Modalidade:** Individual
**Integrante:** Rafael de Souza Santos

---

## Tarefa 1: Planejamento dos testes

### 1.1 Objetivo dos testes

Verificar se o cadastro de novos usuários (Criar conta) aceita somente dados válidos, respeitando a regra de senha com no mínimo 3 caracteres exibida no formulário e rejeitando e-mails inconsistentes, e se o sistema informa o motivo quando o cadastro é recusado.

### 1.2 Escopo

| Integrante | Funcionalidade incluída | O que será verificado |
|---|---|---|
| Rafael de Souza Santos | Criar conta | Validação da senha (mínimo de 3 caracteres) e do e-mail no formulário de cadastro, e a mensagem exibida quando o dado é inválido. |

| Funcionalidade não incluída | Justificativa |
|---|---|
| Fazer pedido | Não faz parte do fluxo de cadastro escolhido para os testes. |

### 1.3 Abordagem

| Item | Decisão da equipe | Justificativa |
|---|---|---|
| Níveis de teste | Sistema | O cadastro será verificado pela interface, do preenchimento do formulário até o resultado exibido. |
| Tipos de teste | Funcional | O objetivo é verificar as regras de validação do cadastro. |
| Perspectiva caixa-preta ou caixa-branca | Caixa-preta | Serão consideradas as entradas e os resultados observáveis, sem acesso ao código. |
| Técnicas de teste | Análise de valor limite e partição de equivalência | A regra da senha tem um limite numérico (mínimo de 3 caracteres) e o e-mail possui classes de formato válido e inválido. |

### 1.4 Ambiente e responsabilidades

| Item | Definição |
|---|---|
| Ambiente necessário | Aplicação em https://local-eats-unisenac.vercel.app/, navegador desktop atualizado, conexão com a internet, e-mails fictícios que ainda não tenham sido cadastrados e senhas de teste (sem dados pessoais reais). |
| Responsáveis pelo planejamento | Rafael de Souza Santos |
| Responsáveis pela especificação dos casos | Rafael de Souza Santos |
| Responsáveis pela futura execução | Rafael de Souza Santos |

### 1.5 Critérios

| Critério | Definição da equipe |
|---|---|
| Entrada | Aplicação disponível na URL, formulário "Criar Conta" carregando e e-mails de teste ainda não cadastrados. |
| Saída | Os três casos de teste executados e os resultados registrados. |
| Suspensão | Aplicação indisponível ou formulário de cadastro que não carrega. |

---

## Tarefa 2: Riscos e técnicas de teste

### 2.1 Análise dos riscos

| ID | Integrante | Funcionalidade | Risco | Consequência | Probabilidade | Impacto | Prioridade | Justificativa |
|---|---|---|---|---|---|---|---|---|
| R01 | Rafael | Criar conta | O sistema aceitar o cadastro com senha abaixo do mínimo informado (menos de 3 caracteres). | Usuários com senhas mais fracas do que a regra anunciada e inconsistência entre a interface e o comportamento do sistema. | Alta | Média | Alta | Já ocorreu na exploração da Atividade 1 (senha de 2 caracteres aceita) e afeta a segurança das contas e a confiança na interface. |
| R02 | Rafael | Criar conta | O sistema aceitar o cadastro com e-mail inconsistente (por exemplo, "as@ss.s"). | Cadastros com e-mail inválido dificultam contato e recuperação de acesso. | Média | Média | Média | Foi observado com um exemplo ("as@ss.s"), mas a abrangência não foi verificada para outros formatos inválidos. |

### 2.2 Aplicação da técnica

#### Técnica 1: análise de valor limite

**Integrante responsável:** Rafael de Souza Santos
**Funcionalidade:** Criar conta
**Risco relacionado:** R01
**Técnica escolhida:** Análise de valor limite

**Por que a técnica foi escolhida?**
A regra da senha define um limite numérico (mínimo de 3 caracteres) e o risco R01 está justamente na fronteira entre uma senha inválida e uma válida. Erros costumam aparecer nos valores próximos ao limite.

**Aplicação da técnica**

Regra: senha com no mínimo 3 caracteres.

| Valor (caracteres) | Situação | Resultado esperado |
|---|---|---|
| 2 | Logo abaixo do limite (inválido) | Cadastro rejeitado |
| 3 | Limite mínimo (válido) | Cadastro aceito |
| 4 | Logo acima do limite (válido) | Cadastro aceito |

Os valores 2 e 3 verificam a fronteira; o valor 4 seria um caso adicional, não incluído nesta atividade.

**Casos derivados:** CT01 e CT02

#### Técnica 2: partição de equivalência

**Integrante responsável:** Rafael de Souza Santos
**Funcionalidade:** Criar conta
**Risco relacionado:** R02
**Técnica escolhida:** Particionamento de equivalência

**Por que a técnica foi escolhida?**
Não é possível testar todos os e-mails possíveis. Agrupando as entradas em classes que devem ter o mesmo comportamento, basta testar um valor representativo de cada classe.

**Aplicação da técnica**

| Classe | Situação | Valor representativo |
|---|---|---|
| Válida | E-mail com formato e domínio completos | nome@dominio.com |
| Inválida | E-mail sem "@" | nomedominio.com |
| Inválida | E-mail com domínio incompleto | as@ss.s |

Para esta atividade foi escolhida a classe do domínio incompleto, que já apareceu na exploração.

**Casos derivados:** CT03

### 3.1 Casos de teste

**CT01: Rejeitar cadastro com senha de 2 caracteres**

- **Integrante responsável:** Rafael de Souza Santos
- **Funcionalidade:** Criar conta
- **Risco ou requisito relacionado:** R01
- **Técnica utilizada:** Análise de valor limite
- **Pré-condição:** A aplicação está aberta na aba "Criar Conta" e o e-mail de teste ainda não foi cadastrado.
- **Dados de entrada:**
  - Nome Completo: Teste Limite Dois
  - E-mail: teste.ct01@exemplo.com
  - Senha: 2 caracteres (por exemplo, "ab")
- **Passos:**
  1. Abrir a aplicação e selecionar a aba "Criar Conta".
  2. Preencher nome, e-mail e a senha de 2 caracteres.
  3. Clicar em "Registrar".
- **Resultado esperado:** O cadastro não é realizado e o sistema informa que a senha deve ter no mínimo 3 caracteres.

**CT02: Aceitar cadastro com senha de 3 caracteres**

- **Integrante responsável:** Rafael de Souza Santos
- **Funcionalidade:** Criar conta
- **Risco ou requisito relacionado:** R01
- **Técnica utilizada:** Análise de valor limite
- **Pré-condição:** A aplicação está aberta na aba "Criar Conta" e o e-mail de teste ainda não foi cadastrado.
- **Dados de entrada:**
  - Nome Completo: Teste Limite Tres
  - E-mail: teste.ct02@exemplo.com
  - Senha: 3 caracteres (por exemplo, "abc")
- **Passos:**
  1. Abrir a aplicação e selecionar a aba "Criar Conta".
  2. Preencher nome, e-mail e a senha de 3 caracteres.
  3. Clicar em "Registrar".
- **Resultado esperado:** O cadastro é realizado e o usuário acessa o sistema, com a saudação exibindo o nome informado.

**CT03: Rejeitar cadastro com e-mail de domínio incompleto**

- **Integrante responsável:** Rafael de Souza Santos
- **Funcionalidade:** Criar conta
- **Risco ou requisito relacionado:** R02
- **Técnica utilizada:** Particionamento de equivalência
- **Pré-condição:** A aplicação está aberta na aba "Criar Conta".
- **Dados de entrada:**
  - Nome Completo: Teste Email Invalido
  - E-mail: as@ss.s
  - Senha: 4 caracteres (por exemplo, "abcd")
- **Passos:**
  1. Abrir a aplicação e selecionar a aba "Criar Conta".
  2. Preencher nome, o e-mail "as@ss.s" e a senha de 4 caracteres.
  3. Clicar em "Registrar".
- **Resultado esperado:** O cadastro não é realizado e o sistema informa que o e-mail é inválido.

### 3.2 Matriz de rastreabilidade

| Integrante | Funcionalidade | Risco ou requisito | Técnica utilizada | Casos de teste |
|---|---|---|---|---|
| Rafael | Criar conta | R01: cadastro aceito com senha abaixo do mínimo | Análise de valor limite | CT01 e CT02 |
| Rafael | Criar conta | R02: cadastro aceito com e-mail inconsistente | Particionamento de equivalência | CT03 |

Todos os riscos possuem pelo menos um caso de teste.

---

## Uso de inteligência artificial

**Ferramenta utilizada:**
Claude (Anthropic).

**Como foi utilizada:**
Como apoio para organizar o plano de testes, sugerir riscos e técnicas e redigir os casos de teste a partir do que observei na exploração do cadastro.

**Uma sugestão que precisou ser alterada ou rejeitada:**
A sugestão inicial da IA foi testar a funcionalidade de login. Depois de explorar o site, mudei o foco para "Criar conta", porque foi ali que encontrei a inconsistência com a regra de senha.

**Como as respostas foram verificadas:**
Conferi os riscos com o que observei no LocalEats, verifiquei se a técnica escolhida se aplica à regra (limite numérico da senha e classes de e-mail), revisei os passos e os resultados esperados e confirmei que todo risco tem casos de teste na matriz de rastreabilidade.

# Testes Automatizados — Atividade 4

## 1. Identificação

| Campo | Informação |
|---|---|
| Unidade curricular | Qualidade de Software |
| Projeto | LocalEats |
| Modalidade | Individual |
| Integrante | Rafael de Souza Santos |

## 2. Tabela de responsabilidades

| ID | Integrante | Tipo | Comportamento verificado | Arquivo e função |
|---|---|---|---|---|
| TU01 | Rafael de Souza Santos | Unitário | Um pedido de valor 30 atinge o valor mínimo e retorna `True`. | `tests/test_regras_localeats.py` — `test_pedido_atinge_valor_minimo` |
| TU02 | Rafael de Souza Santos | Unitário | Um pedido de valor 29, abaixo do mínimo, retorna `False`. | `tests/test_regras_localeats.py` — `test_pedido_abaixo_valor_minimo` |
| TF01 | Rafael de Souza Santos | Funcional | Após o login, uma pesquisa por “Restaurante Sabor 6” mostra a mensagem de ausência de resultados e o link do restaurante deixa de estar visível. | `tests/test_localeats.py` — `test_pesquisa_sem_resultado_mostra_mensagem` |

## 3. TDD de Rafael de Souza Santos

**Regra:** `pedido_atingiu_valor_minimo(valor_pedido)` deve retornar `True` para valores iguais ou superiores a 30, `False` para valores abaixo de 30 e lançar `ValueError` para valores negativos.

O primeiro teste escrito foi `test_pedido_atinge_valor_minimo`, que verifica que o valor 30 retorna `True`. Ele falhou com `ImportError`, pois a função ainda não existia.

A implementação mínima em `src/regras_localeats.py` verifica primeiro se o valor é negativo e, nesse caso, lança `ValueError`. Para os demais valores, retorna o resultado da comparação `valor_pedido >= 30`.

Em seguida foi escrito `test_pedido_abaixo_valor_minimo`, que verifica que 29 retorna `False`.

**Refatoração realizada:** não houve refatoração; a implementação foi mantida mínima.

## 4. Teste funcional

O teste `test_pesquisa_sem_resultado_mostra_mensagem`, em `tests/test_localeats.py`, abre o LocalEats, preenche o e-mail e a senha definidos nas constantes `EMAIL` e `PASSWORD`, clica no último botão “Entrar” e pesquisa por “Restaurante Sabor 6” usando o botão “Buscar”.

As três assertions verificam que:

1. “Restaurante Sabor 6” está visível antes da pesquisa;
2. “Nenhum restaurante encontrado.” está visível depois da pesquisa;
3. O link “Restaurante Sabor 6” não está visível depois da pesquisa.

As verificações usam `expect()` do Playwright, com auto-wait, sem `time.sleep`.

## 5. Falhas encontradas e corrigidas

- O site redirecionava para `/static/login.html`; o teste foi ajustado para preencher as credenciais e clicar no botão “Entrar” antes de pesquisar.
- Pressionar Enter no campo de busca não filtrava a lista; o teste passou a clicar no botão “Buscar”.

## 6. Uso de IA

**Ferramenta utilizada:** Claude e Codex.

**Como a ferramenta foi utilizada:** Claude foi usado para planejar e orientar os passos; Codex foi usado para gerar o código no VS Code.

**Sugestão que precisou ser alterada:** o fluxo foi ajustado para fazer login após o redirecionamento para `/static/login.html`; a ação de busca foi alterada de pressionar Enter para clicar em “Buscar”.

**Como o código foi verificado:** rodei o `pytest` a cada etapa, confirmei a falha inicial do TDD, li o código gerado e conferi o relatório.
## 7. Como executar

Na pasta `atividades/atividade-04/`, instale as dependências e o Chromium:

```powershell
pip install -r requirements.txt
playwright install chromium
```

Execute os testes:

```powershell
python -m pytest -v
```

Para executar os testes e salvar a saída em um relatório de texto (PowerShell):

```powershell
python -m pytest -v | Tee-Object -FilePath relatorio-pytest.txt
```


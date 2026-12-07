from playwright.sync_api import expect


EMAIL = "rafael@rafael"
PASSWORD = "rafael"


# Responsável: Rafael de Souza Santos
def test_pesquisa_sem_resultado_mostra_mensagem(page):
    page.goto("https://local-eats-unisenac.vercel.app/")

    page.get_by_placeholder("teste@teste.com").fill(EMAIL)
    page.get_by_placeholder("Sua senha secreta").fill(PASSWORD)
    page.get_by_role("button", name="Entrar").last.click()

    expect(page.get_by_text("Restaurante Sabor 6").first).to_be_visible()

    campo_busca = page.get_by_placeholder("Buscar por culinária ou localização...")
    campo_busca.fill("Restaurante Sabor 6")
    page.get_by_role("button", name="Buscar").click()

    expect(page.get_by_text("Nenhum restaurante encontrado.")).to_be_visible()
    expect(page.get_by_role("link", name="Restaurante Sabor 6")).not_to_be_visible()

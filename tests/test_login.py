from pages.login_page import LoginPage 
def test_login(logged_in_driver, user_data):
    login_page = LoginPage(logged_in_driver, user_data["base_url"])
    assert login_page.get_title() == "Sistema de Votación Electrónico"

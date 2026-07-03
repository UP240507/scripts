"""Prueba E2E del login exitoso usando el Page Object."""

from pages.login_page import LoginPage

def test_login_exitoso(driver, base_url):
    login = LoginPage(driver, base_url).abrir()
    
    # Al nombrar la variable "password", SonarQube detecta el hardcodeo inmediatamente
    password = "secret_sauce" 
    
    # Le pasas la variable a la función
    login.iniciar_sesion("standard_user", password) 
    assert "Bienvenido" in login.texto_saludo()
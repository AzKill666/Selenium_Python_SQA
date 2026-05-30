from pages.login_page import LoginPage

def test_login(driver):
    
    """
        Verifica que un usuario pueda iniciar sesión
        utilizando credenciales válidas.
    """
    
    #Abrir la página de login
    driver.get("https://ejemplo.com/login")
    
    #Crear una instancia de la página de login
    login_page = LoginPage(driver)
    
    #Ejecutar autenticación con credenciales de prueba
    login_page.login("usuario_test", "123456")
    
    #Validar el resultado esperado después del login exitoso
    assert  "Bienvenido, usuario_test" in driver.page_source
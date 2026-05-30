from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    
    """
        Clase base para todas las páginas del proyecto.

        Centraliza acciones comunes como buscar elementos,
        hacer clic y escribir texto utilizando esperas explícitas.
    """
    
    def __init__(self, driver, timeout=10):
        
        """
        Inicializa el controlador del navegador y el tiempo de espera.
        """
        
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        
    def find(self, locator):
        
        """
            Busca un elemento y espera hasta que sea visible.
        """
        
        return self.wait.until(
            EC.visibility_of_element_located(locator)
            )
    
    def click(self, locator):
        
        """
            Realiza clic sobre un elemento.
        """
        
        element = self.find(locator)
        element.click()
        
    def write(self, locator, text):
        
        """
            Limpia y escribe texto en un campo.
        """
        
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
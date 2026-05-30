from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    
    """
        Representa la paguina de inicio de sesión.
    """
    #Localizadores de elementos en la página de login
    USER_INPUT = (By.ID,  "user")
    PASS_INPUT = (By.ID,  "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR,  "button[type='submit']")
    
    def login(self, username, password):
        
        """
            Realiza el proceso de inicio de sesión.
        """
        
        self.write(self.USER_INPUT, username)
        self.write(self.PASS_INPUT, password)
        self.click(self.LOGIN_BUTTON)
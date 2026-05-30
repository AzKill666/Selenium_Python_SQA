import pytest

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

@pytest.fixture
def driver():
    
    """
        Fixture que configura el navegador Chrome
        antes de cada prueba y lo cierra al finalizar.
    """
    
    service = Service(ChromeDriverManager().install())
    
    driver = webdriver.Chrome(service=service)
    
    driver.maximize_window()
    
    yield driver
    
    driver.quit()
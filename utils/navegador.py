import os
from selenium import webdriver

def crear_driver():
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--incognito")
    opciones.add_argument("--window-size=1920,1080")
    
    if os.getenv("HEADLESS") == "1" or os.getenv("CI"):
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
    
    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    driver = webdriver.Chrome(options=opciones)
    driver.implicitly_wait(5)
    return driver

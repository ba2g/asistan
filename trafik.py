from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def sureyi_cek():
    options = Options()
    options.add_argument("--headless") # Sekmeyi/Tarayıcıyı asla açmaz, arkada çalışır
    options.add_argument("--window-size=1920,1080")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        # Doğrudan senin rotana gidiyor
        url = "https://www.google.com/maps/dir/Beşiktaş/Haliç+Üniversitesi"
        driver.get(url)
        
        # Sayfanın ve verdiğin XPath'in yüklenmesini bekle (Maks 20 sn)
        wait = WebDriverWait(driver, 20)
        senin_xpathin = "/html/body/div[1]/div[2]/div[9]/div[9]/div/div/div[1]/div[2]/div/div[1]/div/div/div[5]/div[1]/div[1]/div/div[1]"
        
        eleman = wait.until(EC.presence_of_element_located((By.XPATH, senin_xpathin)))
        
        sure = eleman.text
        return sure
    except Exception as e:
        return None
    finally:
        driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def dereceyi_cek():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        url = "https://www.accuweather.com/tr/tr/istanbul/318251/10-day-weather-forecast/318251"
        driver.get(url)
        
        wait = WebDriverWait(driver, 20)
        # Senin verdiğin AccuWeather XPath'i
        hava_xpath = "/html/body/div[2]/div[7]/div[1]/div[1]/div[1]/a/div[1]/div"
        
        eleman = wait.until(EC.presence_of_element_located((By.XPATH, hava_xpath)))
        return eleman.text # Örn: "22°"
    except Exception as e:
        print(f"Hava durumu çekilemedi: {e}")
        return None
    finally:
        driver.quit()
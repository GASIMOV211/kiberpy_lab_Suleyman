from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def check_amazon_price():
    # Настройка браузера
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    driver.get("https://www.amazon.com/Apple-Version-Silver-Unlocked-Renewed/dp/B0FS9PTZSF/ref=sr_1_2?crid=3I23965JGRV0D&dib=eyJ2IjoiMSJ9.T-qKRA1zgQ31h_ZaxnuOPS3VoYLIU6b1cfF3XikUMvpsjr2ZPESDn4sN78O9yf6kcU5L1DiePudliOU4FUErgbDzggEdcHcJfYCg5ZUzNm50HrMANndLQekT2vY1tosMIv7BNNniZb-h6oIByKj_BsGwex0DzmtqVB1gjmz15libsJKAbwygvIM6EcbqaArVTSdPtNeHNg7TTqR9fGs1_b2c1nMQS6WOdkuET1Tbd4E.LJnl-tUv3kNh9wTnAynTH2cS7pawt7VdJbcrHE9blvE&dib_tag=se&keywords=iphone%2B17&qid=1766166887&sprefix=iphone%2B17%2Caps%2C296&sr=8-2&th=1")  

    try:
        # Ждём появления элемента с классом 'a-price-whole'
        price_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "a-price-whole"))
        )

        # Получаем текст цены
        price = price_element.text
        print(f" Текущая цена товара: {price}")

    except Exception as e:
        print(" Ошибка при получении цены:", e)

    finally:
        time.sleep(3)
        driver.quit()

check_amazon_price()
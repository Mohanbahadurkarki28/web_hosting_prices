from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

def get_hosting_price(url, card_index=0):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        driver.get(url)
        time.sleep(3)  # give the page time to load fully

        # Adjust '.plan-card' and '.current-price' to match actual selectors
        cards = driver.find_elements(By.CSS_SELECTOR, ".plan-card")
        if card_index >= len(cards):
            return "Invalid card index"

        card = cards[card_index]
        price_elem = card.find_element(By.CSS_SELECTOR, ".current-price")
        name_elem = card.find_element(By.CSS_SELECTOR, ".plan-name")

        return {
            "name": name_elem.text.strip(),
            "price": price_elem.text.strip()
        }

    except Exception as e:
        return {"error": str(e)}

    finally:
        driver.quit()

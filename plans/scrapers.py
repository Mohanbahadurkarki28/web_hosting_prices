from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

def scrape_babal_host_demo():
    URL = "https://babal.host/"
    scraped_plans = []
    logger.info("Starting demo scrape for Babal Host...")

    options = Options()
    options.headless = True
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(service=ChromeService(), options=options)
    driver.get(URL)

    try:
        price_elements = driver.find_elements(By.CSS_SELECTOR, '.price')
        logger.info(f"Found {len(price_elements)} price elements.")

        for price_el in price_elements:
            try:
                # Go up two levels to get the container (adjust if needed)
                container = price_el.find_element(By.XPATH, '../../..')
                
                # Try to find a plan name inside container (h3 or h2 or first div with text)
                plan_name = None
                for tag in ['h3', 'h2', 'div']:
                    try:
                        elem = container.find_element(By.TAG_NAME, tag)
                        text = elem.text.strip()
                        if text:
                            plan_name = text
                            break
                    except NoSuchElementException:
                        continue
                
                price_text = price_el.text.strip()

                plan_data = {
                    "provider_name": "Babal Host",
                    "plan_name": plan_name or "Unknown Plan",
                    "hosting_type": "Cloud Hosting",
                    "price": price_text,
                    "storage": "Unlimited",
                    "bandwidth": "Unlimited",
                    "url": URL,
                }
                scraped_plans.append(plan_data)
            except Exception as e:
                logger.warning(f"Skipping a plan due to error: {e}")

        logger.info(f"Scraped {len(scraped_plans)} plans.")

    finally:
        driver.quit()

    return scraped_plans


def scrape_all_providers():
    return scrape_babal_host_demo()


if __name__ == "__main__":
    plans = scrape_all_providers()
    for p in plans:
        print(p)

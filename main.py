from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv


def scrape_olx_car_covers(output_file="car_covers.csv"):
    url = "https://www.olx.in/items/q-car-cover"

    # Headless Chrome
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(), options=chrome_options)
    driver.get(url)

    # ✅ Wait until at least one real itemBox3+ appears
    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "li[data-aut-id^='itemBox']"))
        )
    except:
        print("❌ Timeout: No items loaded.")
        driver.quit()
        return

    items = driver.find_elements(By.CSS_SELECTOR, "li[data-aut-id^='itemBox']")

    results = []
    for item in items:
        box_id = item.get_attribute("data-aut-id")
        if not box_id or not box_id.startswith("itemBox"):
            continue
        try:
            box_num = int(box_id.replace("itemBox", ""))
            if box_num < 3:  # skip ads
                continue
        except:
            continue

        try:
            title = item.find_element(By.CSS_SELECTOR, "span[data-aut-id='itemTitle']").text
        except:
            title = "N/A"
        try:
            price = item.find_element(By.CSS_SELECTOR, "span[data-aut-id='itemPrice']").text
        except:
            price = "N/A"
        try:
            location = item.find_element(By.CSS_SELECTOR, "span[data-aut-id='item-location']").text
        except:
            location = "N/A"
        try:
            link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
        except:
            link = "N/A"

        results.append([title, price, location, link])

    # Save to CSV
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price", "Location", "Link"])
        writer.writerows(results)

    print(f"✅ Scraped {len(results)} results and saved to {output_file}")
    driver.quit()


if __name__ == "__main__":
    scrape_olx_car_covers()

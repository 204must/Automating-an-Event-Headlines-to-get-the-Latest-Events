from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.eventbrite.com/d/online/free--events/")
time.sleep(3)
events = driver.find_elements(By.CSS_SELECTOR, "div.eds-event-card-content__title")[:5]
for i, event in enumerate(events, 1):
    print(f"Event {i}: {event.text}")
driver.quit()

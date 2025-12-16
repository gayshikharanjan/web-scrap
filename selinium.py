import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager    
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC
options=Options()
options.add_experimental_option("detach",True)
options.add_argument("--disable-blink-features-AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
url="https://www.amazon.in/s?k=phone"
driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=options)
driver.get(url)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(3)
selectors="h2.a-size-medium.a-spacing-none span"
wait=WebDriverWait(driver,30).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, selectors)))
titles=driver.find_elements(By.CSS_SELECTOR,selectors)
if titles:
    for title in titles:
        print(title.text)
    print("First Title:",titles[0].text)
else:
    print("No titles found.")
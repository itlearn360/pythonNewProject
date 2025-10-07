import requests
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.itlearn360.com/")

all_links=driver.find_elements(By.TAG_NAME,'a')
print(f"Total number of links on the page: {len(all_links)}")

for link in all_links:
    href = link.get_attribute('href')
    print(href)
response = requests.get(href)
if response.status_code >= 400:
        print(f"Broken links: {href} (Status Code:{response.status_code})")

driver.quit()

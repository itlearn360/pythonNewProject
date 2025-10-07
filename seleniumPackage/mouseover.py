from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.amazon.com/")

action = ActionChains(driver)
#  Action class - action object -- passing driver information as parameter
source=driver.find_element(By.XPATH,"//span[contains(text(),'Hello, Sign in')]")
print("Mouse is over the - HELLO, SIGN IN - option")
# using context click: right click method from the ActionChains class
action.move_to_element(source).perform()

driver.find_element(By.XPATH,"//span[contains(text(),'Create a List')]")
print("Click on Create a List option")
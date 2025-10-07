from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("http://swisnl.github.io/jQuery-contextMenu/demo.html")

driver.maximize_window()
# calling ActionChains class and create an object action
action = ActionChains(driver)
source=driver.find_element(By.XPATH,"//span[@class='context-menu-one btn btn-neutral']")
# using context click: right click method from the ActionChains class
action.context_click(source).perform()
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("http://jqueryui.com/droppable/")

driver.maximize_window()

# calling ActionChains class and create an object action
action = ActionChains(driver)
#  Action class - action object -- passing driver information as parameter

# switching focus from driver to alert
driver.switch_to.frame(0)

source =driver.find_element(By.XPATH,"//div[@id='draggable']")
target = driver.find_element(By.XPATH,"//div[@id='droppable']")

print("opening page...perform drag and drop")
# using context click: right click method from the ActionChains class
action.drag_and_drop(source,target).perform()

print("drag N drop Done...")
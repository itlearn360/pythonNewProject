from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()


driver.get("https://training.qaonlinetraining.com/testPage.php")

driver.save_screenshot("Home.png")

driver.find_element(By.NAME,"name").send_keys("Ravi")
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()


driver.get("https://www.google.com/")
driver.switch_to.new_window()
driver.get("https://demo.itlearn360.com/")
number_tabs=len(driver.window_handles)
print(number_tabs)

tab_value=driver.window_handles
print(tab_value)

current_tab=driver.current_window_handle
print(current_tab)

driver.find_element(By.XPATH,'//*[@id="login-list"]/li[2]/a').click()

first_tab=driver.window_handles[0]

if current_tab != first_tab:
    driver.switch_to.window(first_tab)

driver.find_element(By.LINK_TEXT,'Gmail').click()
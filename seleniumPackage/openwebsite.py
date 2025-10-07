from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()


driver.get("https://www.google.com/")
driver.find_element(By.LINK_TEXT, "Gmail").click()

original_window = driver.current_window_handle

for window_handle in driver.window_handles:
    if window_handle != original_window:
        driver.switch_to.window(window_handle)
        break



    print("Title of new window: ", driver.title)



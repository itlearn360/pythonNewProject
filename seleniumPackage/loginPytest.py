from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def test1():
    driver=webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demo.itlearn360.com/")
    driver.implicitly_wait(10)
    driver.find_element(By.XPATH, '//*[@id="loginlabel"]')
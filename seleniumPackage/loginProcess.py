import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_login():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demo.itlearn360.com/")
    driver.implicitly_wait(10)
    driver.find_element(By.XPATH, '//*[@id="loginlabel"]')





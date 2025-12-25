from selenium import webdriver
from selenium.webdriver import EdgeOptions as Eopt
from selenium.webdriver.edge.service import Service
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait as WW
from selenium.webdriver.support import expected_conditions as EC
import time
def test1():
    optsEdge = Eopt()
    opts = optsEdge.add_argument(argument="--disable-gpu")
    opts = optsEdge.add_argument(argument="--start-maximized")
    fpath = os.path.join(os.getcwd(),"driver","msedgedriver.exe")
    filename = f"screenshot_{int(time.time())}.png"
    os.makedirs(os.path.join(os.getcwd(),"Screenshots"),exist_ok=True)
    scDir = os.path.join(os.getcwd(),"Screenshots",filename)
    serv = Service(executable_path=fpath)
    driver = webdriver.Edge(options=opts,service=serv)
    driver.get("https://practicetestautomation.com/practice-test-login/")
    driver.maximize_window()
    WW(driver,10).until(EC.presence_of_element_located((By.ID,"username")))
    driver.find_element(By.NAME,"username").send_keys("student")
    driver.find_element(By.NAME,"password").send_keys("Password123")
    driver.find_element(By.ID,"submit").click()
    WW(driver,15).until(EC.presence_of_element_located((By.CLASS_NAME,"post-title")))
    header = driver.find_element(By.CLASS_NAME,"post-title").text
    driver.save_screenshot(scDir)
    return header






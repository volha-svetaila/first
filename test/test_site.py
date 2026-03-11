from selenium.webdriver.chrome.options import Options
import time
from pages.homepage import HomePage
from pages.product import ProductPage

def test_open_s6(driver):
    homepage = HomePage(driver)
    homepage.open()
    homepage.click_glaxy_s6()
    product_page = ProductPage(driver)
    product_page.check_title_is("Samsung galaxy s6")


def test_two_monitors(driver):
    homepage = HomePage(driver)
    homepage.open()
    # driver.get("https://demoblaze.com/")
    homepage.click_monitor()
    # monitor_link = driver.find_element(By.CSS_SELECTOR, '''[onclick="byCat('monitor')"]''')
    # monitor_link.click()
    time.sleep(2) # bad practice
    homepage.check_product_count(2)
    # monitors = driver.find_elements(By.CSS_SELECTOR, ".card")
    # assert len(monitors) == 2

def test_macbook_air(driver):
    homepage = HomePage(driver)
    homepage.open()
    homepage.click_laptop()
    time.sleep(2)
    homepage.click_macbook_air()
    product_page = ProductPage(driver)
    product_page.check_title_is("MacBook air")
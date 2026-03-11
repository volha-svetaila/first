from selenium.webdriver.common.by import By

class HomePage:
    
    def __init__(self, driver):
        self.driver = driver
    
    def open(self):
        self.driver.get("https://demoblaze.com/")
        # self.driver.implicitly_wait(3)

    def click_glaxy_s6(self):
        galaxy_s6 = self.driver.find_element(By.XPATH, "//a[text()='Samsung galaxy s6']")
        galaxy_s6.click()

    def click_monitor(self):
        monitor_link = self.driver.find_element(By.CSS_SELECTOR, '''[onclick="byCat('monitor')"]''')
        monitor_link.click()

    def check_product_count(self, count):
        monitors = self.driver.find_elements(By.CSS_SELECTOR, ".card")
        assert len(monitors) == count

    def click_laptop(self):
        laptop_link = self.driver.find_element(By.CSS_SELECTOR, '''[onclick="byCat('notebook')"]''')
        laptop_link.click()

    def click_macbook_air(self):
        macbook_air = self.driver.find_element(By.XPATH, "//a[text()='MacBook air']")
        macbook_air.click()
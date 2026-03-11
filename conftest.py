from selenium import webdriver
import pytest
from selenium.webdriver.chrome.options import Options

@pytest.fixture()
def driver():  # open browser
    options = Options() # doesn't open browser if pytest in vscode
    options.add_argument("--headless") # plus need if test from git
    driver = webdriver.Chrome(options=options) # () - instead of options
    driver.maximize_window()
    driver.implicitly_wait(3)
    yield driver
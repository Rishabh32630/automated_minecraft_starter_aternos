from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import passw as ps

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.get("https://aternos.org/server/")

wait = WebDriverWait(driver, 20)

tb = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".username")))
tb2 = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".password")))

tb.clear()
tb.send_keys(ps.username)
tb2.clear()
tb2.send_keys(ps.password)

submit_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, ".btn.btn-main.login-button.join-left"))
)
submit_button.click()

# Wait for the server link to appear after login before clicking
server_select = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.servercard[title="riscorp2"]'))
)
server_select.click()
start_button= wait.until(EC.element_to_be_clickable(('btn.btn-success btn-huge server-action-start')))
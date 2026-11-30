### Python Automation Test

import time

from pywinauto import Application

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# -------------------------------------------------
# STEP 1: Connect to the native Windows application
# -------------------------------------------------

print("Connecting to Windows application...")

app = Application(backend="uia").connect(
    title_re=".*Application Name.*"
)

window = app.top_window()

# Verify that the application window is available
assert window.exists(), "Application window not found"

print("Native application connected successfully.")

# Display native window information
print("Application title:", window.window_text())


# -------------------------------------------------
# STEP 2: Make sure the WebView2 page is available
# -------------------------------------------------

print("Waiting for WebView2 to become available...")

time.sleep(3)

# In a real test, replace this with the native
# navigation action required by your application.


# -------------------------------------------------
# STEP 3: Attach Selenium to the WebView2 endpoint
# -------------------------------------------------

print("Connecting Selenium to WebView2...")

options = webdriver.EdgeOptions()

# Tell Edge WebDriver to attach to the existing
# WebView2 debugging endpoint.
options.use_webview = True
options.debugger_address = "localhost:9222"

driver = webdriver.Edge(options=options)

print("Selenium connected successfully.")


# -------------------------------------------------
# STEP 4: Extract text from the WebView
# -------------------------------------------------

wait = WebDriverWait(driver, 15)

page_title = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "page-title")
    )
)

print("WebView page title:", page_title.text)

welcome_message = driver.find_element(
    By.ID, "welcome-message"
)

print("Welcome message:", welcome_message.text)


# -------------------------------------------------
# STEP 5: Locate and click the HTML button
# -------------------------------------------------

create_button = wait.until(
    EC.element_to_be_clickable(
        (By.ID, "create-task")
    )
)

print("Create Task button found.")

create_button.click()

print("Create Task button clicked successfully.")


# -------------------------------------------------
# STEP 6: Verify the expected result
# -------------------------------------------------

task_status = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "task-status")
    )
)

assert task_status.text == "Task creation started!", (
    "Expected task status was not displayed."
)

print("WebView verification successful.")
print("Task status:", task_status.text)


# -------------------------------------------------
# STEP 7: Verify native Windows application
# -------------------------------------------------

assert window.exists(), (
    "Native application window is no longer available."
)

print("Native Windows application is still accessible.")


# -------------------------------------------------
# STEP 8: Close Selenium session
# -------------------------------------------------

# Detach from WebView2 without closing the host app.
driver.quit()

print("Test execution completed.")

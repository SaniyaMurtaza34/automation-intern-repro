# Debugging & Handling Common Test Failures in Pywinauto

## 1. Introduction

End-to-end (E2E) testing checks whether an application works correctly from the beginning to the end of a user journey.

For example, an automated test might:

1. Open the Focus Bear application.
2. Navigate to the Focusing tab.
3. Click the Add Task button.
4. Enter a task name.
5. Click the Create button.
6. Verify that the task was created successfully.

Sometimes an automated test fails even when the application is working correctly.
This can happen because the application takes longer to load, a UI element is not ready, or the automation script interacts with the wrong element.
Debugging means investigating the failure to understand what happened and why.
The goal is not only to make the test pass, but also to make it reliable, repeatable, and easy to maintain.

---

## 2. Common Reasons for E2E Test Failures

### 2.1 Timing Issues

A timing issue happens when the automation script performs an action before the application is ready.

For example:

1. The test clicks the Add Task button.
2. The application starts opening the task dialog.
3. The test immediately searches for the task input field.
4. The input field has not appeared yet.
5. The test fails.

The application may be working correctly, but the automation script is too fast.

**Solution:** Use explicit waits to wait for the required UI state.

### 2.2 Incorrect UI Locators

A locator tells the automation script which UI element to interact with.

For example:

```python
button = window.child_window(
    title="Add Task",
    control_type="Button"
)
```

If the button title or control type is incorrect, Pywinauto may not find it.
Sometimes the application UI changes, and the old locator no longer works.
**Solution:** Use Inspect.exe or Accessibility Insights to identify the correct UI properties.
Prefer stable properties such as `auto_id` and `control_type` when available.

### 2.3 Dynamic UI Elements

Some UI elements change depending on the application's state.

For example:

- A button becomes enabled after data is entered.
- A dialog appears after clicking another button.
- A dropdown displays different options.
- A loading indicator disappears after an operation finishes.

If the test does not handle these changes correctly, it may fail.

**Solution:** Wait for the specific condition required before continuing.

### 2.4 WebView Loading Delays

Some Windows applications use WebView2 or Chromium to display web-based content inside a native application window.
The native application window may open quickly, but the embedded web content may take longer to load.

For example:

1. Pywinauto detects the host window.
2. The WebView begins loading its content.
3. Selenium searches for a web button.
4. The button is not available yet.
5. Selenium raises an exception.

**Solution:** Wait for the web document or required web element to become available before interacting with it.

### 2.5 Application Bugs

Sometimes the test fails because the application itself has a defect.
For example, clicking the Create Task button may not create a task.
In this case, adding more waits or retries may not solve the problem.
**Solution:** Reproduce the issue manually, collect evidence, and report the defect if the behaviour is incorrect.

### 2.6 Test Data Problems

Tests can fail when they use data that already exists or when the required data is missing.
For example, a test tries to create a task with the same name every time, but the application does not allow duplicate tasks.
**Solution:** Use unique test data or reset the application state before each test.

### 2.7 Race Conditions

A race condition happens when one action has not finished before the next action begins.

For example:

1. The test clicks Save.
2. The application starts saving.
3. The test immediately checks whether the data was saved.
4. The save operation has not finished yet.

**Solution:** Wait for a clear completion condition, such as a success message or the saved data appearing.

---

## 3. How to Debug Failing Pywinauto Tests

Debugging should follow a clear process.

### Step 1: Read the Error Message

When a test fails, first read the error message and traceback.

Example:

```text
ElementNotFoundError:
No element found with the specified criteria.
```

This means Pywinauto could not find the requested UI element.

Another example:

```text
TimeoutError:
Timed out while waiting for the element.
```

This means the expected element or state did not become available within the timeout.
The error message helps identify where to start investigating.

### Step 2: Identify the Failed Test Step

Look at the traceback and find the exact line where the failure occurred.

For example:

```python
create_button.click()
```

If this line fails, investigate:

- Does the Create button exist?
- Is the button visible?
- Is the button enabled?
- Is the locator correct?
- Is a modal dialog blocking the button?
- Is the application still loading?

Do not immediately assume the locator is incorrect. Check the application's current state first.

### Step 3: Inspect the UI Elements

Use Inspect.exe or Accessibility Insights to inspect the application's UI.
These tools can help identify:

- Element names.
- Automation IDs.
- Control types.
- Parent windows.
- Whether elements are visible or enabled.

You can also use Pywinauto to print the available UI elements.

```python
window.print_control_identifiers()
```

This helps you understand how Pywinauto sees the application.

### Step 4: Reproduce the Failure

Run the test again and observe the application.
Check whether the failure happens:

- Every time.
- Only sometimes.
- After a specific action.
- When the application is slow.
- When a particular dialog is open.

Reproducing the failure helps determine whether it is a test issue, application issue, or environment issue.

### Step 5: Collect Evidence

Useful debugging evidence includes:

- Logs.
- Screenshots.
- Error messages.
- Test execution timestamps.
- Application version.
- Failed test steps.

This evidence helps explain what happened during the test.

---

## 4. Logging in Pywinauto

Logging means recording important information while a test is running.
Think of logs as a diary of the test execution.

They tell us:

- What action was performed.
- When it was performed.
- Whether it succeeded.
- What error occurred.

Python provides a built-in `logging` module.

### Example: Basic Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Starting the application")
logging.info("Opening the Focusing tab")
logging.info("Clicking the Add Task button")
logging.info("Verifying task creation")
```

Example output:

```text
2026-12-02 10:00:00 - INFO - Starting the application
2026-12-02 10:00:02 - INFO - Opening the Focusing tab
2026-12-02 10:00:03 - INFO - Clicking the Add Task button
2026-12-02 10:00:05 - INFO - Verifying task creation
```

This makes it easier to understand the order of test actions.

### Logging Errors

We can also record errors when a test fails.

```python
try:

    button.click()

    logging.info("Button clicked successfully")

except Exception:

    logging.exception("Failed to click the button")

    raise
```

`logging.exception()` records the error message and traceback.
The `raise` statement ensures that the test still fails instead of hiding the problem.

---

## 5. Taking Screenshots When Tests Fail

A screenshot shows what the application looked like when the failure occurred.
For example, a screenshot might reveal:

- A loading screen.
- An unexpected dialog.
- A disabled button.
- An error message.
- A window that did not open.
- A UI element in an unexpected location.

### Example: Taking a Screenshot

```python
from pathlib import Path

def save_screenshot(window, screenshot_name):

    screenshot_folder = Path("screenshots")

    screenshot_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    screenshot_path = (
        screenshot_folder / screenshot_name
    )

    image = window.capture_as_image()

    image.save(screenshot_path)

    return screenshot_path
```

Usage:

```python
save_screenshot(
    window,
    "task_creation_failure.png"
)
```

This creates a `screenshots` folder and saves the image inside it.

### Example: Screenshot on Failure

```python
import logging

def click_button_with_debug(button, window):

    try:

        button.click()

        logging.info("Button clicked successfully")

    except Exception:

        logging.exception("Button click failed")

        save_screenshot(
            window,
            "button_click_failure.png"
        )

        raise
```

This is useful because the screenshot is collected automatically when the interaction fails.

---

## 6. Using Explicit Waits to Handle Slow Elements

Explicit waits help the automation script wait for a specific UI condition.

For example:

```python
button.wait(
    "visible",
    timeout=10
)
```

This waits until the button becomes visible.

Another example:

```python
button.wait(
    "enabled",
    timeout=10
)
```

This waits until the button becomes enabled.

### Example: Waiting for a Dialog

```python
add_task_button.click()

task_dialog = window.child_window(
    title="Add Task",
    control_type="Window"
)

task_dialog.wait(
    "visible",
    timeout=10
)
```

The test waits for the dialog before continuing.
This is more reliable than immediately trying to interact with the dialog after clicking the button.

### Why Should I Avoid Too Many Fixed Sleeps?

Example:

```python
import time

time.sleep(10)
```

This always waits for ten seconds, even if the application is ready after one second.
Condition-based waits are generally better because they continue as soon as the required condition is satisfied.

---

## 7. How to Determine Whether a Test Is Flaky

A flaky test is a test that sometimes passes and sometimes fails without a relevant change to the application or test code.

For example:

| Run | Result |
|---|---|
| 1 | Passed |
| 2 | Passed |
| 3 | Failed |
| 4 | Passed |
| 5 | Failed |

This indicates that the test may be flaky.

### How to Investigate a Flaky Test

1. Run the test several times.
2. Record the results.
3. Check whether the failure happens at the same step.
4. Review logs and screenshots.
5. Check application loading times.
6. Look for unexpected dialogs or UI changes.
7. Investigate whether the test depends on previous test data.
8. Identify the root cause and fix it.

A test that passes after being rerun is not automatically fixed.

The reason for the original failure should still be investigated.

### Example: Running a Test Multiple Times

```python
import subprocess

for run in range(1, 6):

    print(f"Test run {run}/5")

    result = subprocess.run(
        ["pytest", "test_task_creation.py", "-v"],
        check=False
    )

    if result.returncode == 0:

        print("Test passed")

    else:

        print("Test failed")
```

This runs the test five times and helps identify inconsistent behaviour.

---

## 8. Fixing a Flaky Test

Imagine a test that clicks the Add Task button and then enters a task name.
Sometimes it passes, and sometimes it fails because the task dialog has not opened yet.

### Before Fixing

```python
add_task_button.click()

task_name_field.set_edit_text(
    "Complete QA testing"
)
```

The test immediately tries to enter text.

If the dialog is still loading, the test may fail.

### After Fixing

```python
add_task_button.click()

task_name_field.wait(
    "visible",
    timeout=10
)

task_name_field.set_edit_text(
    "Complete QA testing"
)
```

Now the test waits for the input field to become visible before entering text.
This can fix timing-related failures.
However, if the input field never appears because the application has a real bug, the test should still fail.
The purpose of waiting is to handle normal application delays, not to hide defects.

---

## 9. Handling WebView Interactions with Pywinauto and Selenium

Some Windows applications contain embedded web content.
For example, an application may have:

- A native Windows window.
- Native buttons or menus.
- An embedded WebView2 browser.
- HTML buttons, text fields, and other web elements.

Pywinauto is useful for interacting with native Windows UI elements.
Selenium is useful for interacting with HTML elements inside a browser.
Using both tools can help automate applications that contain native and web-based UI components.

### What Is the Host Window?

The host window is the main Windows application window that contains the embedded WebView.
Pywinauto can interact with the host window.

For example:

```python
from pywinauto import Application

app = Application(
    backend="uia"
).connect(
    title_re=".*Focus Bear.*"
)

host_window = app.top_window()

host_window.wait(
    "visible",
    timeout=10
)
```

This connects to the application and waits for its main window to become visible.
The exact window title should be updated to match the real application.

### What Is DevTools?

DevTools is a debugging interface provided by Chromium-based browsers.
It allows automation tools to connect to a browser that has been started with remote debugging enabled.
Selenium can use a debugger address to connect to an existing Chromium browser session.

### Important WebView Note

An embedded WebView does not always expose a debugging endpoint automatically.
The application or WebView must be configured to allow remote debugging.
For WebView2, the developer may need to enable a DevTools port through the WebView2 configuration or environment.
Do not assume that every running Windows application can be attached to Selenium automatically.

---

## 10. Example: Attaching Selenium to an Existing Edge Session

This example demonstrates attaching Selenium to an existing Edge browser session that was started with remote debugging enabled.

### Step 1: Start Edge with Remote Debugging

Use a separate browser profile for testing.

Example Windows command:

```bash
msedge.exe --remote-debugging-port=9222 --user-data-dir="C:\temp\edge-debug"
```

This starts Edge with a debugging port.
The separate profile helps keep test activity isolated from your normal browser profile.

### Step 2: Install Selenium

```bash
pip install selenium
```

### Step 3: Attach Selenium to Edge

```python
from selenium import webdriver
from selenium.webdriver.edge.options import Options

options = Options()

options.debugger_address = "127.0.0.1:9222"

driver = webdriver.Edge(
    options=options
)
```

The `debugger_address` tells Selenium to connect to the existing browser session instead of starting a completely new browser.

### Step 4: Wait for a Web Element

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(
    driver,
    10
)

button = wait.until(
    EC.element_to_be_clickable(
        (By.ID, "create-task")
    )
)

button.click()
```

This waits until the web button is clickable before interacting with it.

The ID `"create-task"` is only an example. Replace it with the actual locator from the application's web UI.

### Step 5: Verify the Result

```python
success_message = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "task-created-message")
    )
)

assert success_message.is_displayed()
```

This verifies that the expected success message appears.

---

## 11. Combining Pywinauto and Selenium

The following example demonstrates the general approach.

Pywinauto handles the native host window, while Selenium handles the web content.

```python
from pywinauto import Application

from selenium import webdriver
from selenium.webdriver.edge.options import Options

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Connect to the native application
app = Application(
    backend="uia"
).connect(
    title_re=".*Focus Bear.*"
)

host_window = app.top_window()

host_window.wait(
    "visible",
    timeout=10
)


# Connect Selenium to the existing Edge session
options = Options()

options.debugger_address = "127.0.0.1:9222"

driver = webdriver.Edge(
    options=options
)


# Wait for the web content
wait = WebDriverWait(
    driver,
    10
)


# Find the web button
create_button = wait.until(
    EC.element_to_be_clickable(
        (By.ID, "create-task")
    )
)


# Click the web button
create_button.click()


# Verify the result
success_message = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "task-created-message")
    )
)

assert success_message.is_displayed()
```

### Explanation

The Pywinauto section connects to the native Windows application.
The Selenium section connects to the existing Edge debugging session.
Selenium then finds the HTML button and interacts with it.
Finally, the test verifies that the expected success message appears.
This approach is useful when some UI elements are native Windows controls and other elements are part of an embedded WebView.

**Important:** This example assumes the application's WebView exposes a compatible remote debugging endpoint. If the application does not expose one, the developer may need to enable it first.
Also, use a dedicated test profile and keep the debugging port restricted to localhost. Remote debugging can expose browser session data and should not be made publicly accessible.

---

## 12. Retry Logic for Temporary WebView Failures

Sometimes a WebView element is temporarily unavailable.
For example, the web content may still be loading.
Retry logic can help when the failure is temporary and recoverable.

### Example

```python
import time

from selenium.webdriver.common.by import By


def click_web_element_with_retry(
    driver,
    element_id,
    retries=3
):

    for attempt in range(retries):

        try:

            element = driver.find_element(
                By.ID,
                element_id
            )

            element.click()

            return True

        except Exception:

            if attempt == retries - 1:

                raise

            time.sleep(1)
```

This attempts to find and click the element up to three times.
However, this example is intentionally simple.
In a real test, it is better to use explicit waits and retry only the specific temporary failures that are expected.
Avoid retrying every exception because it can hide real application defects.

**Important:** Be careful when retrying clicks that create tasks, submit forms, or make payments. If the first click succeeded but the response was delayed, clicking again may perform the action twice. Verify the result before retrying a non-idempotent action.

---

## 13. Strategies to Improve Test Reliability

The following practices can help improve E2E test stability.

### 13.1 Use Reliable Locators

Use stable element properties such as automation IDs and control types.
Avoid relying on screen coordinates whenever possible.

### 13.2 Use Explicit Waits

Wait for the exact UI condition required before performing an action.
For example, wait for a button to become visible or enabled.

### 13.3 Keep Tests Independent

Each test should prepare its own test data and should not depend on another test running first.

### 13.4 Reset Application State

Close unnecessary windows and clean up test data when required.
This prevents one test from affecting another.

### 13.5 Use Logging and Screenshots

Collect evidence automatically when a test fails.
This helps identify the exact failure point.

### 13.6 Avoid Unnecessary Retries

Retries should handle temporary issues, not hide application bugs.

### 13.7 Run Tests Multiple Times

Repeated test execution helps identify inconsistent behaviour.

### 13.8 Use Consistent Test Environments

Keep the application version, browser version, configuration, and test data consistent where possible.

### 13.9 Investigate Root Causes

Fix the actual reason for a failure instead of simply increasing timeouts.

### 13.10 Review Flaky Tests Regularly

Track tests that fail intermittently and investigate them.
A flaky test should not be ignored just because it passes on the next run.

---

## 14. Reflection

### Q1. What are the most common reasons for E2E test failures?

The most common reasons for E2E test failures are timing issues, incorrect UI locators, dynamic UI elements, application bugs, test data problems, race conditions, and environment differences.
For example, an automated test may fail if it tries to click a button before the application has finished loading.
I learned that understanding the exact failure reason is important before making changes to the test.

### Q2. How do you determine if a test is flaky?

A test is considered flaky when it sometimes passes and sometimes fails without a relevant change to the application or test code.
To identify flaky tests, I can run the same test multiple times and record the results.
If the test produces inconsistent results, I can review the logs, screenshots, and failed test steps to investigate the cause.
I learned that rerunning a failed test is useful for identifying inconsistent behaviour, but it does not automatically fix the underlying problem.

### Q3. What strategies can you use to improve test reliability?

I can improve test reliability by using stable UI locators, explicit waits, reusable helper functions, independent test cases, and consistent test data.
I can also reset the application state before tests, collect logs and screenshots when failures occur, and use retry logic only for temporary issues.
Running tests multiple times helps identify flaky behaviour.
I learned that the best way to improve reliability is to investigate the root cause of failures and fix the actual problem.

### Q4. How can logging and screenshots help with debugging test failures?

Logging records the actions performed during test execution and helps identify the exact step where a failure occurred.
Screenshots show the application's UI at the time of failure.
For example, a screenshot may reveal that a dialog did not open, a button was disabled, or an unexpected error message appeared.
Using both logs and screenshots provides useful evidence for investigating failures and reporting application defects.
I learned that collecting evidence automatically makes debugging faster and more efficient.

---

## 15. Final Conclusion

This task helped me understand how to investigate and handle common E2E test failures in Pywinauto.
I learned how to use logs and screenshots to collect debugging evidence, how explicit waits help handle slow UI elements, and how repeated test execution can identify flaky behaviour.
I also learned how Pywinauto can interact with native Windows application windows while Selenium can automate web elements inside an embedded WebView when a compatible debugging endpoint is available.
By using reliable locators, appropriate waits, controlled retries, and proper debugging techniques, I can make automated tests more stable and easier to maintain.

**My main takeaway:** A reliable automated test should not only pass. It should also provide clear evidence when it fails and help me understand the reason behind the failure.
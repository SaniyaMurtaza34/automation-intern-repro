# Handling Flaky Tests & Improving Stability in Pywinauto

## 1. What Are Flaky Tests?

A flaky test is an automated test that sometimes passes and sometimes fails, even when the application code has not changed.

For example:

Imagine I have written an automated test that clicks the Login button.

- First run: The test passes.
- Second run: The test fails because the Login button has not appeared yet.
- Third run: The test passes again.

The application might be working correctly, but the test is trying to interact with an element before it is ready.

This is called a flaky test.

Flaky tests are a problem because they make it difficult to trust automated test results. They can also cause unnecessary failures in CI/CD pipelines.

The main goal is to make automated tests reliable, consistent, and repeatable.

---

## 2. Common Causes of Flaky Tests in Pywinauto

There are several reasons why automated tests become unstable.

### 2.1 Timing Issues

Sometimes an application takes longer to load a window, button, or input field.

If the automation script tries to click an element before it appears, the test may fail.

**Example:**

```python
app = Application().start("notepad.exe")

window = app.window(title="Untitled - Notepad")

window.wait("visible", timeout=10)

window.Edit.type_keys("Hello World")
```

Here, `wait("visible")` gives the window time to become visible before interacting with it.

### 2.2 Slow Application Response

An application may respond slowly because of:

- High CPU or memory usage.
- Background processes.
- Slow network connections.
- Heavy application loading.
- System performance issues.

For example, clicking a button might trigger a new window, but the window takes a few seconds to open.

If the test immediately searches for the new window, it might fail.

### 2.3 Unstable UI Elements

Sometimes UI elements change their properties or locations.

For example:

- A button's title changes.
- A window has a different title.
- An element appears in a different location.
- A dropdown takes longer to load its options.

If the automation script depends on an incorrect or changing property, it may not find the element.

### 2.4 Race Conditions

A race condition happens when two or more actions happen at unexpected times.

For example:

1. The test clicks the Save button.
2. The application starts saving.
3. The test immediately checks whether the data was saved.
4. The save operation has not finished yet.

The test fails because it checks the result too early.

### 2.5 Incorrect Element Identification

Sometimes automation scripts identify the wrong UI element.

This can happen when multiple buttons have the same name or when the script uses an unreliable locator.

Using reliable properties such as `auto_id`, `control_type`, and window titles can help avoid this problem.

### 2.6 Shared Test Data or Application State

Tests can also fail when multiple tests use the same data or depend on previous test results.

For example, one test creates a user, while another test tries to create the same user again.

The second test may fail because the data already exists.

**Solution:** Use independent test data and reset the application state when necessary.

---

## 3. What Are Implicit Waits?

An implicit wait means giving the application or UI element some time to become available before the automation script continues.

Think of it like waiting for a friend who is getting ready. Instead of leaving immediately, you wait for a reasonable amount of time.

In Pywinauto, we can use timing settings and methods such as `wait()` and `WaitUntilPasses()` to handle timing-related issues.

### Example: Waiting for a Window

```python
from pywinauto import Application

app = Application(backend="uia").start("notepad.exe")

window = app.window(title="Untitled - Notepad")

window.wait("visible", timeout=10)

window.Edit.type_keys("Hello World")
```

**Explanation:**

- `Application()` connects to or starts the application.
- `window()` identifies the application window.
- `wait("visible")` waits until the window becomes visible.
- `timeout=10` means the script can wait up to 10 seconds.
- `type_keys()` enters text into the editor.

This prevents the test from immediately interacting with a window that has not appeared yet.

### Example: Using WaitUntilPasses

`WaitUntilPasses()` repeatedly executes an operation until it succeeds or the timeout is reached.

```python
from pywinauto.timings import WaitUntilPasses

def find_window():
    return app.window(title="Untitled - Notepad").wrapper_object()

window = WaitUntilPasses(
    timeout=10,
    retry_interval=1,
    func=find_window
)

window.Edit.type_keys("Hello World")
```

**Explanation:**

- `timeout=10`: Wait for a maximum of 10 seconds.
- `retry_interval=1`: Try the operation every second.
- `func=find_window`: Run the function that searches for the window.

If the window is not available immediately, Pywinauto keeps trying until it succeeds or the timeout is reached.

**Important:** `WaitUntilPasses()` is a retry-based waiting mechanism. It is not exactly the same as a Selenium-style global implicit wait.

---

## 4. What Are Explicit Waits?

An explicit wait means waiting for a particular condition before performing the next action.

Instead of waiting for everything, we wait for exactly what we need.

For example:

- Wait until a window exists.
- Wait until a button becomes visible.
- Wait until a dialog appears.
- Wait until a specific text is displayed.

Pywinauto provides different conditions through its `wait()` method.

### 4.1 Wait Until an Element Exists

```python
button = window.child_window(
    title="Save",
    control_type="Button"
)

button.wait("exists", timeout=10)

button.click()
```

This waits until the Save button exists in the UI.

### 4.2 Wait Until an Element Is Visible

```python
button.wait("visible", timeout=10)

button.click()
```

This waits until the button becomes visible before clicking it.

### 4.3 Wait Until an Element Is Enabled

```python
button.wait("enabled", timeout=10)

button.click()
```

This waits until the button is enabled and ready to receive interaction.

### 4.4 Wait Until Text Appears

Sometimes we need to verify that a particular message appears after an action.

For example:

```python
from pywinauto.timings import WaitUntilPasses

def check_success_message():
    text = window.child_window(
        title="Saved successfully",
        control_type="Text"
    )

    text.wait("visible", timeout=2)

    return text.window_text()

message = WaitUntilPasses(
    timeout=10,
    retry_interval=1,
    func=check_success_message
)

assert message == "Saved successfully"
```

This repeatedly checks whether the success message is visible and verifies its text.

### Implicit Wait vs Explicit Wait

| Implicit Wait | Explicit Wait |
|---|---|
| Provides general timing flexibility. | Waits for a specific condition. |
| Useful when application loading takes time. | Useful when a particular element or state is required. |
| Can use application-level timing settings. | Uses conditions such as exists, visible, and enabled. |
| Helps reduce timing-related failures. | Gives more precise control over test execution. |

**My understanding:** Implicit waits are useful for general timing problems, while explicit waits are better when I need to verify a particular UI condition before continuing.

---

## 5. What Is Retry Logic?

Retry logic means trying an operation again if it fails temporarily.

For example, if a button is not ready on the first attempt, the test can try again after a short delay.

However, retries should be used carefully. They should not hide real application bugs.

### Example: Implementing Retry Logic

```python
import time

def click_with_retry(button, retries=3):
    for attempt in range(retries):
        try:
            button.wait("visible", timeout=5)
            button.wait("enabled", timeout=5)

            button.click()

            print("Button clicked successfully.")
            return True

        except Exception as error:
            print(f"Attempt {attempt + 1} failed: {error}")

            if attempt == retries - 1:
                raise

            time.sleep(1)

click_with_retry(button)
```

**Explanation:**

- `retries=3` allows up to three attempts.
- The script checks whether the button is visible and enabled.
- If clicking succeeds, the function returns `True`.
- If an attempt fails, the script waits one second.
- If all three attempts fail, the exception is raised.

This helps handle temporary timing issues without immediately failing the test.

### When Should Retry Logic Be Used?

Retry logic is useful when:

- The application responds slowly.
- A UI element appears after a short delay.
- Temporary resource or timing issues occur.
- An operation occasionally fails because of an unpredictable UI response.

### When Should Retry Logic Be Avoided?

Retry logic should not be used to hide actual application defects.

For example:

- A button is completely broken.
- The application crashes.
- The expected result is incorrect.
- The application consistently returns an error.
- The test has an incorrect locator.

If a test fails because of a real defect, repeatedly trying the same action does not solve the problem.

**Best practice:** Retry only temporary and recoverable failures. Always log the failure and investigate repeated retries.

---

## 6. How to Run Tests Multiple Times

Running tests multiple times helps identify whether a test is stable or flaky.

A test that passes once is not necessarily reliable.

For example:

- Run 1: Pass
- Run 2: Pass
- Run 3: Fail
- Run 4: Pass
- Run 5: Fail

This indicates that the test may have a stability problem.

### Example: Running Pytest Multiple Times

If the project uses Pytest, we can run the same test several times using a simple loop.

```python
import subprocess

for run in range(1, 6):
    print(f"\nRunning test: {run}/5")

    result = subprocess.run(
        ["pytest", "test_example.py", "-v"],
        check=False
    )

    if result.returncode == 0:
        print(f"Run {run}: PASSED")
    else:
        print(f"Run {run}: FAILED")
```

**Explanation:**

- `range(1, 6)` runs the test five times.
- `subprocess.run()` executes the Pytest command.
- `returncode == 0` means the test passed.
- A non-zero return code means the test failed.

This helps identify inconsistent test results.

### What Should I Check After Multiple Runs?

- Does the test pass every time?
- Does it fail only sometimes?
- Does the failure happen at the same step?
- Does the application take longer to respond during some runs?
- Are there any unexpected pop-ups or dialogs?
- Is the application state different between runs?

If a test fails randomly, investigate the reason instead of simply increasing the retry count.

---

## 7. Strategies to Prevent Flaky Tests in Large Test Suites

When a project has many automated tests, keeping them stable becomes even more important.

The following strategies can help:

### 7.1 Use Reliable Element Locators

Use stable properties such as:

- `auto_id`
- `control_type`
- Reliable window titles

Avoid relying only on screen coordinates because buttons and windows can move.

### 7.2 Use Appropriate Wait Conditions

Do not use fixed sleep statements everywhere.

Instead of:

```python
time.sleep(10)
button.click()
```

Prefer:

```python
button.wait("visible", timeout=10)
button.click()
```

The second approach continues as soon as the required condition is met.

### 7.3 Keep Tests Independent

Each test should be able to run independently.

One test should not depend on another test passing first.

For example, create the required test data before the test starts and clean it up afterward.

### 7.4 Reset Application State

Close unnecessary windows, remove temporary test data, and reset the application when required.

This prevents previous test executions from affecting future tests.

### 7.5 Avoid Unnecessary Retries

Do not automatically retry every failure.

Investigate the root cause and use retries only for temporary issues.

### 7.6 Use Logging and Screenshots

When a test fails, collect useful information.

For example:

- Error messages.
- Application logs.
- Screenshots.
- Failed test steps.
- Execution timestamps.

This makes debugging much easier.

### 7.7 Run Tests in a Consistent Environment

Use consistent application versions, test data, operating systems, and configurations.

Different environments can produce different results.

### 7.8 Review Flaky Tests Regularly

Track tests that fail intermittently and investigate them.

Do not ignore flaky tests just because they pass on the next run.

### 7.9 Use Page Object Model (POM)

Page Object Model helps organize automation code by separating UI locators and interactions from test logic.

This makes tests easier to maintain and reduces duplicated code.

---

## 8. Practical Example: A More Stable Pywinauto Test

Below is a simple example that combines waiting, reliable element identification, and verification.

```python
from pywinauto import Application

# Start Notepad
app = Application(backend="uia").start("notepad.exe")

# Identify the application window
window = app.window(title="Untitled - Notepad")

# Wait until the window becomes visible
window.wait("visible", timeout=10)

# Identify the text editor
editor = window.child_window(
    control_type="Edit"
)

# Wait until the editor exists and is visible
editor.wait("exists", timeout=10)
editor.wait("visible", timeout=10)

# Enter text
editor.set_edit_text("Hello, Pywinauto!")

# Verify the entered text
actual_text = editor.window_text()

assert actual_text == "Hello, Pywinauto!"

print("Test passed: Text entered successfully.")

# Close the application
app.kill()
```

**What does this test do?**

1. Opens Notepad.
2. Finds the Notepad window.
3. Waits until the window becomes visible.
4. Locates the text editor.
5. Waits until the editor is available.
6. Enters the text.
7. Checks whether the correct text was entered.
8. Prints a success message.
9. Closes the application.

This is more reliable than trying to interact with the application immediately after starting it.

---

## 9. Reflection and What I Learned

### Q1. What are the most common causes of flaky tests in Pywinauto?

The most common causes are timing issues, slow application responses, race conditions, unstable UI elements, incorrect element identification, and shared test data.

For example, if a test tries to click a button before it becomes visible, the test may fail even though the application is working correctly.

I learned that understanding why a test fails is more important than simply rerunning it.

### Q2. How do implicit waits help prevent timing-related test failures?

Implicit-style waiting gives the application enough time to load windows and UI elements before the automation script interacts with them.

Pywinauto provides timing settings and waiting mechanisms that help handle these situations.

For example, waiting for a window to become visible prevents the test from trying to interact with it too early.

This reduces failures caused by application loading delays.

### Q3. When should explicit waits be used instead of implicit waits?

Explicit waits should be used when I need to wait for a specific condition.

For example, I can wait until a button exists, becomes visible, or becomes enabled before clicking it.

They are particularly useful when an application has different loading times for different UI elements.

I learned that explicit waits provide more control because the test continues only when the required condition is satisfied.

### Q4. How does retry logic help with test stability, and when should it be avoided?

Retry logic allows an automation script to attempt an operation again when a temporary issue occurs.

For example, if a UI element is temporarily unavailable, the script can wait and try again.

However, retries should not hide real application defects or incorrect test logic.

If a button is broken or the expected result is incorrect, retrying will not fix the actual problem.

I learned that retries should be limited, logged, and used only when there is a reasonable chance that the failure is temporary.

### Q5. What strategies can prevent flaky tests in large test suites?

The best strategies include:

- Using reliable UI element locators.
- Applying appropriate implicit and explicit waits.
- Keeping tests independent.
- Using clean and separate test data.
- Resetting the application state.
- Avoiding unnecessary fixed sleep statements.
- Using retry logic carefully.
- Collecting logs and screenshots when tests fail.
- Running tests multiple times to identify inconsistent behaviour.
- Reviewing flaky tests and investigating their root causes.

I learned that test stability is not achieved by adding more waits or retries everywhere. It comes from writing well-structured tests, handling timing correctly, and investigating the actual reason behind failures.

---

## 10. Final Conclusion

This task helped me understand why automated tests sometimes pass and sometimes fail without any changes to the application.

I learned how Pywinauto handles timing issues using waiting methods, how explicit waits can verify specific UI conditions, and how retry logic can help recover from temporary failures.

I also understood the importance of running tests multiple times, using reliable element locators, keeping tests independent, and checking the root cause of failures.

**My main takeaway:** A good automated test should not only pass once. It should produce consistent and reliable results every time it runs.

Additional practical notes for your task
There are a few important technical points to remember when implementing this in your actual project.
1. Important Pywinauto waiting methods
Method	Purpose
wait("exists")	Wait until the element exists.
wait("visible")	Wait until the element is visible.
wait("enabled")	Wait until the element is enabled.
wait("ready")	Wait until the element is visible and enabled.
WaitUntilPasses()	Repeatedly execute a function until it succeeds or times out.

2. Important difference: sleep() vs wait()
Fixed sleep
time.sleep(10)button.click()



Less efficient
Always waits 10 seconds, even if the button is ready after 1 second.

Condition-based wait
button.wait("visible", timeout=10)button.click()



Preferred
Continues as soon as the button becomes visible, up to the timeout.

3. Commands to remember
# Run all tests
pytest -v

# Run a specific test
pytest test_example.py -v

# Run a specific test with more detailed output
pytest test_example.py -vv -s

# Run tests and generate a report
pytest --html=report.html


// The HTML report command requires the pytest-html package: pip install pytest-html
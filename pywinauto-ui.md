# Pywinauto UI Automation – Tasks and Reflection

## 1. Introduction

Pywinauto is a Python library used to automate Windows desktop applications. It allows us to interact with native Windows UI elements such as buttons, text boxes, dropdown menus, checkboxes, radio buttons, and dialog windows.

As a QA Engineer, I can use Pywinauto to automate repetitive manual testing activities, verify application behaviour, and ensure that different UI elements work as expected.

Pywinauto supports two main automation backends:

- **Win32:** Used mainly for traditional Windows applications and standard Windows controls.
- **UI Automation (UIA):** Used for modern Windows applications and applications that expose Microsoft UI Automation properties.

For modern Windows applications, I generally prefer the UIA backend because it provides additional information about UI elements, such as automation IDs, control types, and accessible names.

---

# 2. Practical Tasks

## Task 1: Use Inspect.exe or Accessibility Insights to Locate UI Elements

Before automating a Windows application, it is important to understand its UI structure and identify the elements that need to be tested.

Microsoft provides tools such as Inspect.exe and Accessibility Insights for Windows to inspect application controls.

These tools help us identify properties such as:

- Name: The visible or accessible name of an element.
- AutomationId: A unique identifier assigned to a UI element by the application.
- ControlType: The type of element, such as Button, Edit, ComboBox, or Window.
- ClassName: The Windows class name of the control.
- BoundingRectangle: The position and dimensions of an element on the screen.
- IsEnabled: Indicates whether the element is enabled.
- IsOffscreen: Indicates whether the element is currently visible on the screen.

### Steps to locate UI elements

1. Open the Windows application that needs to be tested.
2. Launch Inspect.exe or Accessibility Insights for Windows.
3. Select the element using the inspection tool.
4. Check its properties, including Name, AutomationId, and ControlType.
5. Identify the most reliable property for locating the element.
6. Use those properties in Pywinauto to interact with the element.

### Example

Suppose I want to locate a Login button in a Windows application.

The inspection tool might show:

```text
Name: Login
AutomationId: btnLogin
ControlType: Button
ClassName: Button
IsEnabled: True
```

I can use these properties to locate the button in Pywinauto:

```python
from pywinauto import Application

# Connect to the application
app = Application(backend="uia").connect(title="Login Application")

# Access the main window
window = app.window(title="Login Application")

# Locate the Login button using AutomationId
login_button = window.child_window(
    auto_id="btnLogin",
    control_type="Button"
)

# Click the button
login_button.click_input()
```

**My understanding:** Inspection tools make UI automation easier because they help me identify the correct element properties instead of guessing which controls to interact with.

---

## Task 2: Write a Test That Clicks a Button and Verifies the Result

One of the basic activities in UI automation is clicking a button and verifying that the expected action happens.

For example, when a user clicks the Login button, the application should display a successful login message or navigate to the dashboard.

### Example: Verify a button click

```python
from pywinauto import Application

# Connect to the application
app = Application(backend="uia").connect(
    title="Login Application"
)

# Access the application window
window = app.window(title="Login Application")

# Locate the Login button
login_button = window.child_window(
    auto_id="btnLogin",
    control_type="Button"
)

# Click the button
login_button.click_input()

# Verify the expected result
success_message = window.child_window(
    title="Login successful",
    control_type="Text"
)

assert success_message.exists(), "Login success message was not displayed"

print("Test Passed: Login button works correctly.")
```

### What this test verifies

1. The Login button exists.
2. The button can be clicked.
3. The application processes the click.
4. The expected success message appears.
5. The test passes if the expected result is displayed.

**QA perspective:** It is not enough to verify that a button can be clicked. I also need to verify the actual result of the action. This helps identify issues where a button is visible and clickable but does not perform its intended function.

---

## Task 3: Automate Typing into an Input Field and Checking the Entered Value

Another important part of UI automation is entering information into text fields and verifying that the application accepts the correct input.

For example, I can automate entering a username into a login form and then check whether the entered value matches the expected value.

### Example: Enter and verify a username

```python
from pywinauto import Application

# Connect to the application
app = Application(backend="uia").connect(
    title="Login Application"
)

# Access the main window
window = app.window(title="Login Application")

# Locate the username input field
username_field = window.child_window(
    auto_id="txtUsername",
    control_type="Edit"
)

# Enter username
expected_username = "testuser"

username_field.set_edit_text(expected_username)

# Retrieve the entered value
actual_username = username_field.get_value()

# Verify the entered value
assert actual_username == expected_username, (
    f"Expected: {expected_username}, but got: {actual_username}"
)

print("Test Passed: Username was entered correctly.")
```

### What this test verifies

1. The username field is available.
2. The application allows text input.
3. The expected username is entered.
4. The entered value matches the expected value.

### Additional test scenarios

I can also test different input scenarios:

- Enter valid text.
- Enter empty values.
- Enter special characters.
- Enter long text.
- Enter numbers where only text is expected.
- Check whether the application displays validation messages.

**QA perspective:** Input field testing is important because incorrect input handling can lead to validation issues, unexpected application behaviour, and poor user experience.

---

## Task 4: Handle Modal Dialogs and Dropdown Interactions

Windows applications frequently use modal dialogs and dropdown menus to collect information or confirm user actions.

Pywinauto allows us to interact with these elements and verify their behaviour.

### A. Handling Modal Dialogs

A modal dialog is a popup window that requires the user to interact with it before returning to the main application.

For example, when a user clicks Delete, the application might display a confirmation dialog asking whether they want to delete the selected item.

### Example: Handle a confirmation dialog

```python
from pywinauto import Application

# Connect to the application
app = Application(backend="uia").connect(
    title="My Application"
)

# Access the main window
window = app.window(title="My Application")

# Click the Delete button
delete_button = window.child_window(
    title="Delete",
    control_type="Button"
)

delete_button.click_input()

# Wait for the confirmation dialog
dialog = app.window(title="Confirm Delete")

dialog.wait("visible", timeout=10)

# Locate and click the Yes button
yes_button = dialog.child_window(
    title="Yes",
    control_type="Button"
)

yes_button.click_input()

print("Test Passed: Confirmation dialog handled successfully.")
```

### What this test verifies

1. Clicking Delete opens the confirmation dialog.
2. The confirmation dialog becomes visible.
3. The Yes button is available.
4. Clicking Yes performs the confirmation action.

I can also test the Cancel button to make sure the application does not delete the item when the user cancels the action.

### B. Handling Dropdown Menus

Dropdown menus allow users to select an option from a predefined list.

For example, a registration form might contain a dropdown for selecting a country.

### Example: Select an option from a dropdown

```python
from pywinauto import Application

# Connect to the application
app = Application(backend="uia").connect(
    title="Registration Application"
)

# Access the main window
window = app.window(title="Registration Application")

# Locate the country dropdown
country_dropdown = window.child_window(
    auto_id="cmbCountry",
    control_type="ComboBox"
)

# Select a country
country_dropdown.select("Australia")

# Verify the selected value
selected_country = country_dropdown.selected_text()

assert selected_country == "Australia", (
    f"Expected Australia, but got {selected_country}"
)

print("Test Passed: Country dropdown selection is correct.")
```

### Additional dropdown test scenarios

- Verify that the dropdown opens successfully.
- Check whether all expected options are available.
- Select the first and last options.
- Select an option from the middle of the list.
- Verify the selected value.
- Check how the application handles invalid or empty selections, if supported.

**QA perspective:** Testing modal dialogs and dropdowns helps ensure that users can complete important workflows without unexpected interruptions or incorrect selections.

---

# 3. Reflection

## Q1. How do you locate and interact with Windows UI elements in Pywinauto?

Pywinauto provides different methods for locating and interacting with Windows application controls.

First, I connect to the application using the Application class and select the required window. Then, I identify the UI element using its properties, such as AutomationId, Name, or ControlType.

Once the element is located, I can perform actions such as clicking buttons, entering text, selecting dropdown options, and retrieving values.

For example:

```python
from pywinauto import Application

# Connect to the application
app = Application(backend="uia").connect(
    title="My Application"
)

# Get the main window
window = app.window(title="My Application")

# Locate a button
button = window.child_window(
    auto_id="btnSubmit",
    control_type="Button"
)

# Click the button
button.click_input()
```

Some commonly used Pywinauto methods include:

| Method | Purpose |
|---|---|
| click_input() | Performs a mouse click on an element |
| click() | Invokes the control's click functionality |
| set_edit_text() | Enters text into an edit control |
| get_value() | Retrieves the value of an input control |
| select() | Selects an option from a dropdown |
| exists() | Checks whether an element exists |
| is_visible() | Checks whether an element is visible |
| is_enabled() | Checks whether an element is enabled |
| wait() | Waits for an element to reach a particular state |
| window_text() | Retrieves the window's text or title |

I prefer using element properties instead of relying on screen coordinates because property-based identification is generally more reliable and maintainable.

---

## Q2. What are the different ways to find elements (e.g., AutomationId, Name, ControlType)?

Pywinauto provides several ways to identify Windows UI elements.

The most common methods are:

### 1. AutomationId

AutomationId is an identifier assigned to a UI element by the application developer.

Example:

```python
button = window.child_window(
    auto_id="btnLogin"
)
```

**When to use it:** I prefer AutomationId when it is available and unique because it provides a more stable way to identify elements than their screen position or visible text.

### 2. Name

Name refers to the accessible name of an element. It is often the same as the visible text displayed to the user.

Example:

```python
button = window.child_window(
    title="Login",
    control_type="Button"
)
```

**When to use it:** I use Name when the element has a clear and unique label, such as Login, Submit, Cancel, or Save.

### 3. ControlType

ControlType identifies the type of UI element.

Examples include:

- Button
- Edit
- Text
- ComboBox
- CheckBox
- RadioButton
- List
- Window

Example:

```python
username_field = window.child_window(
    control_type="Edit"
)
```

**When to use it:** ControlType helps distinguish between different types of elements. I usually combine it with AutomationId or Name to make the locator more specific.

### 4. ClassName

ClassName identifies the underlying Windows control class.

Example:

```python
button = window.child_window(
    class_name="Button"
)
```

**When to use it:** This can be useful when working with traditional Windows controls, especially when AutomationId is unavailable.

### 5. Index

Index identifies an element based on its position among matching controls.

Example:

```python
buttons = window.children(
    control_type="Button"
)

first_button = buttons[0]
first_button.click_input()
```

**When to use it:** I use indexing only when necessary because the order of controls can change when the application UI is updated.

### My preferred locator strategy

My preferred order is:

1. AutomationId, when available and unique.
2. Name combined with ControlType.
3. ClassName combined with other properties.
4. Index or positional identification only as a last option.

Using reliable locators makes automated tests easier to maintain when the application UI changes.

---

## Q3. How would you handle UI elements that load dynamically?

In Windows applications, some UI elements do not appear immediately after performing an action. For example, clicking a button might trigger an API request, load information, or display a popup after a short delay.

If the automation script tries to interact with the element before it is available, the test may fail.

To handle this situation, I use explicit waits instead of depending on fixed sleep delays.

### Example: Wait for a dynamically loaded button

```python
from pywinauto import Application
from pywinauto.timings import TimeoutError

app = Application(backend="uia").connect(
    title="My Application"
)

window = app.window(title="My Application")

# Locate the dynamically loaded button
submit_button = window.child_window(
    auto_id="btnSubmit",
    control_type="Button"
)

try:
    # Wait until the button becomes visible and enabled
    submit_button.wait(
        "visible enabled",
        timeout=15
    )

    # Click the button
    submit_button.click_input()

    print("Test Passed: Dynamic button was loaded and clicked.")

except TimeoutError:
    print("Test Failed: Button did not become available.")
```

### Other approaches I can use

**1. Wait for visibility**

I can wait until the element becomes visible before interacting with it.

```python
element.wait("visible", timeout=10)
```

**2. Wait for an enabled state**

Sometimes an element is visible but disabled while the application is processing information.

```python
element.wait("enabled", timeout=10)
```

**3. Check whether the element exists**

```python
if element.exists(timeout=10):
    print("Element is available.")
else:
    print("Element was not found.")
```

**4. Refresh the UI element information**

When the application dynamically updates its controls, I can inspect the current UI tree again or recreate the element wrapper to locate the updated control.

**5. Use retry mechanisms carefully**

For temporary loading issues, I can implement controlled retries with a maximum timeout. However, I should avoid unlimited retries because they can hide actual application defects.

### Why I prefer explicit waits

Explicit waits make automation more reliable because they allow the application enough time to complete its operation without unnecessarily slowing down every test.

I would avoid using `time.sleep()` wherever possible because it waits for a fixed amount of time, even if the element is already available.

---

## Q4. What are common challenges when automating native Windows UI interactions?

While working with Pywinauto, I may face different challenges because Windows desktop applications can have different UI frameworks, control structures, and loading behaviours.

Some common challenges include:

### 1. Difficulty identifying UI elements

Sometimes elements do not expose useful AutomationIds or accessible names.

**Solution:** I can use Inspect.exe or Accessibility Insights to inspect the control properties and identify alternative locators such as Name, ControlType, and ClassName.

### 2. Dynamic UI elements

Some elements appear only after an action or take time to load.

**Solution:** I can use explicit waits, check element visibility, and verify that controls are enabled before interacting with them.

### 3. Different application backends

Traditional Windows applications and modern desktop applications may expose their controls differently.

**Solution:** I can choose the appropriate backend, such as Win32 or UIA, depending on the application's technology.

### 4. Modal dialogs and popup windows

Sometimes a popup or confirmation dialog blocks interaction with the main window.

**Solution:** I can identify the dialog as a separate window, wait until it appears, interact with its controls, and verify the expected result.

### 5. Unstable screen coordinates

Using fixed screen coordinates can cause failures when the screen resolution, window size, or element position changes.

**Solution:** I prefer locating elements through their properties instead of relying on mouse coordinates.

### 6. Application permissions and administrator access

Some applications run with administrator privileges, which can prevent automation scripts running with normal permissions from interacting with them.

**Solution:** I need to ensure that the automation script and application have compatible permission levels.

### 7. Timing and synchronization issues

Sometimes an application takes longer to respond because of background processing or network requests.

**Solution:** I use appropriate wait conditions and timeouts to synchronize the automation script with the application's behaviour.

### 8. Unresponsive or blocked application windows

An application may freeze or stop responding during automation.

**Solution:** I can monitor the application state, use appropriate timeouts, capture logs, and report the issue instead of allowing the test to hang indefinitely.

### 9. Inconsistent test environments

Different Windows versions, screen resolutions, application versions, and display settings may affect automation results.

**Solution:** I should maintain a consistent test environment and record the application version and system configuration when investigating failures.

---

# 4. Best Practices for Pywinauto Automation

Based on my understanding, the following practices can help me write reliable Windows UI automation scripts:

1. Use AutomationId whenever possible.
2. Prefer property-based locators instead of screen coordinates.
3. Use the correct backend (UIA or Win32).
4. Add explicit waits for dynamic elements.
5. Verify the result after every important action.
6. Handle exceptions and timeouts properly.
7. Keep test scripts reusable and maintainable.
8. Use meaningful variable and test names.
9. Capture logs and screenshots when tests fail.
10. Keep test data separate from automation logic.
11. Test both positive and negative scenarios.
12. Make sure the application is in the expected state before starting a test.

---

# 5. Conclusion and Learning Reflection

Working with Pywinauto has helped me understand how Windows desktop application automation works and how Python can be used to interact with native Windows UI elements.

I learned that identifying UI elements correctly is one of the most important parts of desktop automation. Tools such as Inspect.exe and Accessibility Insights help me understand the properties of controls, while Pywinauto allows me to use those properties to perform automated interactions.

I also learned how to automate common user activities, including clicking buttons, entering text, selecting dropdown options, and handling confirmation dialogs.

One important lesson is that successful automation is not just about performing actions. It is also about validating the expected application behaviour after each action.

As a QA Engineer, I can apply these techniques to reduce repetitive manual testing, improve regression test coverage, identify UI-related defects, and make desktop application testing more efficient.

My next step is to practise creating complete end-to-end test scenarios using Pywinauto, including positive and negative test cases, exception handling, and automated result verification.
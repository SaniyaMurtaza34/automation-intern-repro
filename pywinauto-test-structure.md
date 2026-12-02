# Structuring E2E Tests for Maintainability in Pywinauto

## 1. Introduction

End-to-end (E2E) testing is a type of testing that checks whether an application works correctly from the beginning to the end of a user journey.

For example, a user might:

1. Open the application.
2. Log in.
3. Navigate to the Focusing tab.
4. Start a focus session.
5. Create a task.
6. Verify that the task was created successfully.

An E2E test automates these steps and checks whether the application behaves as expected.
As the number of tests grows, it becomes important to organize the automation code properly.
If all the test steps, UI locators, waits, and verification logic are written in one large file, the code becomes difficult to understand and maintain.
The goal of maintainable E2E testing is to create test code that is:

- Easy to read.
- Easy to reuse.
- Easy to update.
- Easy to debug.
- Easy to expand when new features are added.

---

## 2. What Does Maintainable Test Code Mean?

Maintainable test code means code that is easy to understand and change without creating unnecessary problems.
Imagine having a large notebook with every instruction written on one page.
Finding one instruction would be difficult.
Now imagine dividing the notebook into smaller sections, such as login, navigation, and task management.
It becomes much easier to find and update information.
The same idea applies to automation testing.
Instead of putting everything into one test file, we organize the code into smaller files and reusable functions.

For example:

- Test files contain test scenarios.
- Page objects contain UI locators and interactions.
- Helper functions contain reusable actions.
- Fixtures prepare and clean up the test environment.
- Configuration files contain shared settings.

This structure helps keep the automation project organized as it grows.

---

## 3. Best Practices for Structuring E2E Test Files

### 3.1 Use a Clear Folder Structure

A well-organized folder structure helps developers and QA engineers find the correct files quickly.

Example:

```text
tests/
│
├── conftest.py
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── home_page.py
│   └── task_page.py
│
├── helpers/
│   ├── __init__.py
│   ├── login_helper.py
│   └── navigation_helper.py
│
├── test_login.py
├── test_navigation.py
└── test_task_creation.py
```

### Explanation

**pages/**

Contains Page Object Model classes.
Each page object represents a screen, window, or major section of the application.
For example, `login_page.py` contains the login screen's locators and actions.

**helpers/**

Contains reusable functions that are used across multiple tests.
For example, a login helper can perform the common login steps.

**test files**

Contain the actual test scenarios and verification logic.
For example, `test_task_creation.py` checks whether a task can be created successfully.

**conftest.py**

Contains shared Pytest fixtures that prepare the application or test environment.
This structure makes the project easier to navigate and maintain.

### 3.2 Use Descriptive File and Function Names

File names and function names should clearly explain their purpose.

Good examples:

```python
test_login.py
test_task_creation.py
test_focus_session.py
```

Good test function names:

```python
def test_user_can_login():
    pass


def test_user_can_create_task():
    pass


def test_focus_session_starts_successfully():
    pass
```

Avoid unclear names such as:

```python
def test_1():
    pass


def test_button():
    pass
```

A descriptive name helps anyone reading the test understand what is being tested.

### 3.3 Keep Tests Small and Focused

Each test should have one main purpose.

For example, a task creation test should focus on creating a task and verifying the result.

It should not also test login, navigation, profile settings, and logout unless those actions are necessary for the test scenario.

A focused test is easier to understand and debug.

### 3.4 Follow the Arrange, Act, Assert Pattern

A common way to structure test cases is the Arrange, Act, Assert pattern.

**Arrange:** Prepare the test environment.

**Act:** Perform the action being tested.

**Assert:** Verify the expected result.

Example:

```python
def test_user_can_create_task(task_page):

    # Arrange
    task_name = "Complete QA testing"

    # Act
    task_page.create_task(task_name)

    # Assert
    assert task_page.task_exists(task_name)
```

This structure makes the test easy to follow.
When someone reads the test, they can quickly understand what is being prepared, what action is performed, and what result is expected.

---

## 4. What Is the Page Object Model (POM)?

The Page Object Model is a design pattern used in test automation.
It separates the UI interactions from the test logic.

In simple words:

- The test says what it wants to do.
- The page object knows how to do it.

For example, the test might say:

```python
login_page.login("test_user", "test_password")
```

The login page object handles the actual steps:

1. Find the username field.
2. Enter the username.
3. Find the password field.
4. Enter the password.
5. Find the login button.
6. Click the login button.

The test does not need to know all these details.

### Without Page Object Model

```python
def test_login(app):

    login_window = app.window(title="Login")

    username = login_window.child_window(
        auto_id="username",
        control_type="Edit"
    )

    password = login_window.child_window(
        auto_id="password",
        control_type="Edit"
    )

    login_button = login_window.child_window(
        title="Login",
        control_type="Button"
    )

    username.set_edit_text("test_user")
    password.set_edit_text("test_password")

    login_button.click()

    home_window = app.window(title="Home")

    home_window.wait("visible", timeout=10)

    assert home_window.is_visible()
```

This test contains both the test logic and all the UI interaction details.
If the username field or login button changes, the test may need to be updated.
If several tests use the same login steps, the same code may be repeated many times.

### With Page Object Model

The test becomes much simpler:

```python
def test_login(login_page):

    login_page.login(
        "test_user",
        "test_password"
    )

    assert login_page.login_successful()
```

The login page object contains the UI details.
This separation makes the test easier to read and maintain.

---

## 5. Implementing Page Object Model in Pywinauto

Pywinauto can be used to create page objects for Windows applications.
A page object is usually a Python class.
The class contains:

- UI locators.
- Methods for interacting with UI elements.
- Methods for retrieving information from the UI.

### Example: Login Page Object

Create a file called:

`pages/login_page.py`

```python
from pywinauto.timings import WaitUntilPasses


class LoginPage:

    def __init__(self, app):
        self.app = app

        self.window = app.window(
            title="Login"
        )

        self.window.wait(
            "visible",
            timeout=10
        )

    def enter_username(self, username):

        username_field = self.window.child_window(
            auto_id="username",
            control_type="Edit"
        )

        username_field.wait(
            "visible",
            timeout=10
        )

        username_field.set_edit_text(username)

    def enter_password(self, password):

        password_field = self.window.child_window(
            auto_id="password",
            control_type="Edit"
        )

        password_field.wait(
            "visible",
            timeout=10
        )

        password_field.set_edit_text(password)

    def click_login(self):

        login_button = self.window.child_window(
            title="Login",
            control_type="Button"
        )

        login_button.wait(
            "enabled",
            timeout=10
        )

        login_button.click()

    def login(self, username, password):

        self.enter_username(username)

        self.enter_password(password)

        self.click_login()
```

### Explanation

The `LoginPage` class represents the login window.
The `__init__()` method runs when the page object is created.
It stores the application reference and identifies the login window.
The `enter_username()` method finds the username field and enters the username.
The `enter_password()` method finds the password field and enters the password.
The `click_login()` method finds the Login button and clicks it.
The `login()` method combines all the login steps into one reusable action.
Now any test can use the same login method.

**Important:** The `auto_id` and window title values in this example are placeholders. They must match the actual UI elements in the application. Use Inspect.exe or Accessibility Insights to identify the correct properties.

---

## 6. Reusable Helper Functions

A helper function is a small function that performs an action that may be needed in several tests.

For example:

- Logging in.
- Opening a particular tab.
- Navigating to a settings screen.
- Creating test data.
- Closing a dialog.

Instead of copying the same steps into multiple tests, we can create one reusable function.

### Example: Login Helper

Create:

`helpers/login_helper.py`

```python
from pages.login_page import LoginPage


def login_as_user(app, username, password):

    login_page = LoginPage(app)

    login_page.login(
        username,
        password
    )

    return login_page
```

Now the helper can be used in different test files.

Example:

```python
def test_user_can_open_settings(app):

    login_as_user(
        app,
        "test_user",
        "test_password"
    )

    # Continue with settings test
```

Another test can reuse the same helper:

```python
def test_user_can_start_focus_session(app):

    login_as_user(
        app,
        "test_user",
        "test_password"
    )

    # Continue with focus session test
```

The login steps are written once and reused.

### Why Are Helpers Useful?

Helpers reduce duplicated code.
If the login process changes, I only need to update the login page object or helper instead of changing every test.
They also make test cases shorter and easier to understand.

---

## 7. Navigation Helper Example

Navigation actions are also commonly repeated in E2E tests.
For example, several tests may need to open the Focusing tab.

Create:

`helpers/navigation_helper.py`

```python
def open_focusing_tab(home_page):

    home_page.open_focusing_tab()
```

The actual UI interaction can be implemented inside the Home Page Object.

Example:

```python
class HomePage:

    def __init__(self, app):

        self.app = app

        self.window = app.window(
            title="Focus Bear"
        )

    def open_focusing_tab(self):

        focusing_tab = self.window.child_window(
            title="Focusing",
            control_type="TabItem"
        )

        focusing_tab.wait(
            "visible",
            timeout=10
        )

        focusing_tab.click()
```

Now tests can use:

```python
def test_focusing_tab_opens(home_page):

    open_focusing_tab(home_page)

    assert home_page.focusing_tab_is_visible()
```

This makes the test more readable because it describes the user's action instead of repeating low-level UI operations.

---

## 8. Refactoring an Existing Test

Refactoring means improving the structure of existing code without changing its intended behaviour.

For example, imagine an existing test that creates a task.

### Before Refactoring

```python
def test_create_task(app):

    window = app.window(
        title="Focus Bear"
    )

    focusing_tab = window.child_window(
        title="Focusing",
        control_type="TabItem"
    )

    focusing_tab.click()

    add_task_button = window.child_window(
        title="Add Task",
        control_type="Button"
    )

    add_task_button.click()

    task_name_field = window.child_window(
        title="Task name",
        control_type="Edit"
    )

    task_name_field.set_edit_text(
        "Complete QA testing"
    )

    create_button = window.child_window(
        title="Create",
        control_type="Button"
    )

    create_button.click()

    assert window.child_window(
        title="Complete QA testing"
    ).exists()
```

### Problems With This Test

The test contains many UI details.
It is difficult to understand the main purpose of the test.
The same navigation and task creation steps may be repeated in other tests.
If a button name changes, several tests may need to be updated.

### After Refactoring

The test becomes:

```python
def test_create_task(task_page):

    task_name = "Complete QA testing"

    task_page.create_task(task_name)

    assert task_page.task_exists(task_name)
```

The UI interaction details are moved into the Task Page Object.

### Task Page Object

Create:

`pages/task_page.py`

```python
class TaskPage:

    def __init__(self, app):

        self.app = app

        self.window = app.window(
            title="Focus Bear"
        )

    def open_add_task_dialog(self):

        add_task_button = self.window.child_window(
            title="Add Task",
            control_type="Button"
        )

        add_task_button.wait(
            "visible",
            timeout=10
        )

        add_task_button.click()

    def enter_task_name(self, task_name):

        task_name_field = self.window.child_window(
            title="Task name",
            control_type="Edit"
        )

        task_name_field.wait(
            "visible",
            timeout=10
        )

        task_name_field.set_edit_text(
            task_name
        )

    def click_create_task(self):

        create_button = self.window.child_window(
            title="Create",
            control_type="Button"
        )

        create_button.wait(
            "enabled",
            timeout=10
        )

        create_button.click()

    def create_task(self, task_name):

        self.open_add_task_dialog()

        self.enter_task_name(task_name)

        self.click_create_task()

    def task_exists(self, task_name):

        task = self.window.child_window(
            title=task_name
        )

        return task.exists()
```

This is an example of how a test can be refactored using POM.
The test focuses on the expected behaviour, while the page object handles the UI interactions.
The exact locators should be updated based on the real application UI.

---

## 9. Using Pytest Fixtures

Pytest fixtures help prepare the test environment before a test runs.

For example, a fixture can:

- Start the application.
- Connect to the application.
- Create a page object.
- Provide test data.
- Close the application after the test.

Fixtures reduce repeated setup and cleanup code.

### Example: Application Fixture

Create:

`conftest.py`

```python
import pytest

from pywinauto import Application


@pytest.fixture
def app():

    application = Application(
        backend="uia"
    ).start("notepad.exe")

    yield application

    application.kill()
```

### Explanation

The fixture starts Notepad before the test runs.
The `yield` statement provides the application to the test.
After the test finishes, the cleanup code runs and closes the application.
This helps keep the test environment clean.

### Example: Page Object Fixture

```python
import pytest

from pages.task_page import TaskPage


@pytest.fixture
def task_page(app):

    return TaskPage(app)
```

Now the test can simply request `task_page`.

Pytest automatically creates the page object and provides it to the test.

Example:

```python
def test_create_task(task_page):

    task_name = "Complete QA testing"

    task_page.create_task(task_name)

    assert task_page.task_exists(task_name)
```

This keeps setup code out of the test itself.

---

## 10. Important POM Best Practices

### 10.1 Keep Assertions in Test Files

Page objects should generally perform UI actions and return information.

Tests should verify whether the expected behaviour occurred.

For example:

```python
# Page object
def get_task_name(self):

    return self.task_name_field.window_text()
```

Test:

```python
def test_task_name_is_correct(task_page):

    task_page.create_task(
        "Complete QA testing"
    )

    assert task_page.get_task_name() == "Complete QA testing"
```

This separation allows the same page object to be used for different test scenarios.

### 10.2 Use Meaningful Method Names

Good method names:

```python
login()
open_focusing_tab()
create_task()
start_focus_session()
```

Avoid unclear method names:

```python
click()
do_action()
run()
```

A good method name explains what the action does.

### 10.3 Avoid Large Page Object Classes

Do not put every application screen into one large class.
For example, avoid creating one class that handles login, settings, task management, focus sessions, and reports.
Instead, create separate classes for different screens or major UI sections.

This makes each class easier to maintain.

### 10.4 Avoid Duplicating Locators

If the same UI element is used in several methods, define it in one place where practical.

For example:

```python
class HomePage:

    def __init__(self, app):

        self.window = app.window(
            title="Focus Bear"
        )

    @property
    def focusing_tab(self):

        return self.window.child_window(
            title="Focusing",
            control_type="TabItem"
        )
```

Now different methods can reuse the same locator.
If the locator changes, it can be updated in one place.

### 10.5 Keep Tests Independent

Each test should be able to run by itself.
A test should not depend on another test creating a task or opening a window first.
Use fixtures and test setup to prepare the required state.
This makes tests more reliable and easier to debug.

---

## 11. How a Well-Structured Test Suite Improves Debugging

A well-structured test suite helps identify problems faster.
For example, if a test fails while opening the Focusing tab, I can investigate the navigation page object.
If a test fails while creating a task, I can investigate the task page object.
I do not need to search through a large test file containing unrelated UI interactions.
A good structure also helps identify the root cause of failures.

For example:

- Locator issue: Check the page object.
- Navigation issue: Check the navigation helper or page object.
- Application startup issue: Check the fixture.
- Incorrect expected result: Check the test assertion.
- Test data issue: Check the test setup.

This separation makes debugging more efficient.

---

## 12. Reflection

### Q1. What are the key principles of maintainable E2E test code?

The key principles of maintainable E2E test code are clear structure, reusable functions, meaningful naming, separation of concerns, and independent test cases.
Tests should be small and focused on one main behaviour.
UI locators and interactions should be separated from the test logic using the Page Object Model.
Common actions such as login and navigation should be moved into reusable helpers.
The test suite should also use proper setup and cleanup methods to keep the test environment consistent.
I learned that maintainable test code should be easy for another QA engineer or developer to understand without needing to investigate every line of code.

### Q2. How does the Page Object Model improve test readability?

The Page Object Model improves readability by separating UI interactions from test scenarios.
Instead of writing many low-level actions such as finding buttons, entering text, and clicking elements directly inside a test, I can use meaningful methods such as `login()` or `create_task()`.
This makes the test easier to understand because it describes the user's journey rather than the technical details of the UI.
POM also reduces duplicated code and makes UI changes easier to maintain.
If a locator changes, I can update the corresponding page object instead of modifying multiple tests.

### Q3. Why should repetitive actions like login steps be moved to reusable helpers?

Repetitive actions should be moved into reusable helpers because they are commonly used across multiple test cases.
For example, several tests may require the user to log in before performing another action.
If the login steps are copied into every test, the same code is repeated many times.
This makes the test suite harder to maintain.
By creating a reusable login helper or login page object, I can write the login steps once and use them in different tests.
This reduces code duplication, improves consistency, and makes future changes easier.

### Q4. How can a well-structured test suite speed up debugging and test writing?

A well-structured test suite makes debugging faster because the code is divided into smaller and clearly defined parts.
When a test fails, I can identify whether the issue is related to a page object, helper function, fixture, test data, or assertion.
It also makes writing new tests faster because existing page objects and helper functions can be reused.
For example, if I already have a login page object and a navigation helper, I can use them to create new test scenarios without rewriting the same steps.
This allows me to focus more on testing new functionality and less on repeating existing automation code.

---

## 13. Final Conclusion

This task helped me understand the importance of organizing E2E automation code properly.
I learned how to structure test files, create reusable helper functions, implement the Page Object Model, and refactor existing tests to improve maintainability.
I also learned that separating test logic from UI interactions makes automated tests easier to read, debug, and expand.
By using clear naming, reusable methods, independent tests, and proper fixtures, I can build a more scalable and maintainable Pywinauto test suite.

**My main takeaway:** A good E2E test should clearly explain what is being tested, while reusable page objects and helper functions handle the details of how the application is used.
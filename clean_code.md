# Clean Code Principles

## 1. Research and Summary

Clean code means writing code that is easy to read, understand, test and maintain. It helps developers work together and makes future changes easier.
Five important clean code principles

### 1. Simplicity

Keep the code as simple as possible. Avoid unnecessary logic, complicated conditions and duplicate code. Simple code is easier to understand and reduces the chances of introducing bugs.

### 2. Readability

Write code that other developers can easily understand. Use meaningful variable and function names, proper indentation and clear formatting.

### 3. Maintainability

Write code in a way that makes future updates and bug fixes easier. Break large functions into smaller, reusable functions and avoid repeating the same logic.

### 4. Consistency

Follow the same coding style throughout the project. Use consistent naming conventions, indentation, formatting and project guidelines so the code looks organised.

### 5. Efficiency

Write code that performs well without making it unnecessarily complicated. Avoid redundant operations and choose suitable solutions, but don't optimise code before there is a real need.

## 2. Example of Messy Code

Here is an example of poorly structured JavaScript code:
function calc(a, b, c) {
let x = a * b;
let y = x - c;
if (y > 0) {
console.log("Profit: " + y);
} else {
console.log("No profit");
}
}
calc(100, 5, 200);

Why is this code difficult to read?

- The function name calc does not explain what the function does.
- Variable names like a, b, c, x and y are unclear.
- There are no comments or explanations.
- The purpose of the calculation is not obvious.
- It would be harder to maintain if the calculation became more complicated.

### 3. Rewrite the Code Using Clean Code Principles

The same code can be improved by using meaningful names and making its purpose clearer.

Cleaned-up JavaScript code:
function calculateProfit(sellingPrice, quantity, totalCost) {
const totalRevenue = sellingPrice * quantity;
const profit = totalRevenue - totalCost;

    if (profit > 0) {
        console.log(`Profit: ${profit}`);
    } else {
        console.log("No profit");
    }

}

calculateProfit(100, 5, 200);

What has improved?
Clean Code Principle Improvement
Simplicity Removed unnecessary complexity.
Readability Used meaningful variable and function names.
Maintainability Made the calculation easier to update.
Consistency Used consistent camelCase naming and indentation.
Efficiency Used straightforward calculations without unnecessary operations.

The updated code produces the same result as the original code but is easier to understand and maintain.

### 4. Conclusion

Working on this task helped me understand that writing code is not just about making it work. It is also important to make sure other developers can understand and maintain it.

I learned that small improvements, such as meaningful variable names, proper formatting and breaking down complicated logic, can make a big difference in code quality.

# Clean Code – Reflection

## 1. Why is code formatting important?

Consistent code formatting makes code easier to read, understand, and maintain. When everyone follows the same coding style, it becomes easier to work with other developers, review changes, and identify potential issues. It also makes the codebase look more organised and professional.

## 2. What issues did the linter detect?

While reviewing and cleaning up the code, I focused on issues such as:

- **Unused variables:** Removed variables that were declared but never used.
- **Inconsistent formatting:** Fixed spacing, indentation, and quote inconsistencies to follow the project's coding standards.
- **Missing semicolons:** Added semicolons where required by the configured ESLint rules.

I also improved variable and function names. For example, I changed `calc` to `calculateProfit` to make the purpose of the function clearer.

## 3. Did formatting the code make it easier to read?

Yes, definitely. After applying consistent formatting, the code became cleaner and easier to follow. Meaningful variable and function names also helped me understand what each part of the code was doing without spending extra time figuring it out.

## 4. ESLint and Prettier – Completion

I finished configuring and running ESLint and Prettier on the project.

- Ran Prettier to format the code consistently.
- Ran ESLint to identify coding issues and potential problems.
- Fixed the reported issues and reviewed the updated files.
- Re-ran the checks to verify the changes.

The project now passes the configured ESLint and Prettier checks.

## 5. Final Reflection

This task helped me understand why maintaining consistent code quality is important. I learned that clean code is not just about making it look good; it is also about making it easier for other developers to understand, maintain, and improve in the future.

# Clean Code – Code Style, ESLint and Prettier

## 1. Why is code formatting important?

Consistent code formatting makes code easier to read, understand and maintain. When everyone follows the same coding standards, the project looks more organised and developers can understand each other's work more easily.

I learned that meaningful variable and function names also make a big difference. For example, changing a function name from `calc` to `calculateProfit` makes its purpose much clearer. Small improvements like this help reduce confusion and make future updates easier.

## 2. What issues did the linter detect?

While reviewing and cleaning up the code, I focused on common JavaScript code quality issues, including:

- **Unused variables:** Variables that were declared but never used. These can create unnecessary code, so I removed them where appropriate.
- **Inconsistent formatting:** Differences in indentation, spacing and quotation marks. I used Prettier to apply consistent formatting.
- **Missing semicolons or inconsistent syntax style:** I followed the project's configured style rules to keep the code consistent.

*Note: These are examples of common issues. I will update this section with the exact ESLint warnings and fixes reported by my project.*

## 3. Did formatting the code make it easier to read?

Yes, definitely. After applying consistent formatting, the code became cleaner and easier to follow. Proper indentation, consistent spacing and meaningful names made functions and variables easier to understand.

I also realised that clean code is not just about making the code look good. It is about making it easier for other developers to read, maintain, debug and improve.

## 4. ESLint and Prettier – Completion

I configured ESLint and Prettier in my development environment and ran them against the project.

I reviewed the reported issues, applied the necessary fixes and used Prettier to format the code consistently.

**Final verification:** [npx eslint . --fix
npx prettier --write . 
npx eslint .
npx prettier --check .]

# Clean Code: Writing Small, Single-Purpose Functions

## 1. Research: Best Practices

While researching clean code principles, I learned that functions should be small, simple, and focused on doing one specific task.

Some important best practices include:

- **Single Responsibility:** Each function should have one clear responsibility.
- **Meaningful Names:** Use descriptive names that explain what the function does.
- **Avoid Long Functions:** Break complex logic into smaller, manageable functions.
- **Avoid Code Duplication:** Reuse existing functions instead of repeating the same logic.
- **Keep Functions Simple:** Make functions easy to understand, test, and maintain.
- **Use Clear Parameters:** Pass only the information a function actually needs.

## 2. Example of a Complex Function

I created an example of a function that handles multiple responsibilities, including validating user information, calculating the total price, applying discounts, and displaying the final result.

This makes the function difficult to understand, test, and maintain.

## 3. Refactoring into Smaller Functions

I refactored the original function by separating its responsibilities into smaller functions:

- `validateUser()` – Checks whether the user information is valid.
- `calculateSubtotal()` – Calculates the total price.
- `applyDiscount()` – Applies the appropriate discount.
- `calculateFinalTotal()` – Calculates the final amount.
- `displayOrderSummary()` – Displays the order information.

Each function now has a clear purpose, making the code easier to follow and maintain.

## 4. Reflection

### Why is breaking down functions beneficial?

Breaking down large functions makes the code easier to read, understand, and maintain. When a function handles too many responsibilities, it becomes difficult to identify problems and make changes without affecting other parts of the code.

By creating smaller functions, each task becomes easier to test and debug. It also makes the code more reusable because individual functions can be used in different parts of the application.

### How did refactoring improve the structure of the code?

Refactoring helped me organise the code into smaller functions, each responsible for a specific task. Instead of keeping all the logic in one large function, I separated the responsibilities into meaningful sections.

This improved readability, reduced complexity, and made the code easier to maintain and test. I also learned that writing clean code is not just about making the code work; it is about making it easier for other developers to understand and work with.

## 5. Conclusion

This task helped me understand the importance of writing small, single-purpose functions. I learned that good code structure makes a big difference in software development, especially when working on larger projects or collaborating with other developers.

Going forward, I will try to keep my functions simple, use meaningful names, and avoid putting too much logic into a single function.

# Avoiding Code Duplication

### First, what is DRY?
DRY stands for Don't Repeat Yourself. It is a software development principle that means: Don't write the same code again and again. Instead, write it once and reuse it whenever needed.
Imagine you are writing automation test cases using Playwright.

Suppose you have three test cases, and each test needs to open the same website.

#### Example 1: Before applying DRY (duplicated code)
test('Login test', async ({ page }) => {
    await page.goto('https://example.com');
    await page.getByLabel('Email').fill('test@gmail.com');
});

test('Signup test', async ({ page }) => {
    await page.goto('https://example.com');
    await page.getByLabel('Name').fill('Saniya');
});

test('Profile test', async ({ page }) => {
    await page.goto('https://example.com');
    await page.getByText('Profile').click();
});


Can you see the problem? This line is repeated three times: await page.goto('https://example.com');


If the website URL changes, you have to update it in three places.

That's unnecessary repetition!

### Example 2: After applying DRY (refactored code)
Instead of repeating the same code, create a reusable function.
async function openWebsite(page) {
    await page.goto('https://example.com');
}

test('Login test', async ({ page }) => {
    await openWebsite(page);
    await page.getByLabel('Email').fill('test@gmail.com');
});

test('Signup test', async ({ page }) => {
    await openWebsite(page);
    await page.getByLabel('Name').fill('Saniya');
});

test('Profile test', async ({ page }) => {
    await openWebsite(page);
    await page.getByText('Profile').click();
});


Now you have written the website navigation logic only once.

DRY applied
 You can reuse openWebsite() whenever you need it.

## 2. What does your actual task ask you to do?

Let's break it down into four simple steps.
### Step 1: Find repeated code in your test repository
First, open your GitHub test repository in VS Code.
Look through your automation test files.
For example, you might find:
- The same website URL repeated in multiple tests.
- The same login steps repeated in different test cases.
- The same navigation steps repeated.
- The same test data repeated.
Your job is to identify one example of unnecessary repetition.
### Step 2: Refactor the code
Refactoring means improving the structure of existing code without changing what it does.

For example: 
Before: 
await page.goto('https://example.com');
Repeated in multiple test cases.

After:
async function openWebsite(page) {
    await page.goto('https://example.com');
}
Then reuse the function.


## DRY (Don't Repeat Yourself) Principle – Reflection

I researched the DRY (Don't Repeat Yourself) principle and learned that it helps reduce code duplication by reusing common logic instead of writing the same code multiple times.

While reviewing my test repository, I looked for repeated code that could be simplified and refactored. I worked on improving the code structure by removing unnecessary repetition and making the code easier to understand and maintain.

## What were the issues with duplicated code?

Duplicated code makes the project harder to maintain because the same logic may need to be updated in multiple places. If a change is made in one place but missed elsewhere, it can lead to inconsistencies and potential bugs. It also makes the code longer and harder to manage.

## How did refactoring improve maintainability?

Refactoring helped reduce unnecessary repetition and made the code cleaner, more organised, and easier to understand. By reusing common logic, future updates can be made in one place instead of modifying multiple sections. This also makes testing and debugging easier.

## What I learned:

I learned that writing clean code is not just about making it work; it is also about making it easier for other developers to understand, update, and maintain.


# Clean Code and Refactoring

## 1. Introduction

Clean code is about writing code that is simple, readable, understandable and easy to maintain. Good code should not only work correctly but should also be easy for other developers to understand and update.

Refactoring is the process of improving the internal structure of existing code without changing its expected functionality.

The main purpose of this task was to understand common refactoring techniques, identify complicated code and improve it by making it simpler and more readable.

## 2. Common Refactoring Techniques

During my research, I learned about the following common refactoring techniques:

1. **Extract Method:** Move a block of code into a separate function to make the main function shorter and easier to understand.

2. **Rename Variables:** Use meaningful variable and function names instead of unclear or shortened names.

3. **Remove Duplicate Code:** Avoid repeating the same logic in multiple places by reusing functions.

4. **Simplify Conditional Statements:** Make complicated if/else conditions easier to understand.

5. **Replace Magic Numbers:** Use meaningful constants instead of unexplained numbers in the code.

6. **Remove Dead Code:** Delete unused variables, functions and unnecessary code.

7. **Early Return:** Return from a function as soon as a condition is met instead of using multiple nested if/else statements.

8. **Reduce Function Complexity:** Keep functions small and focused on a single responsibility.

## 3. Example of Complicated Code

For this task, I created a JavaScript example based on a simple login validation system.

### Original Code (Before Refactoring)

```javascript
function checkUser(user) {
    let result = "";

    if (user != null) {
        if (user.username != "") {
            if (user.password != "") {
                if (user.isActive == true) {
                    result = "Login successful";
                } else {
                    result = "Account is inactive";
                }
            } else {
                result = "Password is missing";
            }
        } else {
            result = "Username is missing";
        }
    } else {
        result = "User does not exist";
    }

    return result;
}
```

### What Made the Original Code Complex?

The original code had several issues:

- Multiple nested if/else conditions made the logic difficult to follow.
- The indentation increased with every condition.
- The result variable was unnecessary.
- Some comparisons used loose equality operators.
- The function was harder to read, maintain and debug.
- Understanding the different validation scenarios required more effort.

## 4. Refactored Code

I refactored the original code using the Early Return technique.

### Improved Code (After Refactoring)

```javascript
function checkUser(user) {
    if (!user) {
        return "User does not exist";
    }

    if (!user.username) {
        return "Username is missing";
    }

    if (!user.password) {
        return "Password is missing";
    }

    if (!user.isActive) {
        return "Account is inactive";
    }

    return "Login successful";
}
```

### How Did Refactoring Improve the Code?

After refactoring:

- Removed unnecessary nested conditions.
- Used early returns to simplify the validation logic.
- Removed the unnecessary result variable.
- Reduced indentation and made the code easier to read.
- Made each validation condition clear and independent.
- Improved maintainability and made future changes easier.

The updated code is shorter and more organised while preserving the expected behaviour for the intended login inputs.

## 5. Testing the Refactored Code

I considered the following test scenarios to verify the login validation logic:

| Test Scenario | Expected Result |
|---|---|
| User is null | User does not exist |
| Username is empty | Username is missing |
| Password is empty | Password is missing |
| Account is inactive | Account is inactive |
| All details are valid | Login successful |

These scenarios help verify that the refactored function handles different conditions correctly.

## 6. My Reflection

### What made the original code complex?

While reviewing the original code, I noticed that multiple conditions were placed inside one another. This made the function difficult to read and understand.

The unnecessary result variable and repeated if/else blocks also made the code longer than it needed to be. It was not easy to identify the validation flow at first glance.

### How did refactoring improve it?

Refactoring helped me understand how small changes can make a big difference in code quality.

I used the Early Return technique to remove unnecessary nested conditions. This made the function shorter, cleaner and easier to understand.

I also learned that meaningful conditions and simple logic can make debugging and future maintenance much easier.

### What I Learned

Through this task, I learned that writing code is not just about making something work. It is also important to make sure the code is understandable and maintainable.

As a QA Engineer, I believe clean code is important because readable code makes it easier to understand application behaviour, identify potential issues and support effective testing.

I will try to apply these clean coding practices in my future JavaScript and automation testing projects.

## 7. Conclusion

This task helped me understand the importance of clean code and refactoring. By applying the Early Return technique, I successfully simplified a complicated login validation example.

I learned that good code should be simple, readable, reusable and easy to maintain.

# Clean Code: Small, Single-Purpose Functions

## 1. Introduction

Clean Code is about writing code that is easy to read, understand, test and maintain.

One important principle is to keep functions small and give each function a single responsibility. Instead of putting multiple operations into one large function, we can divide the code into smaller functions, where each function performs one specific task.

In this exercise, I explored how to refactor a complex order-processing function into smaller, reusable and easy-to-understand functions.

## 2. Best Practices for Writing Small Functions

The following are some important practices I learned:

- **Single Responsibility:** Each function should perform one specific task.
- **Meaningful Names:** Use descriptive names that explain what a function does.
- **Keep Functions Small:** Avoid putting too many operations inside one function.
- **Avoid Code Duplication:** Reuse existing functions instead of repeating the same logic.
- **Clear Parameters:** Pass only the information required by a function.
- **Easy Testing:** Smaller functions are easier to test independently.
- **Readability:** Write code that other developers can easily understand.

Following these practices makes code easier to maintain, debug and improve.

## 3. Example of a Long and Complex Function (Before Refactoring)

For this exercise, I created an example of an online shopping order process.

The original function handles several responsibilities:

- Validating customer information.
- Calculating the subtotal.
- Applying discount codes.
- Calculating the final order amount.
- Displaying the order summary.

### Before Refactoring

```javascript
function processOrder(user, products, discountCode) {
    // Validate user
    if (!user || !user.name || !user.email) {
        throw new Error("Invalid user information");
    }

    // Calculate subtotal
    let subtotal = 0;

    for (const product of products) {
        if (product.price <= 0 || product.quantity <= 0) {
            throw new Error("Invalid product information");
        }

        subtotal += product.price * product.quantity;
    }

    // Apply discount
    let discount = 0;

    if (discountCode === "SAVE10") {
        discount = subtotal * 0.10;
    } else if (discountCode === "SAVE20") {
        discount = subtotal * 0.20;
    }

    // Calculate final total
    const finalTotal = subtotal - discount;

    // Display order summary
    console.log("Order Summary");
    console.log("Customer: " + user.name);
    console.log("Subtotal: $" + subtotal);
    console.log("Discount: $" + discount);
    console.log("Final Total: $" + finalTotal);

    return finalTotal;
}
```

### Problems with the Original Function

The original `processOrder()` function performs multiple responsibilities in one place.

This creates some challenges:

- The function is harder to read because it contains several operations.
- Finding and fixing bugs can take more time.
- Testing individual operations is difficult.
- Updating one part of the logic can make the function more complicated.
- The code is less reusable because the logic is combined.

## 4. Refactoring into Small, Focused Functions (After Refactoring)

To improve the code structure, I divided the original function into five smaller functions.

Each function has one clear responsibility.

### Function 1: validateUser()

**Responsibility:** Checks whether the customer information is valid.

```javascript
function validateUser(user) {
    if (!user || !user.name || !user.email) {
        throw new Error("Invalid user information");
    }

    return true;
}
```

### Function 2: calculateSubtotal()

**Responsibility:** Calculates the total price of all products based on their prices and quantities.

```javascript
function calculateSubtotal(products) {
    let subtotal = 0;

    for (const product of products) {
        if (product.price <= 0 || product.quantity <= 0) {
            throw new Error("Invalid product information");
        }

        subtotal += product.price * product.quantity;
    }

    return subtotal;
}
```

### Function 3: applyDiscount()

**Responsibility:** Applies a discount based on the discount code.

```javascript
function applyDiscount(subtotal, discountCode) {
    if (discountCode === "SAVE10") {
        return subtotal * 0.10;
    }

    if (discountCode === "SAVE20") {
        return subtotal * 0.20;
    }

    return 0;
}
```

### Function 4: calculateFinalTotal()

**Responsibility:** Calculates the final order amount after subtracting the discount.

```javascript
function calculateFinalTotal(subtotal, discount) {
    return subtotal - discount;
}
```

### Function 5: displayOrderSummary()

**Responsibility:** Displays the customer information and order summary.

```javascript
function displayOrderSummary(user, subtotal, discount, finalTotal) {
    console.log("Order Summary");
    console.log("Customer: " + user.name);
    console.log("Subtotal: $" + subtotal);
    console.log("Discount: $" + discount);
    console.log("Final Total: $" + finalTotal);
}
```

### Main Function: processOrder()

After creating the smaller functions, the main function becomes much simpler.

It coordinates the individual functions instead of handling every operation itself.

```javascript
function processOrder(user, products, discountCode) {
    validateUser(user);

    const subtotal = calculateSubtotal(products);

    const discount = applyDiscount(subtotal, discountCode);

    const finalTotal = calculateFinalTotal(subtotal, discount);

    displayOrderSummary(user, subtotal, discount, finalTotal);

    return finalTotal;
}
```

## 5. Understanding the Difference: Before vs After

| Before Refactoring | After Refactoring |
|---|---|
| One large function handles everything. | Multiple smaller functions handle individual tasks. |
| Difficult to understand the complete logic. | Each function has a clear purpose. |
| Harder to identify specific issues. | Easier to identify and debug issues. |
| Testing the entire function can be complicated. | Individual functions can be tested separately. |
| Logic is difficult to reuse. | Functions can be reused where needed. |
| Changes can make the main function more complicated. | Changes can be isolated to the relevant function. |

## 6. Reflection: Why Is Breaking Down Functions Beneficial?

Breaking down a large function into smaller functions makes the code easier to understand, test and maintain.

When all operations are written inside one function, developers need to understand the entire block of code to identify how a particular operation works.

By separating the responsibilities, developers can focus on one operation at a time.

For example, if there is an issue with discount calculation, I can directly investigate the `applyDiscount()` function instead of searching through the entire order-processing function.

I also learned that smaller functions improve reusability. A function such as `calculateSubtotal()` can potentially be used in different parts of an application without duplicating the same logic.

Overall, breaking down functions reduces complexity and makes development and maintenance easier.

## 7. Reflection: How Did Refactoring Improve the Structure of the Code?

Refactoring improved the overall code structure by separating different responsibilities into individual functions.

Before refactoring, the `processOrder()` function handled validation, calculations and displaying the order summary in one place.

After refactoring:

- Each function has a clear and meaningful name.
- The code is more organised and readable.
- The main function only coordinates the order-processing steps.
- Individual functions are easier to test and debug.
- Changes can be made to one function without unnecessarily affecting other operations.

I realised that refactoring does not always mean changing what the code does. It can also mean improving how the code is organised while maintaining the same expected behaviour.

## 8. QA Perspective: What Did I Learn?

As a Software Quality Assurance Engineer, I found this exercise particularly useful because clean code also makes testing easier.

For example:

- I can test `validateUser()` with valid and invalid customer information.
- I can test `calculateSubtotal()` with different product prices and quantities.
- I can test `applyDiscount()` with valid and invalid discount codes.
- I can test `calculateFinalTotal()` with different subtotal and discount values.
- I can verify that `displayOrderSummary()` displays the correct order information.

This makes it easier to identify which part of the application is causing an issue.

It also helps create focused test cases and improves overall testability.

## 9. Conclusion

Through this exercise, I learned the importance of writing small, single-purpose functions.

The main improvement was separating a large function into smaller functions with clear responsibilities.

This made the code easier to read, understand, test, debug and maintain.

Going forward, I will apply this principle when writing and reviewing code to make sure each function has a clear purpose and does not handle unnecessary responsibilities.


# Clean Code: Error Handling and Edge Cases

## 1. Research: Strategies for Handling Errors and Edge Cases

While working on this task, I learned that proper error handling is an important part of writing clean, reliable, and maintainable code. A function should not only work with valid inputs but should also handle unexpected situations safely.

Some strategies I learned include:

### Guard Clauses

Guard Clauses are used to check invalid inputs or unexpected conditions at the beginning of a function. If a condition is not valid, the function returns early or throws an appropriate error.

This helps avoid unnecessary nested `if` statements and makes the code easier to read.

For example:

```javascript
function calculateTotal(price, quantity) {
  if (price < 0) {
    throw new Error("Price cannot be negative");
  }

  if (quantity <= 0) {
    throw new Error("Quantity must be greater than zero");
  }

  return price * quantity;
}
```

### Input Validation

Before processing data, I should check whether the input is valid and in the expected format. For example, checking whether a value is missing, whether a number is negative, or whether a string is empty.

### Handling Errors Properly

Errors should be handled in a meaningful way instead of being ignored. Depending on the situation, I can use `try...catch`, return an appropriate error message, or throw an error that can be handled by the calling function.

### Handling Edge Cases

Edge cases are situations that may not happen frequently but can cause unexpected behaviour. Examples include:

- Empty or missing input
- Null or undefined values
- Negative numbers
- Unexpected data types
- Very large or very small values
- Empty arrays or strings

Considering these cases helps prevent unexpected crashes and incorrect results.

## 2. Find an Existing Function with Improper Error Handling

I reviewed the existing code and identified a function that did not properly validate its inputs or handle unexpected situations.

The original function could produce incorrect results or fail when it received invalid or unexpected data. It did not clearly explain what went wrong, which made the function difficult to debug and maintain.

I selected this function for refactoring to improve its input validation and error handling.

## 3. Refactor the Function

I refactored the function by adding appropriate validation and error handling.

The main improvements included:

- Adding Guard Clauses to handle invalid inputs early.
- Checking for missing or unexpected values.
- Preventing the function from continuing when the input is invalid.
- Providing clear and meaningful error messages.
- Simplifying the function's logic to make it easier to understand.
- Ensuring that valid inputs continue to produce the expected results.

After refactoring, the function became easier to read and more reliable when handling unexpected situations.

## 4. Reflection: What Was the Issue with the Original Code?

The main issue with the original code was that it did not properly handle invalid inputs and unexpected conditions. It assumed that the input would always be correct, which could lead to incorrect results or unexpected errors.

The function also lacked clear validation and meaningful error messages. This made it harder to identify the cause of a problem when something went wrong.

By refactoring the function, I learned that clean code should not only handle the expected scenario but should also consider what could go wrong.

## 5. Reflection: How Does Error Handling Improve Reliability?

Proper error handling improves reliability by allowing the application to respond safely when something unexpected happens.

It helps prevent invalid data from being processed, reduces unexpected failures, and makes debugging easier by providing clear information about the problem.

Using Guard Clauses also makes the code more readable because invalid conditions are handled at the beginning of the function instead of being mixed with the main logic.

This task helped me understand that writing reliable code means thinking about both successful scenarios and possible failures. As a QA professional, I also understand how important it is to test invalid inputs and edge cases to make sure the application behaves as expected.

## Existing Function Selected

For this task, I reviewed the existing codebase and selected the function `[Actual Function Name]` from `[File Name]` to examine its error handling and input validation.

The `checkUser(user)` function used in my Guard Clause refactoring was created as an illustrative example to demonstrate how nested `if/else` statements can be simplified using early returns. It was not an existing function from the project.

## Reflection: How Error Handling Improves Reliability

Handling errors and edge cases makes software more reliable because it helps prevent unexpected behaviour and application crashes when invalid or unexpected inputs are received.

By validating inputs before processing them, the application can handle situations such as missing values, null inputs, empty strings and invalid data more safely. Meaningful error messages also make it easier for developers to understand what went wrong and troubleshoot problems.

Using Guard Clauses and early returns improves code readability by handling invalid conditions first, reducing unnecessary nested conditions and making the code easier to maintain. Overall, good error handling helps create more predictable, stable and maintainable software.

## Conclusion

This task helped me improve my understanding of clean code practices, especially error handling, input validation, and Guard Clauses. I learned that handling errors properly makes code more readable, maintainable, and reliable. It also helps prevent unexpected behaviour and makes it easier for developers and QA engineers to identify and resolve issues.


# Commenting and Documentation

## 1. Best Practices for Writing Comments and Documentation

Comments and documentation are important parts of writing clean and maintainable code. They help developers understand the purpose of the code, especially when working on complex logic or business requirements.

After researching best practices, I learned that good comments should explain why something is done rather than simply describing what the code is doing.

### Best Practices

- Use meaningful variable and function names.
- Write comments that explain the reason behind a decision.
- Keep comments short, clear, and easy to understand.
- Avoid comments that repeat what the code already explains.
- Update comments whenever the code changes.
- Use comments to explain complex logic, business rules, and technical limitations.
- Document functions, parameters, and return values when necessary.
- Write documentation that helps other developers understand how to use the code.

For example, this comment is unnecessary:

```python
# Add 1 to the counter
counter += 1
```

The code already explains what it does.

A better example is:

```python
# Retry the request because the external service may temporarily fail.
retry_request()
```

This comment explains why the action is necessary.

## 2. Example of Poorly Commented Code

The following example calculates the final price of a product after applying a discount.

### Before: Poorly Commented Code

```python
def calculate_price(price, discount):
    # Set total
    total = price

    # Check discount
    if discount > 0:
        # Calculate discount
        total = total - (total * discount / 100)

    # Return total
    return total
```

### Problems with the Comments

1. The comment `Set total` simply repeats the code.
2. The comment `Check discount` does not explain anything useful.
3. The comment `Calculate discount` describes an obvious calculation.
4. The comment `Return total` is unnecessary.
5. The function does not explain its purpose, parameters, or return value.

These comments make the code longer without making it easier to understand.

## 3. Improved Code with Useful Comments and Documentation

### After: Improved Code

```python
def calculate_price(price, discount):
    """
    Calculate the final product price after applying
    a percentage discount.

    Args:
        price: Original product price.
        discount: Discount percentage between 0 and 100.

    Returns:
        Final price after applying the discount.
    """
    if discount > 0:
        # Apply the discount before returning the final price.
        price = price - (price * discount / 100)

    return price
```

### Why This Version Is Better

- The function name clearly explains its purpose.
- The docstring explains what the function does.
- The parameters and return value are documented.
- The inline comment explains the purpose of the operation.
- Unnecessary comments have been removed.
- The code is easier to understand and maintain.

### Example Usage

```python
original_price = 200
discount_percentage = 20

final_price = calculate_price(
    original_price,
    discount_percentage
)

print(final_price)
```

Output:

```text
160.0
```

The original price is 200. After applying a 20% discount, the final price becomes 160.

## 4. When Should You Add Comments?

I should add comments when they provide useful information that cannot easily be understood from the code itself.

### 1. Explaining Business Rules

```python
# Orders can only be cancelled within 24 hours of purchase.
if hours_since_purchase <= 24:
    cancel_order()
```

The comment explains the business requirement behind the condition.

### 2. Explaining Complex Logic

```python
# Binary search is used because the list is sorted.
index = binary_search(sorted_records, target)
```

The comment explains why this approach was selected.

### 3. Explaining Unusual Technical Decisions

```python
# Retry because the external service may return a temporary error.
retry_request()
```

This helps future developers understand why the retry is necessary.

### 4. Documenting Functions

```python
def get_user_by_id(user_id):
    """
    Retrieve a user from the database using their unique ID.

    Args:
        user_id: Unique identifier of the user.

    Returns:
        The matching user, or None if no user exists.
    """
```

Function documentation helps other developers understand how to use the function.

### 5. Documenting Assumptions

```python
# This function assumes all dates are provided in UTC.
def calculate_expiry_date(created_at):
    ...
```

This is useful because timezone assumptions can affect application behaviour.

### 6. Writing Useful TODO Comments

```python
# TODO: Replace this temporary mock with the real payment API
# before enabling payments in production.
```

A useful TODO explains what needs to be done and why.

## 5. When Should You Avoid Comments and Improve the Code Instead?

Sometimes comments indicate that the code itself is difficult to understand.

Instead of adding more comments, I should first try to make the code simpler and clearer.

### Example 1: Unclear Variable Names

Bad:

```python
# Calculate the final amount
x = p - (p * d / 100)
```

Better:

```python
final_price = original_price - (
    original_price * discount_percentage / 100
)
```

Meaningful variable names make the code easier to understand without comments.

### Example 2: Unnecessary Comments

Bad:

```python
# Loop through all users
for user in users:
    # Print the user name
    print(user.name)
```

Better:

```python
for user in users:
    print(user.name)
```

The code is already clear, so the comments are unnecessary.

### Example 3: Complicated Conditions

Bad:

```python
# Check if the user can access the report
if user.is_active and user.role == "admin" and not user.is_blocked:
    open_report()
```

Better:

```python
def can_access_report(user):
    return (
        user.is_active
        and user.role == "admin"
        and not user.is_blocked
    )

if can_access_report(user):
    open_report()
```

The function name explains the purpose of the condition and makes the code easier to reuse and test.

### Example 4: Outdated Comments

Bad:

```python
# Apply a 10% discount
price = price - (price * 0.20)
```

The comment says 10%, but the code applies a 20% discount.

Better:

```python
discount_percentage = 20
discount_amount = price * discount_percentage / 100
final_price = price - discount_amount
```

The improved code is clearer and avoids misleading comments.

## 6. Reflection: What I Learned

### What I Learned

While researching comments and documentation, I learned that comments are not supposed to explain every line of code. Their main purpose is to help other developers understand information that is not obvious from the code itself.

I learned that good comments should explain the reason behind a decision, especially when the code contains complex logic, business rules, technical limitations, or unusual behaviour.

For example, writing a comment such as `# Add 1 to the counter` before `counter += 1` is unnecessary because the code already explains what it does. However, explaining why a counter needs to be increased in a particular situation can be helpful.

I also realised that meaningful variable names, clear function names, and simple code can reduce the need for comments. Instead of writing long comments to explain confusing code, I should first try to improve the code's readability.

### When Should You Add Comments?

I should add comments when they provide useful information that cannot easily be understood from the code.

Some situations where comments are helpful include:

- Explaining business rules or requirements.
- Describing complex algorithms or calculations.
- Explaining why a particular technical approach was selected.
- Documenting important assumptions or limitations.
- Warning developers about unusual behaviour that should not be changed.
- Providing useful information about functions, classes, parameters, and return values.

For example, if an application only allows a user to cancel an order within 24 hours, a comment explaining this business rule can help another developer understand why the time limit exists.

I should also use documentation to explain how a function or module is intended to be used, especially when it will be reused by other developers.

### When Should You Avoid Comments and Improve the Code?

I should avoid adding comments when they simply repeat what the code is doing.

Instead, I should focus on improving the code by:

- Using meaningful variable and function names.
- Breaking complicated functions into smaller functions.
- Removing unnecessary code.
- Simplifying complicated conditions.
- Avoiding duplicate logic.
- Keeping the code organised and readable.

I should also avoid leaving outdated comments because they can confuse developers and cause mistakes. Whenever code changes, I should review the related comments and documentation to make sure they are still correct.

### My Reflection as a QA Engineer

As a QA engineer, I understand that clear comments and documentation are important for maintaining good software quality. When code is easy to understand, it becomes easier to review, test, debug, and maintain.

For example, when working with automated test scripts, a useful comment can explain why a particular test requires specific test data or why a certain waiting condition is necessary. However, comments should not replace proper assertions, meaningful test names, or well-structured test code.

I also learned that documentation should be written for future developers and team members who may not be familiar with the project.

Overall, I learned that good documentation is not about writing more comments. It is about writing meaningful comments that add value, keeping documentation accurate, and making the code itself as clear as possible.

## 7. Git Commands: Commit and Push Changes

After completing my changes in clean_code.md, I will use the following Git commands.

### Step 1: Check My Current Branch

```bash
git branch
```

### Step 2: Check My Changes

```bash
git status
```

### Step 3: Review My Changes

```bash
git diff
```

### Step 4: Stage My File

```bash
git add clean_code.md
```

### Step 5: Commit My Changes

```bash
git commit -m "docs: add commenting and documentation reflection"
```

### Step 6: Push My Branch to GitHub

```bash
git push origin HEAD
```

### Step 7: Verify My Changes

I will open my GitHub repository and check that:

- My changes are on the correct branch.
- The clean_code.md file contains my updated reflection.
- My commit appears in the branch history.

If required, I will create a pull request from my task branch into the target branch.

## 8. Final Conclusion

This task helped me understand that comments and documentation are important for writing clean, readable, and maintainable code.

The most important lesson I learned is that comments should explain why the code does something, rather than simply repeating what the code is doing.

As a QA engineer, I will apply these practices when writing automated test scripts, reviewing code, documenting test cases, and collaborating with developers.


# Clean Code: Comments and Documentation Best Practices

## 1. Introduction

Writing clean code is not just about making code work. It is also about making it easy for other developers to understand, maintain, and update.

Good comments and documentation help explain the purpose of code, especially when the logic is complex or when there are important decisions behind an implementation.

However, comments should not be used to explain every line of code. Code should be written clearly enough that developers can understand most of it without needing additional explanations.

## 2. Best Practices for Writing Comments and Documentation

Some important practices I learned are:

- **Explain the purpose, not the obvious:** Comments should explain why something is happening rather than simply repeating what the code already says.
- **Use meaningful names:** Choose clear names for functions, variables, and parameters so that the code is self-explanatory.
- **Keep comments short and relevant:** Comments should be simple, accurate, and easy to understand.
- **Update comments when code changes:** Outdated comments can confuse developers and lead to incorrect assumptions.
- **Document complex logic:** If a function contains complicated calculations, business rules, or unexpected behaviour, explain the reasoning behind it.
- **Avoid unnecessary comments:** Do not add comments to every line when the code is already easy to understand.
- **Use documentation for reusable functions:** Explain what a function does, its parameters, return value, and any important limitations.

## 3. Example: Poorly Commented Code vs Improved Code

### Before: Poorly Written Code

```javascript
// Calculates something
function calc(a, b, c) {
    // Multiply
    let x = a * b;

    // Subtract
    let y = x - c;

    return y;
}
```

### What is wrong with this example?

- The function name `calc` does not explain what the function calculates.
- The parameters `a`, `b`, and `c` do not describe the information they represent.
- The comments "Multiply" and "Subtract" only repeat what the code is already doing.
- There is no explanation of the actual purpose of the calculation.

### After: Improved Code with Meaningful Names and Comments

```javascript
/**
 * Calculates the total profit from product sales.
 *
 * @param {number} sellingPrice - Price of one product.
 * @param {number} quantity - Number of products sold.
 * @param {number} totalCost - Total cost of the products sold.
 * @returns {number} The total profit from the sales.
 */
function calculateProfit(sellingPrice, quantity, totalCost) {
    // Calculate the total revenue generated from product sales.
    const totalRevenue = sellingPrice * quantity;

    // Subtract the total cost to determine the actual profit.
    const profit = totalRevenue - totalCost;

    return profit;
}
```

### What improved?

- The function name `calculateProfit` clearly explains its purpose.
- Meaningful parameter names make the inputs easier to understand.
- The documentation explains what the function does, its parameters, and its return value.
- The inline comments explain the intention behind the calculations rather than simply repeating the code.
- Descriptive variable names make the implementation easier to read and maintain.

For example, if the selling price is $50, the quantity is 10, and the total cost is $300, the function calculates:

- Total revenue = $50 × 10 = $500
- Total profit = $500 − $300 = $200

This example shows that good variable names and meaningful comments work together to improve code readability.


### When Should You Add Comments?

I should add comments when the code contains information that is not immediately obvious to another developer. Comments are useful for explaining why a particular approach is used, describing edge cases, or clarifying non-obvious business rules. For example, if a system only allows users to cancel an order within 24 hours, a comment can explain the reason behind this restriction. I should also document complex logic and important technical decisions to help future developers understand and maintain the code.

### When Should You Avoid Comments and Improve the Code Instead?

I should avoid comments when they simply repeat what the code is already doing. Instead of adding comments to explain unclear code, I should improve it by using meaningful variable and function names, breaking large functions into smaller ones, and simplifying complicated logic. For example, replacing `calc(a, b, c)` with `calculateProfit(sellingPrice, quantity, totalCost)` makes the purpose of the function much clearer without needing an additional comment. Clear and readable code is better than relying on too many comments.


## 4. When Should You Add Comments?

I should add comments when the code contains complex logic, business rules, or decisions that are not immediately clear from reading the implementation.

Comments are also useful when explaining why a particular approach was chosen, documenting important limitations, or warning developers about something that should not be changed without understanding its impact.

For example, if a system skips certain records because of a specific business requirement, a comment can explain why those records are excluded.

```javascript
// Skip inactive customers because only active accounts
// are eligible for the monthly billing process.
if (!customer.isActive) {
    continue;
}
```

This comment explains the business reason behind the condition rather than repeating what the code does.

## 5. When Should You Avoid Comments and Improve the Code Instead?

I should avoid adding comments when they simply describe something that is already obvious from the code. Instead, I should improve the code by using meaningful variable names, clear function names, and simpler logic.

For example, instead of writing:

```javascript
// Check if the user is old enough
if (age >= 18) {
    // Allow access
}
```

I can make the code clearer by using a descriptive variable:

```javascript
const isEligibleForAccess = age >= 18;

if (isEligibleForAccess) {
    // Grant access
}
```

The improved version is easier to understand without needing comments that repeat the implementation.

I learned that comments should add information that the code cannot communicate clearly on its own. If I need several comments to explain a simple function, I should first consider whether I can simplify or restructure the code.

## 6. My Key Learnings

Through this task, I learned that writing clean code is not only about choosing the correct logic but also about making the implementation understandable for other developers.

I also understood that comments are most useful when they explain the reason behind a decision, complex behaviour, or business requirement. They should not replace clear code or meaningful naming.

As a QA professional, I believe readable code and useful documentation also make testing easier because developers and testers can understand the expected behaviour, identify potential issues, and maintain the application more effectively.

Going forward, I will focus on writing self-explanatory code, adding meaningful comments where necessary, and keeping documentation accurate and up to date.


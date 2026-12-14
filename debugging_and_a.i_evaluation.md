# Pre-Work Section C — Python Fundamentals
## AI-Assisted Debugging and Code Improvement

### Objective

The objective of this assignment is to practice identifying Python errors, using AI to assist with debugging, evaluating AI-generated suggestions, and improving the reliability of working code.

## Part 1: Bug Analysis

### Bug 1: Missing Colon in Function Definition

- **Problem:** The function definition was missing a colon.
- **Error type:** SyntaxError
- **Original code:** `def calculate_stats(numbers)`
- **Fixed code:** `def calculate_stats(numbers):`
- **Explanation:** Python requires a colon to begin a function body.
- **Discovery method:** [ Self ]

### Bug 2: Missing Colon in Conditional Statement

- **Problem:** The if statement was missing a colon.
- **Error type:** SyntaxError
- **Original code:** `if num > average`
- **Fixed code:** `if num > average:`
- **Explanation:** Conditional statements require a colon before their indented code block.
- **Discovery method:** [ Self ]

### Bug 3: Incorrect Data Type

- **Problem:** The value "70" was stored as a string instead of an integer.
- **Error type:** TypeError
- **Fix:** Changed "70" to 70.
- **Explanation:** The sum() function cannot add strings and integers together.
- **Discovery method:** [ Self ]

### Bug 4: Incorrect Dictionary Key

- **Problem:** The average dictionary key was missing quotation marks.
- **Error type:** NameError
- **Original code:** `result[average]`
- **Fixed code:** `result['average']`
- **Explanation:** Without quotation marks, Python searches for an undefined variable instead of a dictionary key.
- **Discovery method:** [ AI ]

### Expected Program Results

- Total: 601
- Average: 85.85714285714286
- Above-average scores: 4

Actual test result: [Record result after running the program.]

## Part 2: AI-Assisted Code Improvement

### Selected Program

Grade Analyzer

### Question 1: How can I make this code more Pythonic?

AI recommended replacing the manual calculation loop with the built-in sum() function, organizing the code into a reusable function, and using f-strings.

I would implement these suggestions because they reduce unnecessary code, improve readability, and make the program easier to maintain.

### Question 2: What edge cases am I not handling?

AI identified empty lists, non-numeric grades, negative grades, and grades above 100 as potential problems.

I would implement input validation because it prevents unexpected errors and ensures the calculations use valid information.

### Question 3: Are there any security or reliability concerns?

AI recommended validating input and displaying meaningful error messages. I would implement these suggestions to improve reliability.

External packages are unnecessary because Python's built-in functions provide all the required functionality.

### AI Evaluation Checklist

| Evaluation criteria | Assessment |
|---|---|
| Is the suggestion relevant? | Yes, the changes address the program's purpose. |
| Do I understand the changes? | Yes. |
| Does it improve readability? | Yes. |
| Does it improve reliability? | Yes, through input validation. |
| Does it introduce unnecessary complexity? | No significant complexity |
| Does the original functionality still work? | Yes. |

### Reflection

This exercise demonstrates how AI can assist with identifying errors and improving Python code. AI-generated suggestions should not be accepted automatically. Each suggestion should be reviewed for correctness, relevance, readability, and reliability. Testing the modified program is necessary to confirm that the changes do not introduce new errors.
Expense Tracker

Overview of the Project

This is a user-friendly, console-based application written in Python designed to help individuals **track their daily expenditures**. It utilizes the concept of an `ExpenseTracker` class to efficiently manage and process financial records. This project is ideal for those who need a straightforward, quick tool for personal budgeting without the overhead of complex database systems or graphical interfaces. It demonstrates solid object-oriented programming principles by encapsulating all expense logic within a single class.

### Features

The application provides a comprehensive set of functionalities for expense management:

  * **Add Expense:** Allows the user to input a description and an amount, automatically recording the current date using the `datetime` module. It includes basic input validation to ensure the amount is a positive number.
  * **View Expenses:** Displays a formatted "Expense Report". Each expense is numbered and clearly shows the date, description, and amount.
  * **Calculate Total:** Computes and prints the sum of all recorded expenses, providing an immediate overview of total spending.
  * **Delete Expense:** Enables the user to remove an expense by entering its corresponding number from the view list. It handles potential errors like invalid indices gracefully.
  * **Interactive Menu:** A persistent `while True` loop drives the user interface, allowing continuous interaction until the user chooses to exit.

### Technologies/Tools Used

This project relies purely on Python's built-in capabilities, making it highly portable and easy to run.

  * **Primary Language:** **Python 3**.
  * **Object-Oriented Design:** The core logic is structured using a custom **`ExpenseTracker` class** for managing state and behavior.
  * **Standard Library:** The **`datetime` module** is used for automatically stamping each expense with the creation date.

### Steps to Install & Run the Project

Since this is a standalone Python script, installation is a breeze\!

1.  **Prerequisite:** Ensure you have **Python 3** installed on your operating system.
2.  **Save the Code:** Save the provided code into a file named `expense_tracker.py` (or any `.py` extension).
3.  **Launch the Program:** Open your terminal or command prompt, navigate to the directory where you saved the file, and execute the script:
    ```bash
    python expense_tracker.py
    ```
4.  **Initial Expenses:** The program automatically adds two sample expenses ("Coffee" and "Lunch with client") upon startup to help you get started.

### Instructions for Testing

Test each menu option to ensure the tracker performs as expected:

1.  **View and Total Check (Initial State):**
      * Select **(2) View** to confirm the two initial expenses are correctly displayed.
      * Select **(3) Total** to verify the total is initially $29.50 (4.50 + 25.00).
2.  **Adding an Expense (Option 1):**
      * Select **(1) Add**. Enter *'Dinner'* as the description and *35.00* for the amount.
      * Select **(2) View** and ensure *'Dinner'* is successfully added to the list.
      * Test the input validation: try entering *'-10'* or *'ten'* as the amount and confirm the program prevents the addition.
3.  **Deleting an Expense (Option 4):**
      * Select **(4) Delete**. The current expense list will appear.
      * Enter the number of the *'Dinner'* expense you just added.
      * Confirm the successful deletion message is printed and then check the list again with **(2) View**.
      * Test edge cases: try entering a number higher than the list size (e.g., 100) and confirm the `Invalid expense number` message appears.
4.  **Exiting the Program (Option 5):**
      * Select **(5) Exit** to confirm the application gracefully shuts down with the "Goodbye" message.

hinking about adding next, like persistence (saving data to a file)?

 Pocket Expense Tracker

Overview of the Project

This is a command-line application written in Python designed to help users quickly and easily track their daily expenses. It's a fundamental tool for personal finance management, allowing users to record, view, and calculate their total spending in a straightforward manner. The program stores expenses in memory for the duration of its execution and provides a simple, interactive menu for managing records.

Features

The application provides the following core functionalities:

  * Add Expense: Users can input a description and an amount to record a new expense, along with the date (automatically set to the current date).
  * View Expenses: Displays a list of all recorded expenses, including the date, description, and amount, numbered for easy reference.
    Calculate Total: Computes and displays the sum of all recorded expense amounts, giving the user a quick overview of their total spending.
  * Delete Expense: Allows the user to remove a specific expense from the list by entering its corresponding number.
  * Interactive Menu: Provides a simple, numbered menu loop for easy navigation between actions.

 Technologies/Tools Used

This project is built using basic Python features, requiring no external libraries beyond the standard installation.

  * Primary Language: Python 3
  * Standard Library: The built-in `datetime` module is used to automatically record the current date with each new expense.

 Steps to Install & Run the Project

Since this is a single Python script, getting it up and running is very simple\!

1.  Prerequisites: Make sure you have Python 3 installed on your system.
2.  Download:Save the provided code into a file named `expense_tracker.py` (or whatever you prefer).
3.  Run: Open your terminal or command prompt, navigate to the directory where you saved the file, and execute the script:
    ```bash
    python expense_tracker.py
    ```
4.  Start Tracking The program will greet you and present the main interactive menu.

 Instructions for Testing

To ensure all features are working correctly, you can follow these simple steps using the interactive menu:

1.  Initial State Check:

      * Start the application. Two initial expenses (Coffee and Lunch) are added automatically.
      * Choose option (2) View to confirm both are visible.
      * Choose option (3) Total to confirm the calculated total is correct.

2.  Adding a New Expense (Action 1):

      * Select (1) Add
      * Enter a description (e.g., *Groceries*).
      * Enter an amount (e.g., *45.75*).
      * Select (2) View to verify Groceries is now in the list.

3.  Deleting an Expense (Action 4):

      * Select (4) Delete. The current list of expenses will be displayed.
      * Enter the number corresponding to the expense you want to remove (e.g., if *Coffee* is number 1, enter **1**).
      * Select (2) View to confirm the selected expense is gone.
      * Select (3) Total to check that the total has been updated correctly.

4.  Error Handling Test:

      * Try adding an expense with a non-numeric amount to test the `ValueError` handling.
      * Try deleting an expense using a number outside the valid range (e.g., 99) to test the index bounds checking.



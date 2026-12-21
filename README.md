# Finance Tracker

A simple web-based Finance Tracker developed using Python and Flask. The application helps users record income and expenses, organize transactions, monitor their balance, and manage monthly budgets.

## Project Information

- **Course:** Software Construction and Development (SCD)
- **Project Type:** Semester Project
- **Language:** Python
- **Framework:** Flask
- **Database:** SQLite

## Team Members

| Name | Roll Number | GitHub |
|---|---:|---|
| Suhaib Ahmad | 42 | [SuhaibAhmad0507](https://github.com/SuhaibAhmad0507) |
| Muhammad Rehan Khan | 31 | [DevRehan5599](https://github.com/DevRehan5599) |
| Maaz Khan | 21 | [Maaz-Khann](https://github.com/Maaz-Khann) |

## Features

- Add income and expenses.
- Categorize financial transactions.
- View and search transaction history.
- Calculate current account balance.
- View spending summaries.
- Set monthly budgets.
- Receive alerts when spending exceeds budget limits.

## Technology Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Project Structure

```text
FinanceTracker/
├── app.py
├── features.py
├── requirements.txt
├── README.md
├── docs/
│   ├── Requirements Document.pdf
│   ├── design-document.pdf
│   └── design-document.md
└── templates/
    └── index.html
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/SuhaibAhmad0507/FinanceTracker.git
   ```

2. Navigate to the project directory:

   ```bash
   cd FinanceTracker
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:

   ```bash
   python app.py
   ```

6. Open the local address displayed in the terminal in your browser.

## Project Scope

This is a single-user, locally operated application. It uses manual transaction entry and local SQLite storage.

Bank integration, automatic bank imports, online payments, cloud synchronization, and multi-user functionality are outside the current project scope.
# Finance Tracker — Design Document

## 1. Introduction

Finance Tracker is a simple web application designed to help users manage their personal finances. It allows users to record income and expenses, categorize transactions, monitor their balance, review spending summaries, and manage monthly budgets.

The application is developed using Python, Flask, and SQLite.

## 2. Project Objectives

- Provide a simple way to record income and expenses.
- Organize transactions into categories.
- Allow users to view and search transaction history.
- Calculate the current financial balance.
- Summarize spending.
- Help users monitor budgets and identify overspending.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| Frontend | HTML, CSS, Bootstrap |
| Database | SQLite |
| Version Control | Git and GitHub |

## 4. System Architecture

The application follows a simple three-part structure:

### 4.1 Frontend

The frontend is a single HTML page located in `templates/index.html`.

It provides:
- Dashboard and balance display.
- Income and expense forms.
- Transaction history and search.
- Budget information and spending summaries.

### 4.2 Backend

The backend uses Flask to handle browser requests, process form submissions, validate input, and communicate with the SQLite database.

### 4.3 Database

SQLite stores transactions, categories, and budgets locally.

## 5. Project File Structure

```text
FinanceTracker/
├── app.py
├── features.py
├── requirements.txt
├── README.md
├── docs/
└── templates/
    └── index.html
```

### File Responsibilities

| File | Responsibility |
|---|---|
| `app.py` | Flask application, routes, database setup, transaction operations, and integration. |
| `features.py` | Budget management, spending summaries, and budget alerts. |
| `templates/index.html` | User interface, forms, dashboard, and transaction history. |
| `requirements.txt` | Python dependencies. |

## 6. Database Design

The application uses SQLite with three main tables.

### 6.1 Transactions

Stores all income and expense records.

| Field | Description |
|---|---|
| id | Unique transaction identifier |
| type | Income or expense |
| amount | Transaction amount |
| category | Transaction category |
| description | Optional transaction details |
| date | Transaction date |

### 6.2 Categories

Stores categories used to organize transactions.

| Field | Description |
|---|---|
| id | Unique category identifier |
| name | Category name |
| type | Income or expense |

### 6.3 Budgets

Stores monthly spending limits.

| Field | Description |
|---|---|
| id | Unique budget identifier |
| category_id | Associated expense category |
| amount_limit | Maximum allowed spending |
| month | Budget month |
| year | Budget year |

## 7. Functional Design

### 7.1 Transaction Management

Users can add income and expense records. Each transaction includes an amount, category, date, and optional description.

### 7.2 Categorization

Transactions are organized using predefined or supported categories, making financial records easier to understand.

### 7.3 Transaction History

Users can view previous transactions and search records to find specific entries.

### 7.4 Balance Calculation

The current balance is calculated by subtracting total expenses from total income.

**Balance = Total Income − Total Expenses**

### 7.5 Spending Summaries

The application displays spending information to help users understand where their money is being spent.

### 7.6 Budget Management

Users can set monthly spending limits. The application compares expenses against these limits and displays an alert when spending exceeds a budget.

## 8. Non-Functional Requirements

- **Usability:** The interface should be simple and understandable.
- **Reliability:** The application should handle invalid input without crashing.
- **Data Integrity:** Financial records should be stored consistently and accurately.
- **Maintainability:** Code should be organized into clear responsibilities.
- **Portability:** The application should run on systems supporting Python and Flask.

## 9. Team Responsibilities

| Team Member | Responsibilities |
|---|---|
| Suhaib Ahmad | Flask backend, database setup, transaction management, validation, and integration. |
| Muhammad Rehan Khan | Frontend development, dashboard, transaction forms, and transaction history interface. |
| Maaz Khan | Budget management, spending summaries, budget calculations, and alerts. |

All members will participate in testing, documentation, and project review.

## 10. Development Approach

The project will be developed incrementally:

1. Set up the Flask application and SQLite database.
2. Implement transaction management.
3. Develop the frontend interface.
4. Implement budgets and spending summaries.
5. Integrate all components.
6. Test the application against the requirements.
7. Update documentation and finalize the project.

Git and GitHub will be used for version control and collaboration.

## 11. Assumptions and Limitations

- The application is designed for a single user.
- Transactions are entered manually.
- Data is stored locally using SQLite.
- The application uses PKR as its currency.
- Bank connections, automatic imports, payment services, cloud synchronization, and multi-user functionality are excluded from the current scope.
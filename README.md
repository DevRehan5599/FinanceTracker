# Finance Tracker

A Python-based personal finance management application for recording income and expenses, organizing transactions, monitoring balances, and managing budgets.

## Project Overview

Finance Tracker is a semester project developed for the **Software Construction and Development (SCD) Lab** course.

The application aims to simplify personal financial management by providing tools to record transactions, analyze spending patterns, monitor available balances, and track budget limits.

The project follows an **Agile and incremental development approach**, with collaborative development through Git and GitHub.

## Features

The planned application features include:

- **Income Management:** Record and manage income transactions.
- **Expense Management:** Record and manage expenses.
- **Transaction Categorization:** Organize transactions into meaningful categories.
- **Transaction History:** View, search, and filter previous transactions.
- **Balance Tracking:** Automatically calculate available balance.
- **Spending Reports:** Generate monthly and category-based spending summaries.
- **Budget Management:** Set monthly budgets and receive overspending alerts.
- **CSV Export:** Export transaction records and reports.
- **Exchange Rate Information:** Retrieve published exchange rates through an external API and web scraping.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Desktop Interface | Tkinter |
| Database | SQLite |
| API Integration | aiohttp |
| Web Scraping | BeautifulSoup4 |
| Asynchronous Programming | asyncio |
| Testing | pytest |
| Executable Packaging | PyInstaller |
| Version Control | Git |
| Repository Hosting | GitHub |

**Default Currency:** PKR

The application will initially operate as an offline-capable, single-user finance tracker. External exchange-rate information will be an optional feature and will not affect stored transaction values.

## Software Development Practices

The project incorporates the following software construction practices:

- Modular and function-based programming.
- Meaningful naming conventions and readable code.
- Defensive programming and input validation.
- Exception handling and data integrity checks.
- API integration and web scraping.
- Asynchronous programming where appropriate.
- Dependency management using Python virtual environments and `requirements.txt`.
- Unit testing using pytest.
- Collaborative development using Git branches and pull requests.

## Project Architecture

The application follows a layered architecture to separate responsibilities:

1. **Presentation Layer:** Handles the graphical user interface.
2. **Business Logic Layer:** Manages transactions, budgets, calculations, and reports.
3. **Data Access Layer:** Handles database operations using SQLite.
4. **Integration Layer:** Manages external APIs, web scraping, and asynchronous tasks.
5. **Utility Layer:** Provides shared validation and export functionality.

## Repository Structure

```text
FinanceTracker/
│
├── src/
│   └── finance_tracker/
│       ├── database/
│       ├── models/
│       ├── services/
│       ├── integrations/
│       ├── ui/
│       ├── utils/
│       └── main.py
│
├── tests/
├── docs/
│   ├── requirements.md
│   └── design-document.md
│
├── requirements.txt
├── .gitignore
├── README.md
└── run.py
```

The directory structure may be extended as development progresses while maintaining the agreed architectural design.

## Installation and Execution

### Prerequisites

- Python (team-approved compatible version)
- Git
- Windows operating system for the executable build

### Setup

Clone the repository:

```bash
git clone https://github.com/SuhaibAhmad0507/FinanceTracker.git
cd FinanceTracker
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the application:

```bash
python run.py
```

### Windows Executable

The final application will be packaged using PyInstaller.

A standalone Windows executable will be provided with the project submission after testing.

## Team Members

| Name | Roll Number | GitHub Username | Primary Responsibility |
|---|---:|---|---|
| Suhaib Ahmad | 42 | [SuhaibAhmad0507](https://github.com/SuhaibAhmad0507) | Architecture, database, transaction services, integration and release |
| Muhammad Rehan Khan | 31 | [DevRehan5599](https://github.com/DevRehan5599) | GUI development and transaction interface |
| Maaz Khan | 21 | [Maaz-Khann](https://github.com/Maaz-Khann) | Budget management, reports, CSV export and external integrations |

All members participate in testing, code reviews, integration, and project documentation.

## Development Workflow

The team follows a collaborative GitHub workflow:

1. Tasks are assigned through GitHub Issues.
2. Members create separate feature branches.
3. Changes are committed with meaningful commit messages.
4. Pull requests are opened for review.
5. Reviewed changes are merged into the main branch.
6. Features are tested and integrated incrementally.

The `main` branch is maintained as the stable project branch.

## Project Documentation

| Document | Description |
|---|---|
| [Requirements Document](Requirements%20Document.pdf) | Initial project requirements |
| [Software Design Document](docs/design-document.md) | Architecture, database design, module responsibilities, interfaces, and development guidelines |

## Project Status

**Current Phase:** Project planning and architecture finalization.

**Completed:**
- Initial project requirements.
- Core feature identification.
- Proposed software architecture.
- Database design.
- Team responsibilities.
- Development workflow.

**Upcoming:**
- Project structure and database implementation.
- Core transaction management.
- GUI development.
- Budgeting and reporting.
- API and web scraping integration.
- Testing and Windows executable packaging.

---

*Developed as a collaborative academic project for the Software Construction and Development Lab at the Institute of Management Sciences (IMSciences), Peshawar.*

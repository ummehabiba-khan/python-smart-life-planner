# Smart Life Planner – Pakistan Trip Planner & Monthly Budget Manager

A Python 3.10+ command-line application with two integrated modules: a Pakistan trip planner and a monthly household/personal budget manager.

## Problem statement
Trip costs are difficult to estimate across transport, rooms, food and activities. Household spending can also exceed planned allocations without clear tracking. Smart Life Planner calculates these costs, validates inputs, compares affordable trip options, tracks monthly expenses and creates PDF reports after confirmation.

## Features and workflow
### Pakistan Trip Planner
Choose budget, travellers, destination, departure city, days and nights, travel category, transport and accommodation. The calculator estimates transport per traveller, required rooms using ceiling division, accommodation by nights, food by days, activities/miscellaneous costs and a 10% emergency reserve. A zero-night trip has no accommodation charge. The application displays feasibility and dynamically calculated alternatives. Changes are applied to a copy and only replace the current plan after user approval.

### Monthly Budget Manager
Select Home & Kitchen or Personal Finance, set category allocations, add custom categories and record dated expenses. Expenses can be updated or deleted by ID. The summary reports planned and actual totals, balance, savings percentage, unallocated funds and category/overall overspending.

## Intelligent optimization
The optimizer recalculates every candidate using the same cost calculator. It returns only destinations whose complete cost including emergency allowance fits the entered budget. It also calculates maximum affordable travellers and searches shorter day/night combinations. Estimates are illustrative and not guaranteed market prices.

## Structure
- `main.py`: menu and user interaction
- `models/`: destination, trip, budget and expense data classes
- `services/`: trip calculations, feasibility, optimization and budget operations
- `utils/`: validation, formatting and JSON persistence
- `pdf/`: ReportLab PDF generation
- `data/`: destination estimates and saved records
- `config/developer.json`: public developer details
- `tests/`: automated Pytest suite
- `reports/`: generated PDF reports

## OOP and Python concepts
`Destination`, `TripPlan`, `Expense` and `Budget` are data models. `TripPlanner` coordinates planning; `TripCostCalculator` performs reusable calculations; `TripFeasibilityChecker` classifies plans; `TripOptimizer` evaluates alternatives; `MonthlyBudgetManager` manages budgets; `DataManager` persists JSON; and `PDFReportGenerator` builds reports. The project uses encapsulated responsibilities, objects, methods, conditions, loops, functions, strings, lists, dictionaries, tuples, sets, comprehensions, exceptions and file handling. No inheritance is forced where composition is more appropriate.

Collections: `Counter` summarizes expense totals by category, `defaultdict` groups expenses, and `deque` keeps recent activity history.

## Cost assumptions
All destination values in `data/destinations.json` are sample planning estimates in PKR, not live quotes. Transport and food are per person; room rates are per room per night; room capacity determines required rooms; activities/miscellaneous are per person for the trip. A 10% emergency allowance is added to the subtotal. Budget/Standard/Premium apply illustrative cost multipliers to transport and accommodation.

## Installation
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Developer configuration
Edit `config/developer.json` and replace the placeholders with your own name, public GitHub username and publishable email. Never add passwords, tokens or private credentials.

## Tests
```bash
pytest -v
```
Tests cover input validation, zero-night trips, room counts, cost calculations, exact/under/over-budget boundaries, dynamic recalculation, optimization affordability, expense CRUD, overspending, JSON persistence and PDF creation. Run tests before submission and record the actual test result here.

## PDF reports
A trip PDF is generated only after a feasible plan is confirmed. Monthly budget reports are generated when the user selects Save & PDF. Reports are stored in `reports/`; unique suffixes prevent overwriting. Every page includes developer details and a page number.

## Sample terminal session
```text
Welcome to Smart Life Planner
MAIN MENU
1 Pakistan Trip Planner
2 Monthly Budget Manager
3 View Previous Reports
4 Developer Information
5 Exit
```

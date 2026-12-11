# week1-assessment

Week 1 Python and Data Engineering weekly assessment.

## Setup

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```
3. Install dependencies: `pip install -r requirements.txt`.
4. Start Jupyter: `jupyter notebook`, then open `notebooks/employee_analysis.ipynb`.
5. Run the notebook cells from top to bottom. Charts are saved in `reports/`.

## Five-line findings summary

1. The supplied dataset contains eight employees across Sales, HR, IT, and Finance.
2. IT has the largest headcount with three employees.
3. Finance has the highest average salary in the supplied records.
4. Marketing is an extra department with no matching employees.
5. The notebook demonstrates median-filling two missing salaries and removing one duplicate row.

## Repository structure

- `data/`: employee and department CSV files.
- `notebooks/`: Jupyter analysis notebook.
- `src/`: Python export of the notebook.
- `reports/`: generated chart images.

<!-- conflict marker for the README merge exercise -->
Analysis setup and findings are documented above.

## Team note
The analysis notebook is the main deliverable.

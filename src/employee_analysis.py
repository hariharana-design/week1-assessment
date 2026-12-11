# %% [markdown]
# # Week 1 Assessment – Employee Analysis
# Exported from notebooks/employee_analysis.ipynb with nbconvert.

# %% [markdown]
# ## 1. Imports and load data

# %%
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path.cwd()
if not (ROOT / 'data' / 'employees.csv').exists():
    ROOT = ROOT.parent
DATA = ROOT / 'data'
REPORTS = ROOT / 'reports'
REPORTS.mkdir(exist_ok=True)
employees = pd.read_csv(DATA / 'employees.csv')
departments = pd.read_csv(DATA / 'departments.csv')

# %% [markdown]
# ## 2. Inspect the original employee data

# %%
employees.info()
print(employees.describe(include='all'))
print(employees.loc[employees['city'] == 'Chennai'])
print(employees.iloc[:3])
print(employees[employees['salary'] > 50000])

# %% [markdown]
# ## 3. Clean missing salaries and duplicate rows

# %%
raw = employees.copy()
raw.loc[[1, 4], 'salary'] = np.nan
raw = pd.concat([raw, raw.iloc[[0]]], ignore_index=True)
raw['salary'] = pd.to_numeric(raw['salary'], errors='coerce')
salary_median = raw['salary'].median()
raw['salary'] = raw['salary'].fillna(salary_median)
clean = raw.drop_duplicates().copy()
clean['id'] = clean['id'].astype(int)
clean['salary'] = clean['salary'].astype(float)
print('Rows before cleaning:', len(raw))
print('Rows after cleaning:', len(clean))
print('Median used:', salary_median)

# %% [markdown]
# ## 4. Department summary and joins

# %%
summary = clean.groupby('department').agg(
    headcount=('id', 'count'),
    average_salary=('salary', 'mean'),
    maximum_salary=('salary', 'max')
).reset_index()
print(summary)
inner_join = clean.merge(departments, on='department', how='inner')
left_join = clean.merge(departments, on='department', how='left')
outer_join = summary.merge(departments, on='department', how='outer', indicator=True)
print(inner_join.head())
print(left_join.head())
print(outer_join)
print('Departments without employees:', outer_join.loc[outer_join['_merge'] == 'right_only', 'department'].tolist())

# %% [markdown]
# ## 5. Charts

# %%
fig, ax = plt.subplots(figsize=(8, 5))
summary.plot(kind='bar', x='department', y='average_salary', ax=ax, legend=False)
ax.set(title='Average Salary by Department', xlabel='Department', ylabel='Average Salary')
fig.tight_layout(); fig.savefig(REPORTS / 'average_salary.png', dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(clean['salary'], bins=5, edgecolor='black')
ax.set(title='Salary Distribution', xlabel='Salary', ylabel='Employees')
fig.tight_layout(); fig.savefig(REPORTS / 'salary_histogram.png', dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
for dept, group in clean.groupby('department'):
    ax.scatter(group['id'], group['salary'], label=dept)
ax.set(title='Employee ID vs Salary', xlabel='Employee ID', ylabel='Salary'); ax.legend(title='Department')
fig.tight_layout(); fig.savefig(REPORTS / 'employee_salary_scatter.png', dpi=150); plt.close(fig)

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [12, 15, 14, 18, 22, 25]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, sales, marker='o', label='Sales')
ax.set(title='Monthly Sales', xlabel='Month', ylabel='Sales'); ax.legend()
fig.tight_layout(); fig.savefig(REPORTS / 'monthly_sales.png', dpi=150); plt.close(fig)

# %% [markdown]
# ## 6. Five-line summary of findings
# 1. The supplied dataset contains eight employees across Sales, HR, IT, and Finance.
# 2. IT has the largest headcount with three employees.
# 3. Finance has the highest average salary in the supplied records.
# 4. Marketing has no matching employees in the employee data.
# 5. Two demonstration missing salaries are filled using the median, and the duplicate row is removed.

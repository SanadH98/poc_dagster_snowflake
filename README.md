# POC_Dagster_Snowflake

## 1️⃣ Project Overview
This project is a **Proof-of-Concept (POC)** for automating data validation for the `Recipe_stageing` table in Snowflake using **Dagster** and **dbt**.  

There are **two main approaches**:

1. **Direct validation on Snowflake table**  
   - Use Dagster **ops** to run SQL queries directly against Snowflake.  
   - Validate business rules (e.g., required fields, unit of measure).  
   - Log results in Dagster UI.

2. **dbt-based validation**  
   - Use **dbt models** to create new tables or views (e.g., `RECIPE_INGREDIENT_STATUS`).  
   - Ops read from dbt-created tables and perform additional validations.  
   - Ensures better modularity and reusability of SQL logic.

---

## 2️⃣ Prerequisites

### Software
- Python 3.11+ (tested with 3.13)  
- Dagster (`pip install dagster dagit dagster-snowflake dagster-dbt`)  
- dbt-core and dbt-snowflake (`pip install dbt-core dbt-snowflake`)  
- Snowflake account with `SYSADMIN` role (or suitable permissions)  

### Files/Folder Structure

```
POC_DAGSTER/
│
├─ dbt_project/
│   ├─ models/
│   │   └─ recipe_ingredient_master_check.sql
│   ├─ target/
│   └─ dbt_project.yml
│
├─ poc_dagster/
│   ├─ jobs/
│   │   ├─ job_recipe_required_fields.py
│   │   ├─ job_recipe_unit_validation.py
│   │   └─ recipe_ingredient_status_job.py
│   ├─ ops/
│   │   ├─ op_validate_recipe_required_fields.py
│   │   ├─ op_validate_recipe_unit.py
│   │   └─ recipe_ingredient_master_ops.py
│   ├─ queries/
│   │   ├─ check_recipes_required_fields.sql
│   │   └─ check_recipe_unit_validation.sql
│   ├─ resources/
│   │   ├─ snowflake_resource.py
│   │   └─ dbt_resource.py
│   ├─ definitions.py
│   └─ schedules.py
│
├─ README.md
└─ setup.cfg / pyproject.toml
```

---

## 3️⃣ Environment Setup

### 3.1 Clone Project
```bash
git clone <repo_url>
cd POC_DAGSTER
```

### 3.2 Install Dependencies
```bash
pip install -r requirements.txt
# Or manually:
pip install dagster dagit dagster-snowflake dagster-dbt dbt-core dbt-snowflake
```

### 3.3 Snowflake Resource
Edit `poc_dagster/resources/snowflake_resource.py`:
```python
from dagster_snowflake import snowflake_resource as base_snowflake_resource

snowflake = base_snowflake_resource.configured({
    "account": "<YOUR_ACCOUNT>",
    "user": "<YOUR_USER>",
    "password": "<YOUR_PASSWORD>",
    "role": "SYSADMIN",
    "database": "POC_DB2",
    "schema": "POC_SCHEMA2",
    "warehouse": "POC_WH2",
})
```
> Replace `<YOUR_ACCOUNT>`, `<YOUR_USER>`, and `<YOUR_PASSWORD>` with your Snowflake credentials.

### 3.4 DBT Resource
Centralize DBT configuration in `poc_dagster/resources/dbt_resource.py`:
```python
from dagster_dbt import DbtCliResource
from pathlib import Path

DBT_PROJECT_DIR = Path(__file__).parent.parent.parent / "dbt_project"

dbt_resource = DbtCliResource(
    project_dir=str(DBT_PROJECT_DIR),  # must point to dbt_project folder
    profiles_dir=r"C:\Users\<USER>\.dbt"
)
```
> Update the `profiles_dir` to your local dbt profile location.

### 3.5 dbt Profiles
`~/.dbt/profiles.yml`:
```yaml
poc_dbt:
  target: dev
  outputs:
    dev:
      type: snowflake
      account: <ACCOUNT>
      user: <USER>
      authenticator: externalbrowser
      role: SYSADMIN
      database: POC_DB2
      warehouse: POC_WH2
      schema: POC_SCHEMA2
      threads: 1
```

---

## 4️⃣ Running the POC

### 4.1 Launch Dagster UI
```bash
dagit -f poc_dagster/definitions.py -p 3000
```
- Open browser: `http://localhost:3000`  
- Jobs appear under **Jobs** tab.

### 4.2 Execute Jobs
1. **Recipe Required Fields**
   - Checks for NULL/empty columns in `Recipe_stageing`.
2. **Recipe Unit Validation**
   - Ensures `Unit` is either `OZ` or `Each`.
3. **Recipe Ingredient Status**
   - Runs dbt model `recipe_ingredient_master_check`.
   - Waits for table creation.
   - Validates ingredients exist in master table.

### 4.3 Automate with Schedules
- Schedules defined in `poc_dagster/schedules.py`.
- Example: Daily validation at 7:36 PM UTC:
```python
@schedule(
    cron_schedule="40 19 * * *",
    job=recipe_required_fields_job,
    execution_timezone="Asia/Jerusalem"
)
def daily_recipe_required_fields_schedule(_context):
    return {}
```

---

## 5️⃣ File Overview

| Folder | Purpose |
|--------|---------|
| `ops/` | Contains all validation operations (SQL execution + validation) |
| `jobs/` | Compose ops into Dagster jobs |
| `queries/` | SQL queries for direct Snowflake validations |
| `resources/` | Snowflake and DBT configurations |
| `dbt_project/` | dbt models for table/view creation |
| `definitions.py` | Registers all jobs, schedules, and resources for Dagster UI |

---

## 6️⃣ Notes for Developers

- **Resources** are injected via `Definitions`, not passed as op inputs.
- **DBT Models** are only executed if materialization is `table` or `view`.
- Logs for validation are visible in Dagster UI for each op.
- Failed validations raise exceptions, marking the job as **Failed**.
- Schedule automatically triggers the job at specified times.

---

## 7️⃣ Example Dagster Job Execution

```python
from dagster import job
from poc_dagster.ops.op_validate_recipe_required_fields import validate_recipe_required_fields_op

@job()
def recipe_required_fields_job():
    validate_recipe_required_fields_op()
```

- Executing in Dagster UI will run the op and log results.

---

## ✅ Final Result

- Direct validations produce **pass/fail status per row**.
- dbt-based validations create a **persistent table** `RECIPE_INGREDIENT_STATUS`.
- Jobs can be **scheduled** to run automatically.
- All results are visible in **Dagster UI**, making monitoring and auditing easy.


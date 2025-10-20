from dagster import job
from poc_dagster.ops.op_validate_recipe_unit import validate_recipe_unit_op

@job()
def recipe_unit_validation_job():
    """
    ✅ Purpose:
    Dagster Job to validate the 'Unit' (UOM) column in the Recipe_stageing table.

    🔹 Scenario being tested:
    Ensure that all values in the 'Unit' column comply with business rules:
      - Only 'OZ' or 'Each' are valid.
      - Rows with NULL, empty, or other invalid values will be flagged.

    🔹 Steps executed in this job:
    1. Calls the 'validate_recipe_unit_op' Dagster Op.
       - Reads the SQL query from 'check_recipe_unit_validation.sql'.
       - Connects to Snowflake using the configured Snowflake resource.
       - Executes the query to fetch any rows violating the UOM rules.
       - Logs all invalid rows in the Dagster UI.
       - Raises a ValueError to fail the step if any violations are found.
    2. Step passes successfully if all 'Unit' values are valid.

    🔹 Why use a Dagster Job:
    - Groups Ops into a manageable, executable pipeline.
    - Enables monitoring, scheduling, and logging in the Dagster UI.
    - Ensures reproducibility, auditability, and clear visibility of validation results.

    🔹 Final Result:
    - Job will succeed if all rows comply with the UOM business rules.
    - Job will fail if any row violates the rules, and invalid rows are logged for review.
    """
    # Step 1: Execute the UOM validation op
    # Parentheses are required to actually invoke the op in the Job
    validate_recipe_unit_op()

from dagster import job
from poc_dagster.ops.op_validate_recipe_required_fields import validate_recipe_required_fields_op

@job()
def recipe_required_fields_job():
    """
    ✅ Purpose:
    Dagster Job to validate the Recipe_stageing table for required fields.

    🔹 Scenario being tested:
    Ensure that the critical columns in the Recipe_stageing table 
    (Recipe, Ingredient, Quantity, Unit) are **not NULL**, empty, or invalid.

    🔹 Steps:
    1. Executes the 'validate_recipe_required_fields_op' Dagster op.
       - This op reads a SQL query from the 'check_recipes_required_fields.sql' file.
       - Connects to Snowflake using the configured Snowflake resource.
       - Executes the query and fetches all rows violating the required fields rule.
       - Logs all invalid rows in the Dagster UI.
       - Raises an error if any row violates the business rules.
    2. Logs success in Dagster UI if all rows pass the validation.

    🔹 Why use a Job:
    - Jobs in Dagster are a way to group Ops into an executable pipeline.
    - Ensures the validation logic is executed as a **single unit**.
    - Allows scheduling, monitoring, and dependency management.

    🔹 Final Result:
    - If all required fields are filled correctly, the job passes.
    - If any row violates the rule, the job fails and logs the offending rows.
    """
    # Step 1: Call the Op to execute the validation
    # Must include parentheses to execute the Op
    validate_recipe_required_fields_op()
